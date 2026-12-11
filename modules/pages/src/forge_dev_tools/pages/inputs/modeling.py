"""Read modeling definitions and resolve their qualification evidence."""

import json
import re
from typing import Any
from urllib.parse import quote

from forge_dev_tools.pages.git_source import GitSource, blob_link, source_prefix
from forge_dev_tools.pages.inputs.example_artifacts import read_example_cases
from forge_dev_tools.pages.inputs.qualification import QualificationInputs


class ModelingInputs:
    """Resolve modeling data without rendering or publishing a page."""

    def __init__(
        self, source: GitSource, qualification: QualificationInputs, repository: str
    ) -> None:
        """Use the same immutable source and qualification selection as the caller."""
        self._source = source
        self._inputs = qualification
        self._repo = f"https://github.com/{repository}/blob"

    def read(
        self,
        build: str,
        step: str,
        evidence: set[str],
        *,
        head: str | None,
        candidate: bool = False,
        catalog: bool = False,
        evidence_root: str | None = None,
    ) -> dict[str, Any] | None:
        """Read the selected modeling data and its available evidence."""
        root = evidence_root or step
        path = f"{root}/docs/modeling.json"
        if path not in evidence:
            return None
        data = json.loads(self._source.read(build, path))
        if data.get("schema") != 1 or data.get("step") != step:
            raise ValueError("Invalid modeling evidence metadata")
        manifest = json.loads(self._source.read(build, f"{root}/manifest.json"))
        revision = manifest.get("source_sha", "")
        execution = revision
        adopted = f"{root}/adoption.json" in evidence
        if adopted:
            if candidate or not root.startswith("current/"):
                raise ValueError("Adoption is restricted to current durable evidence")
            identity = self._inputs.adopted_identity(build, root, manifest)
            revision = identity["source_sha"]
            execution = identity["execution_source_sha"]
            data["execution_source_sha"] = execution
            data["adoption_link"] = self._link(build, f"{root}/adoption.json")
        data["source_sha"] = revision
        result = manifest.get("result", "unavailable")
        if candidate:
            result = f"Candidate — {result}; not an accepted release"
        elif adopted:
            result = f"{result} (adopted)" if revision == head else f"{result} (stale)"
        elif not self._inputs.matches_step(
            step, self._source.revision(revision) if revision else None, head, False
        ):
            result = f"{result} (stale)"
        data["qualification"] = result
        spec_path = f"{root}/docs/specifications.json"
        if spec_path in evidence:
            specs = json.loads(self._source.read(build, spec_path))
            if specs.get("schema") != 1 or specs.get("step") != step:
                raise ValueError("Invalid specification evidence metadata")
            data["specifications"] = specs
            verification_path = f"{root}/tests/verification.json"
            if verification_path in evidence:
                observed = json.loads(self._source.read(build, verification_path))
                if (
                    observed.get("schema") != 1
                    or observed.get("step") != step
                    or observed.get("source_sha") != execution
                ):
                    data["verification_warning"] = (
                        "Stale or incompatible test evidence."
                    )
                else:
                    for test in observed["tests"]:
                        if revision:
                            test["source_link"] = (
                                self._link(revision, test["source"])
                                + f"#L{int(test['line'])}"
                            )
                        for case in test["cases"]:
                            self._case_evidence_links(case, root, build, evidence)
                    for case in observed.get("diagnostic_cases", []):
                        self._case_evidence_links(case, root, build, evidence)
                    data["verification"] = observed
        source_ref = self._source.revision(revision) if catalog and revision else None
        source_files = set(self._source.files(source_ref)) if source_ref else set()
        if source_ref:
            requirements_path = (
                source_prefix(step, source_files) + "docs/dhf/requirements/README.md"
            )
            if requirements_path in source_files:
                data["requirements_source"] = self._link(source_ref, requirements_path)
                data["requirements"] = _requirement_rows(
                    self._source.read(source_ref, requirements_path)
                )
        geometry_reports: dict[str, Any] = {}
        cases = read_example_cases(self._source, build, step, root, evidence)
        for op in data["operations"]:
            links = {}
            for name, relative in op["evidence"].items():
                target = f"{root}/{relative.removeprefix('../')}"
                if target in evidence:
                    links[name] = self._link(build, target)
            op["evidence"] = links
            for example in op["examples"]:
                filename = example.get("file", "")
                if not (
                    (catalog and filename == "examples/model.py")
                    or re.fullmatch(r"examples/[a-zA-Z0-9_/-]+/model\.py", filename)
                ):
                    continue
                directory = filename.removeprefix("examples/").removesuffix("model.py")
                case = cases.get(filename, directory.rstrip("/"))
                prefix = f"{root}/examples/{case}/" if case else f"{root}/examples/"
                artifacts = {}
                for name, label in (
                    ("model.sc", "Native model"),
                    ("verification.json", "Geometry verification"),
                    ("restored.sc", "Reopened and restored model"),
                    ("reopen-session.json", "Saved-edit trace"),
                ):
                    target = prefix + name
                    if target in evidence:
                        artifacts[label] = self._link(build, target)
                if catalog:
                    for name, label in (
                        ("session.json", "Native session trace"),
                        ("ir.json", "IR"),
                        ("execution.json", "Execution evidence"),
                        ("diagnostic.json", "Diagnostic"),
                        ("exit_status.json", "Exit status"),
                    ):
                        target = prefix + name
                        if target in evidence:
                            artifacts[label] = self._link(build, target)
                    report_path = prefix + "verification.json"
                    if report_path in evidence:
                        if report_path not in geometry_reports:
                            geometry_reports[report_path] = json.loads(
                                self._source.read(build, report_path)
                            )
                        example["geometry_verification"] = geometry_reports[report_path]
                    source_path = source_prefix(step, source_files) + filename
                    if source_ref and source_path in source_files:
                        example["source_link"] = self._link(source_ref, source_path)
                example["artifacts"] = artifacts
                raw = self._repo.replace(
                    "https://github.com/", "https://raw.githubusercontent.com/"
                ).removesuffix("/blob")
                if prefix + "preview.png" in evidence:
                    target = quote(prefix + "preview.png", safe="/")
                    example["preview"] = f"{raw}/{build}/{target}"
                if catalog:
                    drawing_exports: list[dict[str, str]] = []
                    for drawing in example.get("expected", {}).get("drawings", []):
                        name = drawing.get("name")
                        if not isinstance(name, str) or not re.fullmatch(
                            r"[a-zA-Z0-9_-]+", name
                        ):
                            continue
                        exports = {"name": name}
                        for extension in ("png", "pdf", "json"):
                            target = f"{prefix}{name}.{extension}"
                            if target in evidence:
                                exports[extension] = (
                                    f"{raw}/{build}/{quote(target, safe='/')}"
                                    if extension == "png"
                                    else self._link(build, target)
                                )
                        if len(exports) > 1:
                            drawing_exports.append(exports)
                    if drawing_exports:
                        example["drawing_exports"] = drawing_exports
                variants = sorted(
                    path
                    for path in evidence
                    if path.startswith(prefix)
                    and re.fullmatch(r"preview-[^/]+\.png", path.removeprefix(prefix))
                )
                if variants:
                    example["variant_previews"] = [
                        f"{raw}/{build}/{quote(path, safe='/')}" for path in variants
                    ]
        return data

    def _case_evidence_links(
        self, case: dict[str, Any], step: str, build: str, evidence: set[str]
    ) -> None:
        report = f"{step}/{case.get('report', '')}"
        if report in evidence:
            case["report_link"] = self._link(build, report)
        for artifact in case.get("artifacts", []):
            path = f"{step}/{artifact['path']}"
            if path in evidence:
                artifact["link"] = self._link(build, path)

    def _link(self, revision: str, path: str) -> str:
        return blob_link(self._repo, revision, path)


def _requirement_rows(markdown: str) -> dict[str, dict[str, str]]:
    """Project the existing controlled requirement table without inventing links."""
    rows: dict[str, dict[str, str]] = {}
    for line in markdown.splitlines():
        if not re.match(r"^\|\s*REQ-[0-9]+\s*\|", line):
            continue
        fields = [field.strip() for field in line.strip().strip("|").split("|")]
        if len(fields) != 4:
            raise ValueError(f"Unexpected controlled requirement row: {line}")
        identifier, title, first_proof, criterion = fields
        if identifier in rows:
            raise ValueError(f"Duplicate controlled requirement: {identifier}")
        rows[identifier] = {
            "title": title,
            "first_proof": first_proof,
            "criterion": criterion,
        }
    return rows
