"""Render a PR-only specification preview from source or exact run evidence."""

import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any
from urllib.parse import quote

from forge_dev_tools.agent_bundle import build_bundle, render_bundle
from forge_dev_tools.developer_context import checkout_identity, load_context_inventory
from forge_dev_tools.documentation import generate
from forge_dev_tools.layout import step_name
from forge_dev_tools.pages.content.api_pages import reader_routes, write_modeling_pages
from forge_dev_tools.pages.content.markdown import write_page
from forge_dev_tools.pages.content.site_data import (
    write_developer_data,
    write_modeling_data,
)
from forge_dev_tools.pages.inputs.example_artifacts import example_cases
from forge_dev_tools.verification_links import declarations


def render_preview(
    step: Path,
    output: Path,
    source_sha: str,
    repository: str,
    *,
    evidence: Path | None = None,
    run_id: int | None = None,
    data_root: Path | None = None,
    developer_preview: bool = False,
) -> None:
    """Reuse the normal family renderer without publishing a permanent lane."""
    observed = _exact_evidence(evidence, step_name(step), source_sha)
    if observed is None:
        with tempfile.TemporaryDirectory(prefix="forge-specification-preview-") as temp:
            folder = Path(temp)
            generate(step, folder)
            data = _read(folder / "modeling.json")
            specs = _read(folder / "specifications.json")
        tests = declarations(step, {item["id"] for item in specs["verifications"]})
        report: dict[str, Any] = {
            "exploratory": True,
            "source_clean": False,
            "tests": [{**test, "cases": []} for test in tests],
        }
        status = "Source-only candidate preview; no executed test evidence."
    else:
        data, specs, report, manifest = observed
        status = (
            f"Candidate qualification: {manifest['result']}; not an accepted release."
        )
    data["source_sha"] = source_sha
    data["qualification"] = status
    data["specifications"] = specs
    data["verification"] = report
    base = f"https://github.com/{repository}"
    for test in report["tests"]:
        source = quote(test["source"], safe="/")
        test["source_link"] = f"{base}/blob/{source_sha}/{source}#L{int(test['line'])}"
    # Local run paths are not published build-branch links.
    for op in data["operations"]:
        op["evidence"] = {}
    if observed is not None and evidence is not None and manifest["result"] == "passed":
        _copy_example_previews(data, evidence, output)
    if data_root is not None:
        write_modeling_data(data_root, "candidate", data)
    walkthroughs = write_modeling_pages(
        output,
        data,
        native_specifications=data_root is not None,
        compact_reference=True,
        example_lane="candidate" if data_root is not None else None,
    )
    lines = [
        status,
        "",
        f"Source revision: `{source_sha}`",
        "",
        *reader_routes(
            walkthroughs=walkthroughs,
            authoring=False,
            specifications=True,
            examples=data_root is not None,
        ),
    ]
    if developer_preview:
        lines.extend(["[Developer workflow preview](developer/)", ""])
    if observed is not None and run_id is not None:
        lines.append(f"[Exact qualification run]({base}/actions/runs/{run_id})")
    write_page(
        output / "_index.md", "Candidate specification preview", "\n".join(lines)
    )


def _copy_example_previews(
    data: dict[str, Any], evidence: Path, output: Path
) -> None:
    """Copy exact-run captures for the examples selected by family metadata."""
    operations = {op["id"]: op for op in data["operations"]}
    captured: dict[str, tuple[list[str], str]] = {}
    evidence_root = evidence.resolve()
    inventory = evidence / "docs/api.json"
    cases = (
        example_cases(_read(inventory), data["step"]) if inventory.is_file() else {}
    )
    for family in data["specifications"]["families"]:
        selected = [operations[api] for api in family["api"] if api in operations]
        preferred = family.get("guide", {}).get("example_api")
        primary = next(
            (op for op in selected if op["id"] == preferred),
            selected[0] if selected else None,
        )
        if primary is None or not primary["examples"]:
            continue
        filename = primary["examples"][0].get("file", "")
        if not re.fullmatch(r"examples/(?:[A-Za-z0-9_-]+/)*model\.py", filename):
            continue
        key = family["key"]
        if not re.fullmatch(r"[a-z0-9-]+(?:/[a-z0-9-]+)*", key):
            raise ValueError(f"Invalid specification family: {key}")
        case = cases.get(
            filename,
            filename.removeprefix("examples/").removesuffix("model.py").rstrip("/"),
        )
        source_folder = evidence / "examples" / case
        bundle_path = f"specifications/{key}"
        bundle = output / bundle_path
        names = []
        for source in sorted(source_folder.glob("preview-*.png")):
            if (
                not source.is_file()
                or source.is_symlink()
                or not source.resolve().is_relative_to(evidence_root)
                or not re.fullmatch(r"preview-[^/]+\.png", source.name)
                or not source.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
            ):
                continue
            bundle.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, bundle / source.name)
            names.append(source.name)
        if names:
            captured.setdefault(filename, (names, bundle_path))
    # A model may be referenced by several API operations.
    for op in data["operations"]:
        for example in op["examples"]:
            if entry := captured.get(example.get("file", "")):
                example["variant_previews"], example["variant_preview_bundle"] = entry


def main() -> None:
    """Generate an isolated Markdown preview for the existing Hugo PR job."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--run-id", type=int)
    parser.add_argument("--data-out", type=Path)
    parser.add_argument("--developer-preview", action="store_true")
    parser.add_argument("--agent-out", type=Path)
    args = parser.parse_args()
    if args.developer_preview and args.data_out is None:
        parser.error("--developer-preview requires --data-out")
    if args.agent_out is not None and not args.developer_preview:
        parser.error("--agent-out requires --developer-preview")
    step = args.root.resolve()
    source = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=step, text=True
    ).strip()
    render_preview(
        step,
        args.out,
        source,
        args.repository,
        evidence=args.evidence,
        run_id=args.run_id,
        data_root=args.data_out,
        developer_preview=args.developer_preview,
    )
    if args.developer_preview:
        identity = checkout_identity(step)
        if identity["dirty"] or identity["source_sha"] != source:
            raise ValueError("Developer preview requires exact clean source")
        if args.agent_out is not None:
            manifest = build_bundle(step, args.agent_out)
            if manifest["source_sha"] != source:
                raise RuntimeError("Agent preview source differs")
            developer = _read(args.agent_out / "developer-data.json")
        else:
            bundle, _ = render_bundle(step, load_context_inventory(step), identity)
            developer = json.loads(bundle["developer-data.json"])
        if checkout_identity(step) != identity:
            raise RuntimeError("Developer preview source moved")
        write_developer_data(args.data_out, "candidate", developer, head=source)


def _exact_evidence(
    evidence: Path | None, step: str, source: str
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any]] | None:
    if evidence is None:
        return None
    paths = [
        evidence / "docs/modeling.json",
        evidence / "docs/specifications.json",
        evidence / "tests/verification.json",
        evidence / "manifest.json",
    ]
    if not all(path.is_file() for path in paths):
        return None
    data, specs, report, manifest = [_read(path) for path in paths]
    if (
        any(item.get("step") != step for item in (data, specs, report, manifest))
        or any(item.get("schema") != 1 for item in (data, specs, report))
        or manifest.get("source_sha") != source
        or report.get("source_sha") != source
        or not report.get("source_clean")
    ):
        return None
    return data, specs, report, manifest


def _read(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Invalid candidate evidence: {path}")
    return value


if __name__ == "__main__":
    main()
