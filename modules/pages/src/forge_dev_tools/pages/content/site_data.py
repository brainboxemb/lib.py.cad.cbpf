"""Stage already validated modeling evidence as data, not page markup."""

import json
import re
from pathlib import Path
from typing import Any

# Reader classification is intentionally independent of canonical operation IDs.
_READER_CATEGORIES = {
    "path-elements": (
        "primitives2d.start",
        "primitives2d.line-to",
        "primitives2d.line-by",
        "primitives2d.arc-to",
        "primitives2d.arc-by",
        "primitives2d.right",
        "primitives2d.left",
        "primitives2d.up",
        "primitives2d.down",
        "primitives2d.close",
    ),
    "sheet-metal": (
        "features.sheet-metal",
        "features.contour-flange",
        "features.flange",
        "features.fold",
        "features.hem",
        "features.path-flange",
        "features.perforate",
    ),
    "plastic": (
        "features.boss",
        "features.lip",
        "features.rest",
        "features.snap-fit",
        "features.plastic-at",
        "features.plastic-on",
    ),
    "drawings": (
        "components.drawing-dimension",
        "components.drawing-faces",
        "components.drawing-linear",
        "components.drawing-note",
        "components.drawing-radial",
        "components.drawing-revision",
        "components.drawing-view",
        "components.with-drawing",
    ),
    "materials": (
        "components.material",
        "components.with-material",
        "shape3d.with-material",
        "body.with-material",  # Historical API inventories.
    ),
}


def reader_api_category(identifier: str) -> str | None:
    """Return a dedicated functional reader category for an existing API ID."""
    for category, identifiers in _READER_CATEGORIES.items():
        if identifier in identifiers:
            return category
    return None


def write_modeling_data(root: Path, lane: str, data: dict[str, Any]) -> None:
    """Preserve the enriched evidence for the current Hugo content adapter."""
    if lane not in {"main", "dev", "candidate"}:
        raise ValueError(f"Unknown current modeling lane: {lane}")
    path = root / "forge" / "modeling" / f"{lane}.json"
    if not data.get("specifications"):
        path.unlink(missing_ok=True)
        return
    categories = {
        op["id"]: category
        for op in data.get("operations", [])
        if (category := reader_api_category(op["id"])) is not None
    }
    staged = {**data, "api_reader_categories": categories} if categories else data
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(staged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def write_developer_data(
    root: Path,
    lane: str,
    data: dict[str, Any],
    *,
    head: str | None = None,
    build: str | None = None,
) -> None:
    """Stage source-only task data separately from observed qualification."""
    if lane not in {"dev", "candidate"}:
        raise ValueError(f"Unknown developer lane: {lane}")
    path = root / "forge" / "developer" / f"{lane}.json"
    if not data:
        path.unlink(missing_ok=True)
        return
    if (
        data.get("schema") != 1
        or data.get("kind") != "source-only"
        or not re.fullmatch(r"[a-f0-9]{40}", data.get("source_sha", ""))
        or not isinstance(data.get("topics"), dict)
        or not isinstance(data.get("tests"), dict)
    ):
        raise ValueError("Invalid source-only developer data")
    staged = {
        **data,
        "source_head": head,
        "stale": data["source_sha"] != head,
        "candidate": lane == "candidate",
    }
    if build:
        staged["bundle_link"] = f"{data['repository_url']}/blob/{build}/agent/index.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(staged, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
