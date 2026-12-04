"""Validate native editable text identities and material regions."""

import math
from typing import Any

from forge.backend.solidcraft.commands.sketch import SketchTextCommand
from forge.shared.diagnostics import ForgeError


def observe_text(result: dict[str, Any]) -> tuple[str, set[str]]:
    """Read the actual native link and unique glyph curve identities."""
    link, ids = result.get("link"), result.get("curves")
    if not isinstance(link, str) or not link:
        raise _invalid("Missing editable text link.")
    curves = _ids(ids)
    created = result.get("created")
    if not isinstance(created, dict) or _ids(created.get("curves")) != curves:
        raise _invalid("Unexpected native text creation delta.")
    return link, curves


def text_regions(
    sketch: dict[str, Any], link: str, command: SketchTextCommand, curves: set[str]
) -> tuple[tuple[str, ...], ...]:
    """Select all outer material regions, preserving native inner counters."""
    links = sketch.get("links")
    if not isinstance(links, list):
        raise _invalid("Missing native text links.")
    matches = [
        item for item in links if isinstance(item, dict) and item.get("id") == link
    ]
    if len(matches) != 1 or matches[0].get("kind") != "text":
        raise _invalid("Missing exact native text identity.")
    source = matches[0].get("source")
    if (
        not isinstance(source, dict)
        or source.get("type") != "text"
        or source.get("text") != command.text
        or source.get("font") != command.font
    ):
        raise _invalid("Native text or font differs from authored intent.")
    profiles = sketch.get("profiles")
    if not isinstance(profiles, list) or not profiles:
        raise _invalid("Text has no observed material regions.")
    loops: dict[frozenset[str], tuple[str, ...]] = {}
    holes: set[frozenset[str]] = set()
    seen: set[str] = set()
    for profile in profiles:
        if not isinstance(profile, dict):
            raise _invalid("Invalid native text profile.")
        outer = _ids(profile.get("curves"))
        key = frozenset(outer)
        area = profile.get("area_mm2")
        if (
            key in loops
            or seen.intersection(outer)
            or not outer <= curves
            or isinstance(area, bool)
            or not isinstance(area, (int, float))
            or not math.isfinite(area)
            or area <= 0
            or not isinstance(profile.get("holes"), list)
        ):
            raise _invalid("Invalid or overlapping native text region.")
        loops[key] = tuple(profile["curves"])
        seen.update(outer)
        for hole in profile["holes"]:
            child = frozenset(_ids(hole))
            if child == key or child in holes:
                raise _invalid("Ambiguous native text counter.")
            holes.add(child)
    if seen != curves or not holes <= loops.keys():
        raise _invalid("Text regions do not account for every observed curve.")
    selected = tuple(loop for key, loop in loops.items() if key not in holes)
    if not selected:
        raise _invalid("No outer material regions in text.")
    return selected


def _ids(value: object) -> set[str]:
    if (
        not isinstance(value, list)
        or not value
        or not all(isinstance(item, str) and item for item in value)
        or len(set(value)) != len(value)
    ):
        raise _invalid("Invalid native text curve identities.")
    return set(value)


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
