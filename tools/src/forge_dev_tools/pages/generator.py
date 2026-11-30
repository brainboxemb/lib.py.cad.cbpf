"""Generate reader-oriented Markdown from immutable source and evidence."""

import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.test_reports import TestReport, coverage_percent


class SiteGenerator:
    """Present stable and development evidence without executing models."""

    def __init__(self, source: GitSource, repository: str) -> None:
        """Configure the source reader and raw artifact link owner."""
        self._source = source
        self._repo = f"https://github.com/{repository}/blob"

    def generate(self, output: Path) -> None:
        """Write both site lanes using their own source and evidence revisions."""
        for lane, folder in (("main", output), ("dev", output / "dev")):
            self._lane(lane, folder)

    def _lane(self, lane: str, folder: Path) -> None:
        head = self._source.revision(f"refs/remotes/origin/{lane}")
        build = self._source.revision(f"refs/remotes/origin/build/{lane}")
        source_files = set(self._source.files(head)) if head else set()
        evidence = set(self._source.files(build)) if build else set()
        steps = sorted(
            {
                path.split("/")[0]
                for path in source_files | evidence
                if re.match(r"^step[0-9]{4}/", path)
            }
        )
        lines = [
            "# Forge development evidence",
            "",
            f"Lane: **{'Stable' if lane == 'main' else 'Development'}**",
            "",
            f"Source revision: `{head or 'Unavailable'}`",
            "",
            f"Evidence revision: `{build or 'Unavailable'}`",
            "",
            "Only published qualification evidence is shown here. "
            "Failed candidate runs remain in GitHub Actions.",
            "",
        ]
        if not build:
            lines.extend(["**No qualified build is published for this lane yet.**", ""])
        lines.extend(
            [
                "## Development steps",
                "",
                "| Step | Qualification | Passed | Failed/errors | Skipped |",
                "| --- | --- | ---: | ---: | ---: |",
            ]
        )
        for step in steps:
            result = self._step(step, head, build, source_files, evidence, folder)
            lines.append(f"| [{step}](steps/{step}/) | {result} |")
        if not steps:
            lines.extend(["", "No development steps have been published."])
        lines.extend(["", "## Project documentation", ""])
        if head:
            for name in ("requirements", "architecture", "design-impact", "plan"):
                path = f"docs/{name}.md"
                if path in source_files:
                    text = self._source.read(head, path)
                    _page(folder / "guide" / name / "index.md", name.title(), text)
                    lines.append(f"- [{name.title()}](guide/{name}/)")
        _page(
            folder / "_index.md",
            "Stable" if lane == "main" else "Development",
            "\n".join(lines),
        )
        _page(
            folder / "steps/_index.md",
            "Development steps",
            "Select a step from the sidebar.",
        )

    def _step(
        self,
        step: str,
        head: str | None,
        build: str | None,
        source_files: set[str],
        evidence: set[str],
        folder: Path,
    ) -> str:
        manifest_path = f"{step}/manifest.json"
        lines: list[str] = []
        manifest: dict[str, Any] = {}
        qualified = None
        if build and manifest_path in evidence:
            manifest = json.loads(self._source.read(build, manifest_path))
            revision = manifest.get("source_sha")
            if isinstance(revision, str) and re.fullmatch(r"[a-f0-9]{40}", revision):
                qualified = self._source.revision(revision)
        gates = manifest.get("gates", {})
        status = manifest.get("result") or (
            "passed"
            if gates and all(v == "passed" for v in gates.values())
            else "unavailable"
        )
        if manifest and manifest.get("source_sha") != head:
            status = f"{status} (stale)"
        lines.extend(
            [
                f"Qualification: **{status}**",
                "",
                f"Qualified source: `{manifest.get('source_sha', 'Unavailable')}`",
                "",
            ]
        )
        source = qualified or (head if not manifest else None)
        files = set(self._source.files(source)) if source else set()
        if not qualified and manifest:
            lines.append(
                "Qualified source is unavailable; current source is not substituted."
            )
        readme = f"{step}/README.md"
        if source and readme in files:
            lines.extend(
                [
                    f"[Step design and README]({self._link(source, readme)})",
                    "",
                    "## Model source",
                    "",
                    "Source at qualified revision."
                    if qualified
                    else "Current unqualified source.",
                    "",
                ]
            )
            for path in sorted(files):
                if path.startswith(f"{step}/examples/") and path.endswith("/model.py"):
                    lines.extend(
                        [
                            f"### [{path.removeprefix(step + '/')} ]({self._link(source, path)})",
                            "",
                            _code(self._source.read(source, path), "python"),
                            "",
                        ]
                    )
        counts = [0, 0, 0]
        if build and manifest:
            lines.extend(
                ["## Qualification checks", "", "| Gate | Status |", "| --- | --- |"]
            )
            for name, result in manifest.get("layer_status", gates).items():
                lines.append(f"| {_cell(name)} | {_cell(result)} |")
            for name, result in manifest.get("checks", {}).items():
                reason = result.get("reason", "")
                lines.append(
                    f"| {_cell(name)} | {_cell(result['status'] + ' ' + reason)} |"
                )
            lines.extend(["", "## Model results", ""])
            for path in sorted(evidence):
                if path.startswith(f"{step}/examples/") and path.endswith(
                    ("/ir.json", "/diagnostic.json", "/exit_status.json")
                ):
                    lines.extend(
                        [
                            f"### [{path.removeprefix(step + '/')} ]({self._link(build, path)})",
                            "",
                            _code(self._source.read(build, path), "json"),
                            "",
                        ]
                    )
            for path in sorted(evidence):
                if path.startswith(f"{step}/examples/") and path.endswith(
                    "/preview.png"
                ):
                    raw = self._repo.replace(
                        "https://github.com/", "https://raw.githubusercontent.com/"
                    ).removesuffix("/blob")
                    lines.extend(
                        [
                            "",
                            "## Actual backend preview",
                            "",
                            f"![SolidCraft preview]({raw}/{build}/{quote(path, safe='/')})",
                            "",
                        ]
                    )
            lines.extend(["## API documentation", ""])
            for name in ("reference", "concepts"):
                path = f"{step}/docs/{name}.md"
                if path in evidence:
                    text = self._source.read(build, path)
                    text = text.replace(
                        "../examples/single_box/ir.json",
                        self._link(build, f"{step}/examples/single_box/ir.json"),
                    )
                    _page(
                        folder / "steps" / step / name / "index.md", name.title(), text
                    )
                    lines.append(f"- [{name.title()}]({name}/)")
            lines.extend(["", "## Test results", ""])
            reports = []
            for path in sorted(evidence):
                if (
                    path.startswith(f"{step}/tests/")
                    and path.endswith(".xml")
                    and not path.endswith("/coverage.xml")
                ):
                    report = TestReport.parse(self._source.read(build, path))
                    reports.append((path, report))
                    counts[0] += report.passed
                    counts[1] += report.failures + report.errors
                    counts[2] += report.skipped
            if reports:
                lines.extend(
                    [
                        "| Suite | Passed | Failed | Errors | Skipped | Seconds |",
                        "| --- | ---: | ---: | ---: | ---: | ---: |",
                    ]
                )
                for path, report in reports:
                    lines.append(
                        f"| [{Path(path).stem}]({self._link(build, path)}) | "
                        f"{report.passed} | {report.failures} | {report.errors} | "
                        f"{report.skipped} | {report.seconds:.3f} |"
                    )
                for path, report in reports:
                    lines.extend(
                        [
                            "",
                            f"### {Path(path).stem} cases",
                            "",
                            "| Test | Status | Seconds |",
                            "| --- | --- | ---: |",
                        ]
                    )
                    for case in report.cases:
                        lines.append(
                            f"| {_cell(case.name)} | {case.status} | {_cell(case.seconds)} |"
                        )
                    for case in report.cases:
                        if case.detail:
                            lines.extend(
                                [
                                    "",
                                    f"**{_cell(case.name)}**",
                                    "",
                                    _code(case.detail, "text"),
                                ]
                            )
            else:
                lines.append("No JUnit reports available.")
            coverage = f"{step}/tests/coverage.xml"
            value = (
                coverage_percent(self._source.read(build, coverage))
                if coverage in evidence
                else "Unavailable"
            )
            lines.extend(["", f"Line coverage: **{value}**", "", "## Raw evidence", ""])
            for path in sorted(evidence):
                if path.startswith(f"{step}/"):
                    lines.append(
                        f"- [{path.removeprefix(step + '/')} ]({self._link(build, path)})"
                    )
        elif step == "step0000":
            lines.append("Tooling documentation; no standalone CAD qualification.")
        else:
            lines.append("No qualified evidence is available for this step.")
        _page(folder / "steps" / step / "_index.md", step, "\n".join(lines))
        totals = " | ".join(str(value) for value in counts) if manifest else "— | — | —"
        return f"{status} | {totals}"

    def _link(self, revision: str, path: str) -> str:
        return f"{self._repo}/{revision}/{quote(path, safe='/')}"


def _page(path: Path, title: str, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\ntitle: {json.dumps(title)}\n---\n\n{body}\n", encoding="utf-8"
    )


def _cell(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("|", "&#124;")
        .replace("\n", " ")
        .replace("{{", "&#123;&#123;")
    )


def _code(text: str, language: str) -> str:
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{text.rstrip()}\n{fence}"
