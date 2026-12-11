"""Generate reader-oriented Markdown from immutable source and evidence."""

import json
import posixpath
import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

from forge_dev_tools.agent_bundle import guide_records
from forge_dev_tools.archive import PARKED_STEPS
from forge_dev_tools.pages.content.api_pages import reader_routes, write_modeling_pages
from forge_dev_tools.pages.content.markdown import code_block, table_cell, write_page
from forge_dev_tools.pages.content.site_data import (
    write_developer_data,
    write_modeling_data,
)
from forge_dev_tools.pages.content.test_reports import TestReport, coverage_percent
from forge_dev_tools.pages.git_source import GitSource, blob_link, source_prefix
from forge_dev_tools.pages.inputs.example_artifacts import read_example_cases
from forge_dev_tools.pages.inputs.modeling import ModelingInputs
from forge_dev_tools.pages.inputs.qualification import QualificationInputs
from forge_dev_tools.published_evidence import published_baseline


class SiteGenerator:
    """Present stable, development and shared PR evidence without executing models."""

    def __init__(self, source: GitSource, repository: str) -> None:
        """Configure the source reader and raw artifact link owner."""
        self._source = source
        self._inputs = QualificationInputs(source)
        self._modeling = ModelingInputs(source, self._inputs, repository)
        self._repo = f"https://github.com/{repository}/blob"

    def generate(
        self,
        output: Path,
        history: Path | None = None,
        *,
        data_root: Path | None = None,
        include_history: bool = True,
    ) -> None:
        """Generate current content and, by default, independent history roots."""
        history = history if history is not None else output.parent / "history-content"
        if data_root is not None:
            write_modeling_data(data_root, "candidate", {})
            write_developer_data(data_root, "candidate", {})
        for lane in ("main", "dev", "test"):
            self.generate_lane(
                lane,
                output,
                history,
                data_root=data_root,
                include_history=include_history,
            )

    def generate_lane(
        self,
        lane: str,
        output: Path,
        history: Path,
        *,
        data_root: Path | None = None,
        test_build: str | None = None,
        independent: bool = False,
        include_history: bool = True,
    ) -> None:
        """Stage one lane; independent output never reads another source lane."""
        if lane == "test":
            self._pr_lane(output / ("test" if independent else "pr"), build=test_build)
            return
        if test_build is not None:
            raise ValueError("Explicit test evidence is only valid for the test lane")
        if lane not in {"main", "dev"}:
            raise ValueError(f"Unknown documentation lane: {lane}")
        if data_root is not None:
            write_modeling_data(data_root, lane, {})
            if lane == "dev":
                write_developer_data(data_root, lane, {})
        folder = output if lane == "main" else output / lane
        self._lane(
            lane,
            folder,
            history / lane,
            data_root=data_root,
            independent=independent,
            include_history=include_history,
        )

    def _pr_lane(self, folder: Path, *, build: str | None = None) -> None:
        selected = self._inputs.candidate(build)
        build, evidence, owner = selected.build, selected.evidence, selected.owner
        lines = [
            "{{< forge-home-info >}}",
            "",
            "Claim this single slot using the pr-output label on an open PR.",
            "",
        ]
        if build and owner is not None:
            status = selected.status
            lines.extend(
                [
                    f"Claim status: **{table_cell(status)}**",
                    "",
                    f"Evidence revision: `{build}`",
                    "",
                ]
            )
            if selected.number is not None:
                number = selected.number
                lines.extend(
                    [
                        f"Owner: [PR #{number}]({self._repo.removesuffix('/blob')}/pull/{number})",
                        "",
                        f"Head: `{table_cell(owner.get('head_sha', ''))}`",
                        "",
                        f"Tested merge revision: `{table_cell(owner.get('merge_sha', ''))}`",
                        "",
                    ]
                )
            if status == "published":
                if selected.stale:
                    lines.extend(["**Stale: the target branch has changed.**", ""])
                conclusion = table_cell(owner.get("conclusion", "unavailable"))
                run = selected.run
                lines.extend(
                    [
                        f"Qualification: **{conclusion}**",
                        "",
                        f"[Actions run {run}]({self._repo.removesuffix('/blob')}/actions/runs/{run})",
                        "",
                        "Candidate evidence only; not a qualified main/dev release.",
                        "",
                        "{{< /forge-home-info >}}",
                        "",
                        "| Step | Qualification | Passed | Failed/errors | Skipped |",
                        "| --- | --- | ---: | ---: | ---: |",
                    ]
                )
                candidate_folder = None
                for step in selected.steps:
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
                    step_folder = folder / "steps" / step
                    if (step_folder / "api/_index.md").is_file():
                        candidate_folder = step_folder
                if candidate_folder is not None:
                    lines[0:0] = reader_routes(
                        walkthroughs=(
                            candidate_folder / "modeling-guide/index.md"
                        ).is_file(),
                        authoring=False,
                        specifications=(
                            candidate_folder / "specifications/_index.md"
                        ).is_file(),
                        verification=(
                            candidate_folder
                            / "specifications/verification-matrix/index.md"
                        ).is_file(),
                        prefix=candidate_folder.relative_to(folder).as_posix() + "/",
                    )
            else:
                lines.extend(
                    [
                        "No current candidate evidence is published.",
                        "",
                        "{{< /forge-home-info >}}",
                    ]
                )
        else:
            lines.extend(
                ["No PR output has been published.", "", "{{< /forge-home-info >}}"]
            )
        write_page(folder / "_index.md", "PR preview", "\n".join(lines))
        write_page(
            folder / "steps/_index.md", "PR steps", "Candidate qualification evidence."
        )

    def _lane(
        self,
        lane: str,
        folder: Path,
        history: Path,
        *,
        data_root: Path | None = None,
        independent: bool = False,
        include_history: bool = True,
    ) -> None:
        inputs = self._inputs.lane(lane)
        head, build = inputs.head, inputs.build
        source_files, evidence = inputs.source_files, inputs.evidence
        steps, latest = inputs.steps, inputs.latest
        current_root, manifest = inputs.current_root, inputs.manifest
        lines: list[str] = []
        information = [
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
        if steps:
            information.extend([f"Latest source step: **{steps[-1]}**", ""])
        if not build:
            information.extend(
                ["**No qualified build is published for this lane yet.**", ""]
            )
        if latest and build:
            qualified_source = manifest.get("source_sha", "Unavailable")
            if current_root and f"{current_root}/adoption.json" in evidence:
                identity = self._inputs.adopted_identity(build, current_root, manifest)
                qualified_source = identity["source_sha"]
                information.extend(
                    [
                        f"Original execution: `{identity['execution_source_sha']}` "
                        "(adopted evidence; no tests re-executed).",
                        "",
                    ]
                )
            information.extend(
                [
                    (
                        f"Latest published qualification: **{latest} (current revision)**"
                        if current_root
                        else f"Latest published qualification: **[{latest}](history/{latest}/)**"
                    ),
                    "",
                    f"Qualified source: `{table_cell(qualified_source)}`",
                    "",
                ]
            )
            lines.extend(["[Development history](history/)", ""])
            data = self._modeling.read(
                build,
                latest,
                evidence,
                head=head,
                catalog=data_root is not None,
                evidence_root=current_root,
            )
            if data is not None:
                if data_root is not None:
                    write_modeling_data(data_root, lane, data)
                walkthroughs = write_modeling_pages(
                    folder,
                    data,
                    native_specifications=data_root is not None,
                    compact_reference=True,
                    example_lane=lane if data_root is not None else None,
                )
                revision = data.get("source_sha", "")
                guide_source = self._source.revision(revision) if revision else None
                has_guide = self._authoring_page(folder, latest, guide_source)
                lines[0:0] = reader_routes(
                    walkthroughs=walkthroughs,
                    authoring=has_guide,
                    specifications=bool(data.get("specifications")),
                    examples=data_root is not None and bool(data.get("specifications")),
                )
            else:
                for name in ("reference", "concepts"):
                    document = f"{current_root or latest}/docs/{name}.md"
                    if document in evidence:
                        label = (
                            "Developer Reference"
                            if name == "reference"
                            else "Developer Concepts"
                        )
                        text = self._evidence_links(
                            self._source.read(build, document),
                            current_root or latest,
                            build,
                            evidence,
                        )
                        write_page(folder / name / "index.md", label, text)
                        lines.append(f"- [{label}]({name}/)")
        if (
            lane == "dev"
            and data_root is not None
            and build
            and "agent/developer-data.json" in evidence
        ):
            developer = json.loads(
                self._source.read(build, "agent/developer-data.json")
            )
            bundle = json.loads(self._source.read(build, "agent/manifest.json"))
            if (
                developer.get("source_sha") != bundle.get("source_sha")
                or len(developer["topics"]) != bundle.get("topics")
                or len(developer["tests"]) != bundle.get("declared_tests")
            ):
                raise ValueError("Developer bundle identity differs")
            baseline, _ = published_baseline(
                evidence,
                lambda path: self._source.read(build, path),
                developer["source_sha"],
            )
            if baseline["status"] == "available":
                developer["accepted_baseline"] = {
                    **baseline,
                    "manifest_link": self._link(build, baseline["manifest"]),
                    "verification_link": self._link(build, baseline["verification"]),
                }
                if "agent/evidence/index.json" in evidence:
                    published = json.loads(
                        self._source.read(build, "agent/evidence/index.json")
                    )
                    if all(
                        published.get(key) == value for key, value in baseline.items()
                    ):
                        developer["accepted_baseline"]["index_link"] = self._link(
                            build, "agent/evidence/index.json"
                        )
            if head:
                # The authored guidance is current source, not observed test data.
                # A Markdown-only change must not require a new CAD build.
                directories = {
                    parent.as_posix()
                    for path in source_files
                    for parent in Path(path).parents
                }

                def path_kind(path: str) -> str | None:
                    if path in source_files:
                        return "blob"
                    return "tree" if path in directories else None

                guides = guide_records(
                    f"{self._repo}/{head}",
                    lambda path: self._source.read(head, path),
                    path_kind,
                )
                if guides:
                    developer["guides"] = guides
                    developer["guidance_source_sha"] = head
            write_developer_data(data_root, lane, developer, head=head, build=build)
            lines[0:0] = [
                "[Developer documentation](developer/) — architecture, development, "
                "tests and evidence.",
                "",
            ]
        if latest is None:
            if build:
                information.extend(
                    ["**No passed qualification is available for this lane.**", ""]
                )
            lines.extend(["[Development history](history/)", ""])
        if include_history:
            self._history_lane(
                lane, history, steps, head, build, source_files, evidence
            )
        else:
            information.extend(["History is published independently.", ""])
        # Navigation is the reader's first task; publication facts follow it.
        route_end = "{{< /forge-routes >}}"
        position = lines.index(route_end) + 2 if route_end in lines else len(lines)
        lines[position:position] = [
            "{{< forge-home-info >}}",
            "",
            *information,
            "{{< /forge-home-info >}}",
            "",
        ]
        lines.extend(["", "## Project documentation", ""])
        if head:
            for name in ("requirements", "architecture", "design-impact", "plan"):
                revision = (
                    self._source.revision("refs/remotes/origin/dev")
                    if name == "plan" and not independent
                    else head
                )
                if independent and name == "plan" and lane == "main":
                    # Stable output links to the live development landing, not its source.
                    lines.append("- [Development plan](dev/guide/plan/)")
                    continue
                if not revision:
                    continue
                files = set(self._source.files(revision))
                path = _project_document(name, files)
                if path is None:
                    continue
                title = name.replace("-", " ").title()
                if name == "plan":
                    # Retain the public navigation without publishing working notes.
                    text = (
                        "The development plan is a live, non-normative work record. "
                        "It coordinates work order; it is not an accepted contract.\n\n"
                        f"[Open current development plan]({self._link(revision, path)})"
                    )
                    title = "Development plan"
                else:
                    text = self._source.read(revision, path)
                    if path.startswith("docs/dhf/"):
                        text = self._project_document_links(text, revision, path, files)
                        text = (
                            f"[Controlled source]({self._link(revision, path)})\n\n"
                            + text
                        )
                write_page(folder / "guide" / name / "index.md", title, text)
                lines.append(f"- [{title}](guide/{name}/)")
        write_page(
            folder / "_index.md",
            "Stable" if lane == "main" else "Development",
            "\n".join(lines),
        )

    def _history_lane(
        self,
        lane: str,
        folder: Path,
        steps: list[str],
        head: str | None,
        build: str | None,
        source_files: set[str],
        evidence: set[str],
    ) -> None:
        """Render the independent history overview and exact step pages."""
        lines = [
            "[Return to current documentation](../)",
            "",
            f"Lane: **{'Stable' if lane == 'main' else 'Development'}**",
            "",
            f"Evidence revision: `{build or 'Unavailable'}`",
            "",
            "| Step | Scope | Qualification | Passed | Failed/errors | Skipped |",
            "| --- | --- | --- | ---: | ---: | ---: |",
        ]
        parked = {step for step in PARKED_STEPS if steps and step <= steps[-1]}
        for step in sorted(set(steps) | parked, reverse=True):
            if step not in steps:
                lines.append(f"| {step} | — | Parked (not accepted) | — | — | — |")
                continue
            result = self._step(
                step, head, build, source_files, evidence, folder, section=""
            )
            lines.append(f"| [{step}]({step}/) | {result} |")
        if not steps:
            lines.extend(["", "No development steps have been published."])
        write_page(folder / "_index.md", "Development history", "\n".join(lines))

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
        section: str = "steps",
    ) -> str:
        step_folder = folder / section / step
        lines: list[str] = ["[History overview](../)", ""] if not section else []
        selected = self._inputs.step(step, head, build, evidence, candidate=candidate)
        manifest, status = selected.manifest, selected.status
        source, files = selected.source, selected.files
        gates = manifest.get("gates", {})
        lines.extend(
            [
                f"Qualification: **{table_cell(status)}**",
                "",
                f"Qualified source: `{table_cell(manifest.get('source_sha', 'Unavailable'))}`",
                "",
            ]
        )
        prefix = source_prefix(step, files)
        if candidate and head:
            path = prefix.rstrip("/")
            lines.extend([f"[Tested source]({self._link(head, path)})", ""])
        if manifest and not source:
            lines.extend(
                ["Tested source is unavailable; current source is not substituted.", ""]
            )
        readme = f"{prefix}README.md"
        if source and readme in files:
            lines.extend(
                [
                    f"[Step design and README]({self._link(source, readme)})",
                    "",
                ]
            )
        design_log = _controlled_source("design-log.md", prefix, files)
        if source and design_log:
            lines.extend([f"[Design log]({self._link(source, design_log)})", ""])
        lines.extend(
            self._model_results(
                step, source, files, build if manifest else None, evidence
            )
        )
        counts = [0, 0, 0]
        if build and manifest:
            lines.extend(
                ["## Qualification checks", "", "| Gate | Status |", "| --- | --- |"]
            )
            for name, result in manifest.get("layer_status", gates).items():
                lines.append(f"| {table_cell(name)} | {table_cell(result)} |")
            for name, result in manifest.get("checks", {}).items():
                reason = result.get("reason", "")
                lines.append(
                    f"| {table_cell(name)} | {table_cell(result['status'] + ' ' + reason)} |"
                )
            lines.extend(["## API documentation", ""])
            data = self._modeling.read(
                build, step, evidence, head=head, candidate=candidate
            )
            if data is not None:
                walkthroughs = write_modeling_pages(
                    step_folder, data, compact_reference=candidate
                )
                if walkthroughs:
                    lines.append("- [Modeling Guide](modeling-guide/)")
                if not candidate and self._authoring_page(step_folder, step, source):
                    lines.append("- [Model Authoring Guide](model-authoring/)")
                lines.extend(["- [API Reference](api/)", "- [Cheatsheet](cheatsheet/)"])
                lines.append(
                    "- [Specifications](specifications/)"
                    if data.get("specifications")
                    else "- Specification not yet available for this revision."
                )
            for name in ("reference", "concepts"):
                path = f"{step}/docs/{name}.md"
                if path in evidence:
                    text = self._source.read(build, path)
                    if candidate:
                        text = code_block(text, "text")
                    else:
                        text = self._evidence_links(text, step, build, evidence)
                    write_page(
                        step_folder / name / "index.md",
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
                            f"| {table_cell(case.name)} | {case.status} | {table_cell(case.seconds)} |"
                        )
                    for case in report.cases:
                        if case.detail:
                            lines.extend(
                                [
                                    "",
                                    f"**{table_cell(case.name)}**",
                                    "",
                                    code_block(case.detail, "text"),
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
        write_page(
            step_folder / "_index.md",
            step,
            "\n".join(lines),
            exclude_sidebar=not section,
        )
        totals = " | ".join(str(value) for value in counts) if manifest else "— | — | —"
        if not section:
            scope = self._history_scope(step, source, files, prefix)
            return f"{table_cell(scope)} | {status} | {totals}"
        return f"{status} | {totals}"

    def _history_scope(
        self, step: str, source: str | None, files: set[str], prefix: str
    ) -> str:
        """Use only the selected source's own milestone heading."""
        if source:
            pattern = rf"^#+\s+step\s*{int(step[4:]):04d}\s*[-–—:]\s*(.+)$"
            design_log = _controlled_source("design-log.md", prefix, files)
            for path in (prefix + "README.md", design_log):
                if path and path in files:
                    heading = re.search(
                        pattern, self._source.read(source, path), re.I | re.M
                    )
                    if heading:
                        return heading.group(1).strip()
        return "—"

    def _authoring_page(self, folder: Path, step: str, source: str | None) -> bool:
        """Render only the authoring guide from the matching source snapshot."""
        if not source:
            return False
        files = set(self._source.files(source))
        prefix = source_prefix(step, files)
        path = _controlled_source("model-authoring.md", prefix, files)
        if path is None:
            return False
        text = self._project_document_links(
            self._source.read(source, path), source, path, files
        )
        # Hugo renders the page title; do not repeat the authored H1.
        text = re.sub(r"\A# [^\n]+\n+", "", text, count=1)
        write_page(folder / "model-authoring/index.md", "Model Authoring Guide", text)
        return True

    def _model_results(
        self,
        step: str,
        source: str | None,
        files: set[str],
        build: str | None,
        evidence: set[str],
    ) -> list[str]:
        prefix = f"{step}/examples/"
        models: dict[str, dict[str, str]] = {}
        for path in sorted(evidence) if build else []:
            if path.startswith(prefix):
                case, separator, artifact = path.removeprefix(prefix).partition("/")
                if separator:
                    if case.startswith("stub_"):
                        case = case.removeprefix("stub_")
                        artifact = f"stub/{artifact}"
                    models.setdefault(case, {})[artifact] = path

        sources: dict[str, str] = {}
        cases = (
            read_example_cases(self._source, build, step, step, evidence)
            if build
            else {}
        )
        source_prefix = f"{source_prefix(step, files)}examples/"
        for path in sorted(files) if source else []:
            if path.startswith(source_prefix) and path.endswith("/model.py"):
                relative = path.removeprefix(source_prefix)
                case = cases.get(
                    f"examples/{relative}",
                    relative.removesuffix("model.py").rstrip("/"),
                )
                sources[case] = path
                models.setdefault(case, {})

        if not models:
            return []
        lines = ["## Model results" if build else "## Model source", ""]
        if source and not build:
            lines.extend(["Current unqualified source.", ""])
        for case in sorted(
            models,
            key=lambda name: (
                "preview.png" not in models[name],
                sources.get(name) != f"{source_prefix}model.py",
                name,
            ),
        ):
            artifacts = models[case]
            title = case.replace("_", " ").replace("-", " ").capitalize()
            title = title or "Root model"
            lines.extend([f"### {table_cell(title)}", ""])
            if build and "preview.png" in artifacts:
                raw = self._repo.replace(
                    "https://github.com/", "https://raw.githubusercontent.com/"
                ).removesuffix("/blob")
                url = f"{raw}/{build}/{quote(artifacts['preview.png'], safe='/')}"
                lines.extend(
                    [f"[![{table_cell(title)} — native preview]({url})]({url})", ""]
                )
            if build and "verification.json" in artifacts:
                verification = json.loads(
                    self._source.read(build, artifacts["verification.json"])
                )
                status = table_cell(str(verification.get("result", "unavailable")))
                observed = verification.get("observed", {})
                summary = f"Geometry verification: **{status}**."
                if isinstance(observed, list):
                    summary += f" Bodies: {len(observed)}."
                if isinstance(observed, dict) and "volume_mm3" in observed:
                    summary += (
                        f" Volume: {table_cell(str(observed['volume_mm3']))} mm³."
                    )
                if isinstance(observed, dict) and "body_count" in observed:
                    summary += f" Bodies: {table_cell(str(observed['body_count']))}."
                lines.extend([summary, ""])
            elif build:
                lines.extend(["No native geometry verification available.", ""])

            links = []
            if source and case in sources:
                links.append(f"[Model source]({self._link(source, sources[case])})")
            if build:
                for artifact, label in (
                    ("model.sc", "Native model"),
                    ("verification.json", "Verification"),
                    ("ir.json", "IR"),
                    ("execution.json", "Execution"),
                    ("session.md", "Session log"),
                    ("session.json", "Session JSON"),
                    ("diagnostic.json", "Diagnostic"),
                    ("exit_status.json", "Exit status"),
                    ("stub/execution.json", "Simulated execution"),
                ):
                    if artifact in artifacts:
                        links.append(
                            f"[{label}]({self._link(build, artifacts[artifact])})"
                        )
            if links:
                lines.extend([" · ".join(links), ""])
            if source and case in sources:
                lines.extend(
                    [code_block(self._source.read(source, sources[case]), "python"), ""]
                )
            log_paths = [
                (artifact, path)
                for artifact, path in sorted(artifacts.items())
                if artifact.startswith(("logs/", "stub/logs/"))
            ]
            if build and log_paths:
                lines.extend(["#### Logging", ""])
                for artifact, path in log_paths:
                    label = table_cell(artifact.removeprefix("logs/"))
                    lines.append(f"- [{label}]({self._link(build, path)})")
                lines.append("")
        return lines

    def _project_document_links(
        self, text: str, revision: str, path: str, files: set[str]
    ) -> str:
        """Resolve existing repository-relative links at the exact source revision."""

        def link(match: re.Match[str]) -> str:
            target, anchor = match.group(1), match.group(2) or ""
            if ":" in target or target.startswith("/"):
                return match.group(0)
            resolved = posixpath.normpath(
                posixpath.join(posixpath.dirname(path), target)
            )
            if resolved not in files:
                return match.group(0)
            return f"]({self._link(revision, resolved)}{anchor})"

        return re.sub(r"\]\(([^)#\s]+)(#[^)]*)?\)", link, text)

    def _evidence_links(
        self, text: str, step: str, build: str, evidence: set[str]
    ) -> str:
        """Resolve generated example links against this exact build inventory."""
        lines = []
        fence: str | None = None
        for line in text.splitlines(keepends=True):
            content = line.rstrip("\r\n")
            ending = line[len(content) :]
            mark = re.fullmatch(r" {0,3}(`{3,}|~{3,})(.*)", content)
            if mark:
                token, suffix = mark.groups()
                if fence is None:
                    fence = token
                elif (
                    token[0] == fence[0]
                    and len(token) >= len(fence)
                    and not suffix.strip()
                ):
                    fence = None
                lines.append(line)
                continue
            match = (
                re.fullmatch(r"\[([^\]\n]+)\]\(\.\./examples/([^\s)]+)\)", content)
                if fence is None
                else None
            )
            if match is None:
                lines.append(line)
                continue
            label, target = match.groups()
            path = f"{step}/examples/{target}"
            if (
                re.fullmatch(r"[A-Za-z0-9_./-]+", target)
                and all(part not in ("", ".", "..") for part in target.split("/"))
                and path in evidence
            ):
                lines.append(f"[{label}]({self._link(build, path)}){ending}")
            else:
                lines.append(f"{label} — evidence unavailable.{ending}")
        return "".join(lines)

    def _link(self, revision: str, path: str) -> str:
        return blob_link(self._repo, revision, path)


def _project_document(name: str, files: set[str]) -> str | None:
    """Find a controlled source or the explicit non-normative plan entry."""
    modern = {
        "requirements": "docs/dhf/requirements/README.md",
        "architecture": "docs/dhf/architecture/README.md",
        "design-impact": "docs/dhf/risks/design-impact.md",
        "plan": "docs/notes/plan.md",
    }[name]
    legacy = f"docs/{name}.md"
    if modern in files and legacy in files:
        raise ValueError(f"Mixed DHF and legacy project document: {name}")
    if modern in files:
        return modern
    return legacy if legacy in files else None


def _controlled_source(name: str, prefix: str, files: set[str]) -> str | None:
    """Resolve a controlled source at its own current or historical location."""
    current = f"{prefix}docs/dhf/{name}"
    legacy = prefix + name
    if current in files and legacy in files:
        raise ValueError(f"Mixed current and historical source: {name}")
    if current in files:
        return current
    return legacy if legacy in files else None
