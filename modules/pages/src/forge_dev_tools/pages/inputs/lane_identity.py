"""Shared lane names and pure publication input identity rules."""

import re

PERMANENT_LANES = ("main", "dev")
LANES = (*PERMANENT_LANES, "test")
SOURCE_REFS = ("main", "dev", "build/main", "build/dev", "build/test")
DOCUMENT_REFS = (*SOURCE_REFS, "doc/main", "doc/dev", "doc/test")


def validate_lane_refs(lane: str, expected: dict[str, str]) -> None:
    """Require the complete input identity set for one publication lane."""
    if lane not in LANES:
        raise ValueError("Unknown publication lane")
    required = {f"build/{lane}", f"doc/{lane}"}
    if lane != "test":
        required.add(lane)
    allowed = [required]
    if lane == "test":
        allowed.extend(required | {base} for base in ("main", "dev"))
    if set(expected) not in allowed:
        raise ValueError("Invalid lane input refs")
    for name, sha in expected.items():
        if not isinstance(sha, str) or (
            not re.fullmatch(r"[a-f0-9]{40}", sha)
            and not (sha == "" and name == f"build/{lane}" and lane != "test")
        ):
            raise ValueError(f"Invalid lane input identity: {name}")


def validate_publication_refs(expected: dict[str, str]) -> None:
    """Validate the existing combined renderer's complete input inventory."""
    if not isinstance(expected, dict) or set(expected) not in (
        set(SOURCE_REFS),
        set(DOCUMENT_REFS),
    ):
        raise ValueError("Invalid Pages input refs: expected a complete input set")
    required = {"main", "dev"}
    if set(expected) == set(DOCUMENT_REFS):
        required.update(("build/test", "doc/main", "doc/dev", "doc/test"))
    for ref, sha in expected.items():
        if not isinstance(sha, str) or (
            not re.fullmatch(r"[0-9a-f]{40}", sha)
            and not (sha == "" and ref not in required)
        ):
            raise ValueError(f"Invalid Pages input identity: {ref}")
