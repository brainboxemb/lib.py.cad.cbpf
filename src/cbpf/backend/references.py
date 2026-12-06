"""Compatibility exports for the original shared backend module path."""

from cbpf.backend.core.references import (
    FaceHandle,
    ObservedFace,
    local_owner_orientation,
    require_unique_entry,
    select_planar_face,
)

__all__ = [
    "FaceHandle",
    "ObservedFace",
    "local_owner_orientation",
    "require_unique_entry",
    "select_planar_face",
]
