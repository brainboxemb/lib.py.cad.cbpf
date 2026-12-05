"""Stage already validated modeling evidence as data, not page markup."""

import json
from pathlib import Path
from typing import Any


def write_modeling_data(root: Path, lane: str, data: dict[str, Any]) -> None:
    """Preserve the enriched evidence for the current Hugo content adapter."""
    if lane not in {"main", "dev", "candidate"}:
        raise ValueError(f"Unknown current modeling lane: {lane}")
    path = root / "forge" / "modeling" / f"{lane}.json"
    if not data.get("specifications"):
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
