"""Render a PR-only specification preview from source or exact run evidence."""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from typing import Any
from urllib.parse import quote

from forge_dev_tools.documentation import generate
from forge_dev_tools.layout import step_name
from forge_dev_tools.pages.generator import _modeling_pages, _page
from forge_dev_tools.verification_links import declarations


def render_preview(
    step: Path,
    output: Path,
    source_sha: str,
    repository: str,
    *,
    evidence: Path | None = None,
    run_id: int | None = None,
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
    _modeling_pages(output, data)
    lines = [
        status,
        "",
        f"Source revision: `{source_sha}`",
        "",
        "[Combined specifications](specifications/) · [API Reference](api/)",
        "",
    ]
    if observed is not None and run_id is not None:
        lines.append(f"[Exact qualification run]({base}/actions/runs/{run_id})")
    _page(output / "_index.md", "Candidate specification preview", "\n".join(lines))


def main() -> None:
    """Generate an isolated Markdown preview for the existing Hugo PR job."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--run-id", type=int)
    args = parser.parse_args()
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
    )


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
