"""Generate reader-oriented Markdown from immutable source and evidence."""

import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

from forge_dev_tools.modeling_render import (
    operation_anchor,
    render_cheatsheet,
    render_geometry,
    render_reference,
)
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.test_reports import TestReport, coverage_percent


class SiteGenerator:
    """Present stable, development and shared PR evidence without executing models."""

    def __init__(self, source: GitSource, repository: str) -> None:
        """Configure the source reader and raw artifact link owner."""
        self._source = source
        self._repo = f"https://github.com/{repository}/blob"

    def generate(self, output: Path) -> None:
        """Write each site lane using its own source and evidence revisions."""
        for lane, folder in (("main", output), ("dev", output / "dev")):
            self._lane(lane, folder)
        self._pr_lane(output / "pr")

    def _pr_lane(self, folder: Path) -> None:
        build = self._source.revision("refs/remotes/origin/build/pr")
        evidence = set(self._source.files(build)) if build else set()
        lines = [
            "# Shared PR preview",
            "",
            "Claim this single slot using the pr-output label on an open PR.",
            "",
        ]
        if build and "owner.json" in evidence:
            owner = json.loads(self._source.read(build, "owner.json"))
            status = owner.get("status", "unavailable")
            lines.extend(
                [
                    f"Claim status: **{_cell(status)}**",
                    "",
                    f"Evidence revision: `{build}`",
                    "",
                ]
            )
            if "pr" in owner:
                number = int(owner["pr"])
                lines.extend(
                    [
                        f"Owner: [PR #{number}]({self._repo.removesuffix('/blob')}/pull/{number})",
                        "",
                        f"Head: `{_cell(owner.get('head_sha', ''))}`",
                        "",
                        f"Tested merge revision: `{_cell(owner.get('merge_sha', ''))}`",
                        "",
                    ]
                )
            if status == "published":
                base = owner["base"]
                current_base = self._source.revision(f"refs/remotes/origin/{base}")
                if current_base != owner.get("base_sha"):
                    lines.extend(["**Stale: the target branch has changed.**", ""])
                conclusion = _cell(owner.get("conclusion", "unavailable"))
                run = int(owner["run_id"])
                lines.extend(
                    [
                        f"Qualification: **{conclusion}**",
                        "",
                        f"[Actions run {run}]({self._repo.removesuffix('/blob')}/actions/runs/{run})",
                        "",
                        "Candidate evidence only; not a qualified main/dev release.",
                        "",
                        "| Step | Qualification | Passed | Failed/errors | Skipped |",
                        "| --- | --- | ---: | ---: | ---: |",
                    ]
                )
                for step in sorted(
                    {
                        path.split("/")[0]
                        for path in evidence
                        if re.match(r"^step[0-9]{4}/manifest\.json$", path)
                    }
                ):
                    result = self._step(
                        step,
                        owner["merge_sha"],
                        build,
                        set(),
                        evidence,
                        folder,
                        candidate=True,
                    )
                    lines.append(f"| [{step}](steps/{step}/) | {result} |")
            else:
                lines.append("No current candidate evidence is published.")
        else:
            lines.append("No PR output has been published.")
        _page(folder / "_index.md", "PR preview", "\n".join(lines))
        _page(
            folder / "steps/_index.md", "PR steps", "Candidate qualification evidence."
        )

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
        latest = next(
            (
                step
                for step in reversed(steps)
                if f"{step}/docs/modeling.json" in evidence
            ),
            None,
        )
        if latest and build:
            data = self._modeling_data(build, latest, evidence, head=head)
            if data is not None:
                _modeling_pages(folder, data)
                lines[2:2] = [
                    "[API Reference](api/) · [Cheatsheet](cheatsheet/)",
                    "",
                ]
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
        *,
        candidate: bool = False,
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
                f"Qualification: **{_cell(status)}**",
                "",
                f"Qualified source: `{_cell(manifest.get('source_sha', 'Unavailable'))}`",
                "",
            ]
        )
        source = None if candidate else qualified or (head if not manifest else None)
        files = set(self._source.files(source)) if source else set()
        if candidate:
            if head:
                lines.extend([f"[Tested source]({self._link(head, step)})", ""])
        elif not qualified and manifest:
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
                    (
                        "/ir.json",
                        "/diagnostic.json",
                        "/exit_status.json",
                        "/execution.json",
                        "/verification.json",
                    )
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
                if not path.startswith(f"{step}/examples/"):
                    continue
                if path.endswith("/preview.png"):
                    raw = self._repo.replace(
                        "https://github.com/", "https://raw.githubusercontent.com/"
                    ).removesuffix("/blob")
                    lines.extend(
                        [
                            "## Actual backend preview",
                            "",
                            f"![Backend preview]({raw}/{build}/{quote(path, safe='/')})",
                            "",
                        ]
                    )
                elif path.endswith("/session.md"):
                    name = path.removeprefix(step + "/")
                    lines.extend(
                        [
                            f"## [{name}]({self._link(build, path)})",
                            "",
                            _code(self._source.read(build, path), "text"),
                            "",
                        ]
                    )
            lines.extend(["## API documentation", ""])
            data = self._modeling_data(
                build, step, evidence, head=head, candidate=candidate
            )
            if data is not None:
                _modeling_pages(folder / "steps" / step, data)
                lines.extend(["- [API Reference](api/)", "- [Cheatsheet](cheatsheet/)"])
            for name in ("reference", "concepts"):
                path = f"{step}/docs/{name}.md"
                if path in evidence:
                    text = self._source.read(build, path)
                    if candidate:
                        text = _code(text, "text")
                    else:
                        for artifact in (
                            "ir.json",
                            "execution.json",
                            "verification.json",
                        ):
                            text = text.replace(
                                f"../examples/single_box/{artifact}",
                                self._link(
                                    build, f"{step}/examples/single_box/{artifact}"
                                ),
                            )
                        text = text.replace(
                            "../examples/stub_single_box/execution.json",
                            self._link(
                                build, f"{step}/examples/stub_single_box/execution.json"
                            ),
                        )
                        text = text.replace(
                            "../examples/join/ir.json",
                            self._link(build, f"{step}/examples/join/ir.json"),
                        )
                    _page(
                        folder / "steps" / step / name / "index.md",
                        "Developer Reference"
                        if name == "reference"
                        else "Developer Concepts",
                        text,
                    )
                    label = (
                        "Developer Reference"
                        if name == "reference"
                        else "Developer Concepts"
                    )
                    lines.append(f"- [{label}]({name}/)")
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

    def _modeling_data(
        self,
        build: str,
        step: str,
        evidence: set[str],
        *,
        head: str | None,
        candidate: bool = False,
    ) -> dict[str, Any] | None:
        path = f"{step}/docs/modeling.json"
        if path not in evidence:
            return None
        data = json.loads(self._source.read(build, path))
        if data.get("schema") != 1 or data.get("step") != step:
            raise ValueError("Invalid modeling evidence metadata")
        manifest = json.loads(self._source.read(build, f"{step}/manifest.json"))
        revision = manifest.get("source_sha", "")
        data["source_sha"] = revision
        result = manifest.get("result", "unavailable")
        if candidate:
            result = f"Candidate — {result}; not an accepted release"
        elif revision != head:
            result = f"{result} (stale)"
        data["qualification"] = result
        for op in data["operations"]:
            links = {}
            for name, relative in op["evidence"].items():
                target = f"{step}/{relative.removeprefix('../')}"
                if target in evidence:
                    links[name] = self._link(build, target)
            op["evidence"] = links
        return data

    def _link(self, revision: str, path: str) -> str:
        return f"{self._repo}/{revision}/{quote(path, safe='/')}"


def _modeling_pages(folder: Path, data: dict[str, Any]) -> None:
    categories: dict[str, list[dict[str, Any]]] = {}
    titles = {}
    for op in data["operations"]:
        operation_anchor(op["id"])
        parts = op["id"].split(".")[:-1]
        for depth, category in enumerate(op["categories"], start=1):
            key = "/".join(parts[:depth])
            if key != category["id"]:
                raise ValueError(f"Invalid category path: {key}")
            categories.setdefault(key, []).append(op)
            titles[key] = category["title"]
    links = [
        f"- [{_cell(titles[key])}]({key}/)" for key in categories if "/" not in key
    ]
    geometry = data.get("geometry_types", [])
    if geometry:
        links.append("- [Geometry](geometry/)")
        geometry_links = []
        for entry in geometry:
            name = entry["name"]
            slug = name.lower()
            if not slug.isidentifier():
                raise ValueError(f"Invalid geometry type: {name}")
            geometry_links.append(f"- [{name}]({slug}/)")
            _page(
                folder / "api" / "geometry" / slug / "index.md",
                name,
                render_geometry(entry),
            )
        _page(
            folder / "api/geometry/_index.md",
            "Geometry",
            "Backend-neutral geometric value types.\n\n"
            + "\n".join(geometry_links),
        )
    reference = render_reference(data, geometry_path="geometry/")
    navigation = "\n".join(["## Categories", "", *links, ""])
    _page(folder / "api/_index.md", "API Reference", navigation + "\n" + reference)
    for key, operations in categories.items():
        subset = {**data, "operations": operations}
        children = [
            f"- [{_cell(titles[child])}]({child.rsplit('/', 1)[-1]}/)"
            for child in categories
            if child.rpartition("/")[0] == key
        ]
        geometry_path = "../" * len(key.split("/")) + "geometry/"
        body = "\n".join(
            [
                *children,
                "",
                render_reference(
                    subset, geometry_path=geometry_path, include_geometry=False
                ),
            ]
        )
        _page(folder / "api" / key / "_index.md", titles[key], body)
    _page(
        folder / "cheatsheet/index.md",
        "Cheatsheet",
        render_cheatsheet(data, "../api/"),
    )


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
        .replace("[", "&#91;")
        .replace("]", "&#93;")
        .replace("`", "&#96;")
        .replace("\n", " ")
        .replace("{{", "&#123;&#123;")
    )


def _code(text: str, language: str) -> str:
    text = text.replace("{{", "{\u200b{")
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{text.rstrip()}\n{fence}"
