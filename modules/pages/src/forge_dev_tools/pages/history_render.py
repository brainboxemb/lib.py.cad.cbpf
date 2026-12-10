"""Render an independent history append, without staging old step content."""

import re
import shutil
import tomllib
from pathlib import Path
from urllib.parse import urlsplit

from forge_dev_tools.archive import PARKED_STEPS
from forge_dev_tools.pages.content.markdown import write_page
from forge_dev_tools.pages.history_projection import append_record
from forge_dev_tools.pages.site_build import (
    _hugo,
    _legacy_redirects,
    _require_history_pages,
    _stage,
)

_STEP = re.compile(r"step[0-9]{4}")


def render_append(
    site: Path,
    projection: Path,
    build: Path,
    lane: str,
    records: dict[str, dict[str, str]],
    record: dict[str, str],
) -> dict[str, dict[str, str]]:
    """Render a new step and overview only; historic pages are not Hugo inputs."""
    if lane not in {"main", "dev"} or build.exists() or build.is_symlink():
        raise ValueError("Invalid history append destination")
    updated = append_record(records, record, contiguous=lane == "dev")
    if updated is records:
        return records
    step = record["step"]
    source = projection / "content"
    if (
        {path.name for path in source.iterdir()} != {step}
        or not (source / step / "_index.md").is_file()
        or any(path.is_symlink() for path in source.rglob("*"))
    ):
        raise ValueError("Expected exactly one projected history step")
    content = build / "content"
    shutil.copytree(source, content)
    _overview(content, lane, updated)
    project = _stage(site, build / "project", "history")
    # Only the current root declares the shared repository base URL.
    config = tomllib.loads((site / "current/hugo.toml").read_text())
    root = config["baseURL"].rstrip("/") + "/"
    base = root + ("dev/" if lane == "dev" else "") + "history/"
    if not urlsplit(base).scheme:
        raise ValueError("Invalid history base URL")
    output = build / "public"
    _hugo(project, content, output / "history", base)
    _require_history_pages(output / "history", content)
    if any((output / "history").rglob("*search-data*.json")):
        raise ValueError("History append unexpectedly contains a search index")
    _legacy_redirects(output, "history")
    return updated


def _overview(content: Path, lane: str, records: dict[str, dict[str, str]]) -> None:
    """Render compact indexed rows, without reading any archived page or tag."""
    lines = [
        "[Return to current documentation](../)",
        "",
        f"Lane: **{'Stable' if lane == 'main' else 'Development'}**",
        "",
        "| Step | Scope | Qualification | Passed | Failed/errors | Skipped |",
        "| --- | --- | --- | ---: | ---: | ---: |",
    ]
    if lane == "main":
        lines[4:4] = [
            "New entries link to immutable development acceptance evidence "
            "for milestones qualified and promoted to stable.",
            "",
        ]
    parked = {step for step in PARKED_STEPS if records and step <= max(records)}
    for step in sorted(set(records) | parked, reverse=True):
        if not _STEP.fullmatch(step):
            raise ValueError("Invalid history overview step")
        if step in records:
            lines.append(f"| [{step}]({step}/) | {records[step]['row']} |")
        else:
            lines.append(f"| {step} | — | Parked (not accepted) | — | — | — |")
    write_page(content / "_index.md", "Development history", "\n".join(lines))
