"""Translate neutral pattern alignment to SolidCraft's native vocabulary."""


def native_alignment(alignment: str) -> str:
    """Map original placement without changing direction or spacing."""
    return {"start": "right", "center": "center", "end": "left"}[alignment]
