"""Validate declared composition contracts and derive evidence from this run."""

import argparse
import ast
import json
import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import yaml

from forge_dev_tools.layout import (
    runtime_config,
    runtime_digest_matches,
    test_config_path,
)
from forge_dev_tools.modeling_api import api_metadata_path
from forge_dev_tools.qualification_scope import load_scope, proof_scope
from forge_dev_tools.test_layout import native_roots

_KINDS = {
    "geometry_saved_edits",
    "geometry_reopen",
    "native_geometry",
    "native_reference",
    "expected_rejection",
}


def load_manifest(step: Path) -> dict[str, Any]:
    """Validate exact API operation references, test nodes and backend pins."""
    path = test_config_path(step, "composition.yml")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) != {
        "schema",
        "backends",
        "cases",
        "gaps",
    }:
        raise ValueError("Invalid composition manifest.")
    fields = {"version", "runtime", "digest"}
    if data["schema"] == 2:
        if data["backends"] != ["solidcraft"] or not (step / "ci.yml").is_file():
            raise ValueError("Composition requires the central SolidCraft runtime.")
        pin = runtime_config(step)["solidcraft"]
        if "digest" not in pin:
            raise ValueError("Missing central SolidCraft runtime digest.")
        data["backends"] = {
            "solidcraft": {
                "image": pin["image"],
                "version": f"solidcraft-cli {pin['version']}",
                "runtime": "runtime.json",
                "digest": pin["digest"],
            }
        }
        fields.add("image")
    elif data["schema"] != 1 or not isinstance(data["backends"], dict):
        raise ValueError("Invalid composition schema or backends.")
    elif (step / "ci.yml").is_file() and "digest" in runtime_config(step)["solidcraft"]:
        raise ValueError("Composition must not repeat a centrally configured runtime.")
    backends = data["backends"]
    inventory = load_scope(step)
    if inventory is not None and set(backends) != {"solidcraft"}:
        raise ValueError("Scoped qualification requires SolidCraft-only composition")
    if not backends:
        raise ValueError("Missing composition runtime pins.")
    for name, runtime in backends.items():
        if (
            not isinstance(name, str)
            or not isinstance(runtime, dict)
            or set(runtime) != fields
            or not all(isinstance(value, str) and value for value in runtime.values())
            or Path(runtime["runtime"]).name != runtime["runtime"]
            or not runtime["runtime"].endswith(".json")
            or not re.fullmatch(r".+@sha256:[0-9a-f]{64}", runtime["digest"])
        ):
            raise ValueError("Invalid composition runtime pin.")
    bindings_path = api_metadata_path(step, "api-bindings.yml")
    bindings = yaml.safe_load(bindings_path.read_text(encoding="utf-8"))["operations"]
    if not _strings(data["gaps"]) or not isinstance(data["cases"], list):
        raise ValueError("Expected composition cases and explicit gaps.")
    seen: set[str] = set()
    for case in data["cases"]:
        if not isinstance(case, dict) or set(case) != {
            "id",
            "operations",
            "selector",
            "scope",
            "result",
            "dimensions",
            "evidence",
        }:
            raise ValueError("Invalid composition case fields.")
        identifier = case["id"]
        if not isinstance(identifier, str) or not identifier or identifier in seen:
            raise ValueError("Duplicate or invalid composition ID.")
        seen.add(identifier)
        if not _strings(case["operations"]) or any(
            op not in bindings or not _operation_exists(step, op)
            for op in case["operations"]
        ):
            raise ValueError(f"Unknown composition operation: {identifier}")
        if not all(
            isinstance(case[field], str) and case[field]
            for field in ("selector", "scope", "result", "dimensions")
        ):
            raise ValueError(f"Missing composition dimensions: {identifier}")
        if not isinstance(case["evidence"], dict) or set(case["evidence"]) != set(
            backends
        ):
            raise ValueError(f"Missing backend dispositions: {identifier}")
        for proof in case["evidence"].values():
            if isinstance(proof, dict) and set(proof) == {"reason"}:
                if not isinstance(proof["reason"], str) or not proof["reason"]:
                    raise ValueError(f"Missing unverified reason: {identifier}")
                continue
            if (
                not isinstance(proof, dict)
                or set(proof) != {"kind", "tests", "checks"}
                or proof["kind"] not in _KINDS
                or not _strings(proof["tests"])
                or len(set(proof["tests"])) != len(proof["tests"])
                or not _strings(proof["checks"])
            ):
                raise ValueError(f"Invalid composition proof: {identifier}")
            if (case["result"] == "rejected") != (
                proof["kind"] == "expected_rejection"
            ):
                raise ValueError(f"Incorrect rejection disposition: {identifier}")
            for node in proof["tests"]:
                _validate_test(step, node)
            if inventory is not None:
                proof_scope(inventory, proof)
    if not seen:
        raise ValueError("Missing composition cases.")
    return data


def collect(
    step: Path,
    output: Path,
    *,
    source_sha: str,
    exploratory: bool,
    require_all: bool,
    native_scope: str = "legacy",
) -> tuple[dict[str, Any], bool]:
    """Bind declared proofs to unique, passing current-run tests and runtime pins."""
    data = load_manifest(step)
    inventory = load_scope(step)
    if native_scope not in {"legacy", "all", "primary", "extended"}:
        raise ValueError("Unknown native composition scope")
    if native_scope != "legacy" and inventory is None:
        raise ValueError("Native scope requires qualification.yml")
    tests = _test_results(output / "tests/backend.xml")
    runtimes = {
        name: _runtime(output, runtime) for name, runtime in data["backends"].items()
    }
    rows = []
    successful = True
    for case in data["cases"]:
        evidence: dict[str, Any] = {}
        for backend, proof in case["evidence"].items():
            if "reason" in proof:
                evidence[backend] = {"status": "unverified", **proof}
                continue
            observed = {node: tests.get(node, "missing") for node in proof["tests"]}
            if (
                inventory is not None
                and native_scope in {"primary", "extended"}
                and proof_scope(inventory, proof) != native_scope
            ):
                if any(value != "missing" for value in observed.values()):
                    raise ValueError("Composition proof executed outside its scope")
                evidence[backend] = {
                    **proof,
                    "status": "deferred",
                    "observed_tests": observed,
                }
                continue
            if all(value == "passed" for value in observed.values()):
                if runtimes[backend]["matches"]:
                    status = (
                        "verified_rejection"
                        if proof["kind"] == "expected_rejection"
                        else "verified"
                    )
                else:
                    status = "runtime_mismatch"
            elif all(value in {"passed", "missing"} for value in observed.values()):
                status = "not_run"
            else:
                status = "incomplete_or_failed"
            if status not in {"verified", "verified_rejection"} and (
                require_all or status != "not_run"
            ):
                successful = False
            evidence[backend] = {**proof, "status": status, "observed_tests": observed}
        rows.append({**case, "evidence": evidence})
    report = {
        "schema": 1,
        "source_sha": source_sha,
        "exploratory": exploratory,
        "require_all": require_all,
        "native_scope": native_scope,
        "result": "passed" if successful else "failed",
        "runtimes": runtimes,
        "cases": rows,
        "gaps": data["gaps"],
    }
    (output / "composition.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    return report, successful


def main() -> None:
    """Integrate manifest validation and evidence collection into the existing runner."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("validate", "collect"))
    parser.add_argument("step", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.action == "validate":
        data = load_manifest(args.step)
        print(f"Validated {len(data['cases'])} composition cases.")
    else:
        report, passed = collect(
            args.step,
            args.output,
            source_sha=os.environ["FORGE_COMPOSITION_SOURCE"],
            exploratory=os.environ["FORGE_COMPOSITION_EXPLORATORY"] == "1",
            require_all=os.environ["FORGE_COMPOSITION_REQUIRE_ALL"] == "1",
            native_scope=os.environ.get("FORGE_NATIVE_SCOPE", "legacy"),
        )
        print(
            f"Composition evidence: {report['result']} ({len(report['cases'])} cases)"
        )
        if not passed:
            raise SystemExit(1)


def _strings(value: object) -> bool:
    return (
        isinstance(value, list)
        and bool(value)
        and all(isinstance(item, str) and item.strip() for item in value)
    )


def _operation_exists(step: Path, identifier: str) -> bool:
    if not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", identifier):
        return False
    path = step / "api/modeling" / Path(*identifier.split(".")).with_suffix(".yml")
    return (
        path.is_file()
        and yaml.safe_load(path.read_text(encoding="utf-8"))["id"] == identifier
    )


def _validate_test(step: Path, node: str) -> None:
    match = re.fullmatch(r"(tests\.[\w.]+)::(test_\w+)(?:\[.+\])?", node)
    if match is None:
        raise ValueError(f"Invalid native test node: {node}")
    module, function = match.groups()
    path = step / Path(*module.split(".")).with_suffix(".py")
    if not path.is_file() or not any(
        path.is_relative_to(root) for root in native_roots(step)
    ):
        raise ValueError(f"Missing native test file: {node}")
    tree = ast.parse(path.read_text(encoding="utf-8"))
    if not any(
        isinstance(item, ast.FunctionDef) and item.name == function
        for item in tree.body
    ):
        raise ValueError(f"Missing native test function: {node}")


def _test_results(path: Path) -> dict[str, str]:
    if not path.is_file():
        return {}
    result: dict[str, str] = {}
    for test in ET.parse(path).iter("testcase"):
        node = f"{test.get('classname')}::{test.get('name')}"
        if node in result:
            result[node] = "duplicate"
        elif any(test.find(tag) is not None for tag in ("error", "failure")):
            result[node] = "failed"
        elif test.find("skipped") is not None:
            result[node] = "skipped"
        else:
            result[node] = "passed"
    return result


def _runtime(output: Path, expected: dict[str, str]) -> dict[str, Any]:
    path = output / expected["runtime"]
    observed = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    matches = (
        observed.get("cli_version") == expected["version"]
        and ("image" not in expected or observed.get("image") == expected["image"])
        and runtime_digest_matches(expected, observed)
    )
    return {"expected": expected, "observed": observed, "matches": matches}


if __name__ == "__main__":
    main()
