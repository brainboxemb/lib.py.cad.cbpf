"""Resolve controlled documentation at exact selected source revisions."""

import re
from dataclasses import dataclass

from forge_dev_tools.pages.git_source import GitSource, source_prefix


@dataclass(frozen=True)
class SourceDocument:
    """A selected source document and the inventory used to resolve links."""

    revision: str
    path: str
    files: set[str]
    text: str


def read_project_document(
    reader: GitSource, name: str, head: str, independent: bool
) -> SourceDocument | None:
    """Read a project guide, retaining only the plan's identity, not its prose."""
    revision = (
        reader.revision("refs/remotes/origin/dev")
        if name == "plan" and not independent
        else head
    )
    if not revision:
        return None
    files = set(reader.files(revision))
    path = project_document_path(name, files)
    if path is None:
        return None
    text = "" if name == "plan" else reader.read(revision, path)
    return SourceDocument(revision, path, files, text)


def read_authoring_document(
    reader: GitSource, step: str, source: str | None
) -> SourceDocument | None:
    """Select the authoring guide from the matching source snapshot."""
    if not source:
        return None
    files = set(reader.files(source))
    prefix = source_prefix(step, files)
    path = controlled_source("model-authoring.md", prefix, files)
    if path is None:
        return None
    return SourceDocument(source, path, files, reader.read(source, path))


def history_scope(
    reader: GitSource, step: str, source: str | None, files: set[str], prefix: str
) -> str:
    """Use only the selected source's own milestone heading."""
    if source:
        pattern = rf"^#+\s+step\s*{int(step[4:]):04d}\s*[-–—:]\s*(.+)$"
        design_log = controlled_source("design-log.md", prefix, files)
        for path in (prefix + "README.md", design_log):
            if path and path in files:
                heading = re.search(
                    pattern, reader.read(source, path), re.I | re.M
                )
                if heading:
                    return heading.group(1).strip()
    return "—"


def project_document_path(name: str, files: set[str]) -> str | None:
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


def controlled_source(name: str, prefix: str, files: set[str]) -> str | None:
    """Resolve a controlled source at its own current or historical location."""
    current = f"{prefix}docs/dhf/{name}"
    legacy = prefix + name
    if current in files and legacy in files:
        raise ValueError(f"Mixed current and historical source: {name}")
    if current in files:
        return current
    return legacy if legacy in files else None
