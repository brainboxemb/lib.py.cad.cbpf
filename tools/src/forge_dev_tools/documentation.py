"""Generate a source-only API inventory and human-readable Markdown."""

import json
from pathlib import Path
from typing import Any

import griffe
import yaml

from forge_dev_tools.modeling_api import generate_modeling


def generate(step: Path, output: Path) -> None:
    """Extract explicit public symbols and link their concepts and examples."""
    output.mkdir(parents=True, exist_ok=True)
    source = step / "src"
    package: Any = griffe.load(
        "forge",
        search_paths=[source],
        allow_inspection=False,
        resolve_aliases=True,
        docstring_parser=griffe.Parser.google,
    )
    concept_source = (step / "api-concepts.yml").read_text(encoding="utf-8")
    config = yaml.safe_load(concept_source)
    concepts = config["symbols"]
    symbols = {f"forge.{name}" for name in package.exports or []}
    for module in ("ir", "forge", *config.get("modules", [])):
        symbols.update(
            f"forge.{module}.{name}" for name in package[module].exports or []
        )
    if set(concepts) != symbols:
        raise ValueError("Concept mapping does not match public exports")
    inventory = []
    reference = ["# API reference", ""]
    overview = ["# API concepts", ""]
    for name in sorted(symbols):
        obj = package[name.removeprefix("forge.")]
        concept = concepts[name]
        entry: dict[str, Any] = {
            "symbol": name,
            "canonical_symbol": obj.canonical_path,
            "source": str(Path(obj.filepath).relative_to(step)),
            "line": obj.lineno,
            "description": obj.docstring.value,
            "concept": concept["concept"],
            "group": concept["group"],
            "backend_execution": "not present",
            "members": [],
        }
        for member_name, member in obj.members.items():
            if member_name.startswith("_") and member_name not in {
                "__init__",
                "__add__",
                "__or__",
            }:
                continue
            if member.is_function:
                entry["members"].append(
                    {
                        "name": member_name,
                        "signature": _signature(member),
                        "description": member.docstring.value
                        if member.docstring
                        else "",
                    }
                )
        # Include public annotated attributes, including dataclass fields.
        fields = [
            {"name": key, "type": str(value.annotation)}
            for key, value in obj.members.items()
            if not key.startswith("_") and value.is_attribute and value.annotation
        ]
        if fields:
            entry["fields"] = fields
        if "example" in concept:
            example = step / concept["example"]
            if not example.is_file():
                raise ValueError(f"Missing example: {example}")
            entry["example"] = concept["example"]
            entry["ir_evidence"] = concept["ir_evidence"]
        if "execution_evidence" in concept:
            entry["execution_evidence"] = concept["execution_evidence"]
            entry["verification_evidence"] = concept["verification_evidence"]
            entry["backend_execution"] = "not verified"
            verification = output / entry["verification_evidence"]
            execution = output / entry["execution_evidence"]
            if verification.is_file() and execution.is_file():
                verified = json.loads(verification.read_text(encoding="utf-8"))
                trace = json.loads(execution.read_text(encoding="utf-8"))
                if (
                    verified.get("result") == "passed"
                    and trace.get("status") == "passed"
                    and trace.get("simulated", False) is False
                    and isinstance(trace.get("execution_id"), str)
                    and bool(trace["execution_id"])
                    and verified.get("execution_id") == trace["execution_id"]
                ):
                    entry["backend_execution"] = "observed"
        if "stub_evidence" in concept:
            entry["stub_evidence"] = concept["stub_evidence"]
            entry["stub_execution"] = "not verified"
            stub = output / entry["stub_evidence"]
            if stub.is_file() and _valid_stub_evidence(stub):
                entry["stub_execution"] = "simulated"
        inventory.append(entry)
        reference.extend([f"## {name}", "", entry["description"], ""])
        for member in entry["members"]:
            reference.extend(
                [f"### `{member['signature']}`", "", member["description"], ""]
            )
        for field in entry.get("fields", []):
            reference.append(f"- `{field['name']}: {field['type']}`")
        overview.extend(
            [
                f"## {concept['group']}: `{name}`",
                "",
                entry["description"],
                "",
                f"Backend execution: {entry['backend_execution']}.",
                "",
            ]
        )
        if "example" in entry:
            overview.extend(
                [
                    "```python",
                    (step / entry["example"]).read_text(encoding="utf-8").rstrip(),
                    "```",
                    "",
                    f"[IR evidence]({entry['ir_evidence']})",
                    "",
                ]
            )
        if "stub_execution" in entry:
            overview.extend([f"Stub execution: {entry['stub_execution']}.", ""])
            if entry["stub_execution"] == "simulated":
                overview.extend([f"[Simulated trace]({entry['stub_evidence']})", ""])
        if entry["backend_execution"] == "observed":
            overview.extend(
                [
                    f"[Execution trace]({entry['execution_evidence']})",
                    f"[Geometry verification]({entry['verification_evidence']})",
                    "",
                ]
            )
    (output / "api.json").write_text(
        json.dumps({"schema": 1, "step": step.name, "symbols": inventory}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    (output / "reference.md").write_text("\n".join(reference), encoding="utf-8")
    (output / "concepts.md").write_text("\n".join(overview), encoding="utf-8")
    if (step / "api/modeling").is_dir():
        generate_modeling(step, output, package, inventory)


def _signature(member: Any) -> str:
    parameters = [
        f"{param.name}: {param.annotation}" if param.annotation else param.name
        for param in member.parameters
        if param.name != "self"
    ]
    signature = f"{member.name}({', '.join(parameters)})"
    return f"{signature} -> {member.returns}" if member.returns else signature


def _valid_stub_evidence(path: Path) -> bool:
    evidence = json.loads(path.read_text(encoding="utf-8"))
    identity = evidence.get("execution_id")
    if evidence.get("connector") == "stub":
        return bool(
            evidence.get("backend") == "solidcraft"
            and evidence.get("status") == "passed"
            and evidence.get("simulated") is True
            and isinstance(identity, str)
            and identity
            and evidence.get("translated_commands")
            and any(
                item.get("request", {}).get("method") == "tools/call"
                for item in evidence.get("trace", [])
            )
            and any("response" in item for item in evidence.get("trace", []))
        )
    return bool(
        evidence.get("backend") == "stub"
        and evidence.get("status") == "passed"
        and evidence.get("simulated") is True
        and isinstance(identity, str)
        and identity
        and any(
            item.get("operation") == "execute"
            and item.get("simulated") is True
            and item.get("result", {}).get("execution_id") == identity
            and item.get("result", {}).get("backend") == "stub"
            for item in evidence.get("trace", [])
        )
    )
