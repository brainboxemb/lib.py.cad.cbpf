"""Resolve semantic edge selections against observed native topology."""

import math
from collections.abc import Iterator
from typing import Any

from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Faces

_TOL = 1e-7
_NORMALS = {
    Faces.TOP: (0, 0, 1),
    Faces.BOTTOM: (0, 0, -1),
    Faces.LEFT: (-1, 0, 0),
    Faces.RIGHT: (1, 0, 0),
    Faces.FRONT: (0, -1, 0),
    Faces.BACK: (0, 1, 0),
}


def select_edges(
    selection: Edges, edges: list[dict[str, Any]], faces: list[dict[str, Any]]
) -> tuple[int, ...]:
    """Bind the owner-local selector to actual native edge indices."""
    if selection.kind == "union":
        return tuple(
            dict.fromkeys(
                index
                for member in selection.members
                for index in select_edges(member, edges, faces)
            )
        )
    by_name: dict[str, dict[str, Any]] = {}
    for face in faces:
        name = face.get("name")
        if not isinstance(name, str) or name in by_name:
            raise _invalid("Missing or repeated native face names.")
        by_name[name] = face
    if not by_name:
        raise _invalid("Missing or repeated native face names.")
    chosen: set[str] = set()
    if selection.kind in ("faces", "pair"):
        for cardinal_face in selection.faces:
            matches = [
                record
                for record in faces
                if _matches_normal(record.get("plane_normal"), _NORMALS[cardinal_face])
            ]
            if len(matches) != 1 or matches[0].get("exact") is not True:
                raise _invalid(f"Expected one exact {cardinal_face.value} face.")
            chosen.add(matches[0]["name"])
    elif selection.kind not in ("vertical", "horizontal", "all", "parallel"):
        raise _invalid("Expected a semantic edge selector.")

    result: list[int] = []
    observed: set[int] = set()
    for edge in edges:
        index = edge.get("index")
        name = edge.get("name")
        if type(index) is not int or index < 0 or index in observed:
            raise _invalid("Invalid native edge index.")
        observed.add(index)
        if not isinstance(name, str):
            raise _invalid("Missing native edge adjacency.")
        adjacent = adjacent_faces(name, set(by_name))
        if adjacent is None:
            raise _invalid(
                f"Unresolved native edge adjacency: {name!r}; "
                f"observed faces: {sorted(by_name)!r}."
            )
        if len(adjacent) == 1:
            # SolidCraft seam representation, qualified on cylinders.
            continue
        if len(adjacent) != 2:
            raise _invalid("Unsupported native edge adjacency.")
        if selection.kind == "all":
            match = True
        elif selection.kind == "faces":
            match = bool(adjacent & chosen)
        elif selection.kind == "pair":
            match = adjacent == chosen
        elif selection.kind == "horizontal":
            match = _horizontal(edge, [by_name[n] for n in adjacent])
        else:
            direction = (
                (0.0, 0.0, 1.0) if selection.kind == "vertical" else selection.direction
            )
            assert direction is not None
            delta = _straight_direction(edge)
            match = delta is not None and math.isclose(
                abs(sum(a * b for a, b in zip(delta, direction))), 1.0, abs_tol=_TOL
            )
        if match:
            result.append(index)
    if not result:
        raise _invalid("No matching edges on the target body.")
    if selection.kind == "pair" and len(result) != 1:
        raise _invalid("Expected one shared edge of the two cardinal faces.")
    return tuple(result)


def select_sheet_edge_points(
    selection: Edges,
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
    named_groups: tuple[tuple[str, ...], ...] = (),
) -> tuple[tuple[float, float, float], ...]:
    """Bind exact cardinal skin/rim boundaries, not across-thickness edges."""
    if any(not isinstance(face, dict) for face in faces):
        raise _invalid("Invalid native sheet face record.")
    records = _face_records(faces)
    adjacent: list[tuple[dict[str, Any], frozenset[str]]] = []
    observed: set[int] = set()
    names: set[str] = set()
    for edge in edges:
        if not isinstance(edge, dict):
            raise _invalid("Invalid native sheet edge record.")
        index, name = edge.get("index"), edge.get("name")
        if type(index) is not int or index < 0 or index in observed:
            raise _invalid("Invalid native edge index.")
        observed.add(index)
        if not isinstance(name, str) or name in names:
            raise _invalid("Missing or repeated native sheet edge name.")
        names.add(name)
        pair = adjacent_faces(name, set(records))
        if pair is None:
            raise _invalid("Unresolved native sheet edge adjacency.")
        if len(pair) == 2:
            adjacent.append((edge, pair))

    selected: dict[int, tuple[float, float, float]] = {}
    rims: dict[str, int] = {}
    members = selection.constituents()
    groups = named_groups or ((),) * len(members)
    for member, group in zip(members, groups, strict=True):
        requests: list[tuple[str, tuple[Faces, ...]]]
        if member.kind == "profile" and group:
            requests = [(name, ()) for name in group]
        elif member.kind == "pair" and all(face in _NORMALS for face in member.faces):
            requests = [("", member.faces)]
        else:
            raise _invalid("Expected a cardinal pair or observed single-skin profile.")
        for name, cardinals in requests:
            candidates = []
            named_pair = adjacent_faces(name, set(records)) if name else None
            if name and (
                named_pair is None
                or sum(pair == named_pair for _, pair in adjacent) != 1
            ):
                raise _invalid("Missing or split named sheet edge lineage.")
            for edge, pair in adjacent:
                if name:
                    if edge["name"] != name:
                        continue
                elif not all(
                    any(
                        _matches_normal(
                            records[item].get("plane_normal"), _NORMALS[face]
                        )
                        for item in pair
                    )
                    for face in cardinals
                ):
                    continue
                if any(records[item].get("exact") is not True for item in pair):
                    raise _invalid("Expected exact adjacent sheet faces.")
                roles = {item: _sheet_face_role(item) for item in pair}
                if set(roles.values()) != {"skin", "rim"}:
                    continue
                if _straight_direction(edge) is None:
                    raise _invalid("Expected a straight sheet boundary.")
                rim = next(item for item, role in roles.items() if role == "rim")
                candidates.append((edge, rim))
            if len(candidates) != 1:
                raise _invalid("Expected one exact sheet boundary for each selection.")
            ((chosen, rim),) = candidates
            index = chosen["index"]
            if rim in rims and rims[rim] != index:
                raise _invalid("Cannot select both skins of one sheet rim.")
            rims[rim] = index
            mid = chosen.get("mid")
            if (
                not isinstance(mid, list)
                or len(mid) != 3
                or any(type(v) not in (int, float) or not math.isfinite(v) for v in mid)
            ):
                raise _invalid("Missing finite native sheet edge midpoint.")
            if not all(
                math.isclose(
                    math.dist(mid, chosen[key]),
                    chosen["length"] / 2,
                    rel_tol=_TOL,
                    abs_tol=_TOL,
                )
                for key in ("start", "end")
            ):
                raise _invalid("Native midpoint is not on the selected straight edge.")
            selected[index] = (float(mid[0]), float(mid[1]), float(mid[2]))
    if len(set(selected.values())) != len(selected):
        raise _invalid("Coincident native sheet edge picks.")
    return tuple(selected.values())


def generated_faces(
    before: list[dict[str, Any]], after: list[dict[str, Any]], feature: int
) -> frozenset[str]:
    """Capture exact new face identities attributed to the observed operation."""
    original = _face_records(before)
    current = _face_records(after)
    generated = frozenset(
        name
        for name, face in current.items()
        if name not in original
        and face.get("exact") is True
        and name.startswith(f"F{feature}:")
    )
    if not generated:
        raise _invalid("No exact generated faces for the named operation.")
    return generated


def mirrored_faces(
    before: list[dict[str, Any]],
    after: list[dict[str, Any]],
    feature: int,
    source: frozenset[str],
) -> frozenset[str]:
    """Observe one mirror of an exact applied source's surviving faces."""
    original = _face_records(before)
    current = _face_records(after)
    if not source or not source.issubset(original):
        raise _invalid("Missing exact source faces before mirror.")
    if any(original[name].get("exact") is not True for name in source):
        raise _invalid("Inexact source faces before mirror.")
    roots = {name.split("#", 1)[0] for name in source}
    generated: set[str] = set()
    counts: dict[str, int] = {}
    suffix = f"@F{feature}.1"
    for name, face in current.items():
        root = name.split("#", 1)[0]
        if name in original or not root.endswith(suffix):
            continue
        origin = root.removesuffix(suffix)
        if origin not in roots or face.get("exact") is not True:
            raise _invalid("Unexpected or inexact mirrored face.")
        generated.add(name)
        counts[origin] = counts.get(origin, 0) + 1
    expected = {
        root: sum(name.split("#", 1)[0] == root for name in source) for root in roots
    }
    if counts != expected:
        raise _invalid("Missing or changed mirrored face topology.")
    return frozenset(generated)


def select_operation_edges(
    selection: Edges,
    generated: frozenset[str],
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
    *,
    joined_extrusion: bool = False,
) -> tuple[int, ...]:
    """Resolve current edges of surviving generated faces, with optional caps."""
    if selection.kind != "operation":
        raise _invalid("Expected a named operation selector.")
    records = _face_records(faces)
    if not generated or not generated.issubset(records):
        raise _invalid("Generated operation topology is missing or changed.")
    if any(records[name].get("exact") is not True for name in generated):
        raise _invalid("Generated operation topology is not exact.")
    pairs = tuple(_provenance_pairs(edges, set(records)))
    if joined_extrusion:
        return _joined_extrusion_rims(selection, generated, pairs, records)
    adjacent = {
        name for _, pair in pairs if pair & generated for name in pair - generated
    }
    chosen: set[str] = set()
    for cardinal in selection.faces:
        matches = [
            name
            for name, face in records.items()
            if (not selection.include_repeated or name in adjacent)
            and _matches_normal(face.get("plane_normal"), _NORMALS[cardinal])
        ]
        if len(matches) != 1 or records[matches[0]].get("exact") is not True:
            raise _invalid(f"Expected one exact {cardinal.value} face.")
        chosen.add(matches[0])
    result: list[int] = []
    contributed: set[str] = set()
    for index, pair in pairs:
        if not (pair & generated):
            continue
        opposite = pair - generated
        if chosen and not (opposite & chosen):
            continue
        if any(records[item].get("exact") is not True for item in pair):
            raise _invalid("Expected exact adjacent operation faces.")
        contributed.update(opposite & chosen)
        result.append(index)
    if not result or contributed != chosen:
        raise _invalid("No matching edges for every requested operation boundary.")
    return tuple(result)


def select_provenance_edges(
    first: frozenset[str],
    second: frozenset[str],
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
) -> tuple[int, ...]:
    """Select exactly the current boundary between two disjoint face lineages."""
    records = _face_records(faces)
    if (
        not first
        or not second
        or first & second
        or not (first | second).issubset(records)
        or any(records[name].get("exact") is not True for name in first | second)
    ):
        raise _invalid("Missing, overlapping or stale exact face provenance.")
    result = [
        index
        for index, pair in _provenance_pairs(edges, set(records))
        if pair & first and pair & second
    ]
    if not result:
        raise _invalid("No shared edges between the requested face lineages.")
    return tuple(result)


def observe_profile_group(
    feature: int,
    curves: tuple[str, ...],
    faces: list[dict[str, Any]],
    direction: str,
) -> tuple[frozenset[str], frozenset[str], frozenset[str]]:
    """Observe the profile sides and upper/lower caps along the sketch normal."""
    records = _face_records(faces)
    sides = {f"F{feature}:side:{curve}" for curve in curves}
    upper = {f"F{feature}:top"}
    lower = {f"F{feature}:bottom"}
    # A one-sided extrusion calls its sketch-side cap "start".
    if direction == "positive":
        lower.add(f"F{feature}:start")
    elif direction == "negative":
        upper.add(f"F{feature}:start")
    elif direction != "symmetric":
        raise _invalid("Unsupported profile extrusion direction.")
    roots = {
        name.split("#", 1)[0]
        for name, face in records.items()
        if face.get("exact") is True
    }
    if not sides & roots:
        raise _invalid("No exact original profile surfaces.")
    return (
        frozenset(sides & roots),
        frozenset(upper & roots),
        frozenset(lower & roots),
    )


def select_profile_group_edges(
    first: frozenset[str],
    second: frozenset[str],
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
    *,
    tangent_chain: bool = False,
) -> tuple[tuple[int, ...], tuple[str, ...]]:
    """Bind surviving source surfaces, retaining any split-chain obligations."""
    records = _face_records(faces)
    if not first or not second or first & second:
        raise _invalid("Missing or overlapping original profile surfaces.")
    names = {edge["index"]: edge["name"] for edge in edges}
    selected = []
    coverage = []
    for index, pair in _provenance_pairs(edges, set(records)):
        roots = {name.split("#", 1)[0] for name in pair}
        if not (roots & first and roots & second):
            continue
        inexact = [name for name in pair if records[name].get("exact") is not True]
        if inexact:
            if not tangent_chain or any(
                "#" not in name or not name.rsplit("#", 1)[1].isdigit()
                for name in inexact
            ):
                raise _invalid("Inexact profile boundary.")
            coverage.append(names[index])
        else:
            selected.append(index)
    if not selected:
        raise _invalid("No exact matching profile boundaries.")
    return tuple(selected), tuple(coverage)


def verify_profile_chain(
    feature: int, required: tuple[str, ...], faces: list[dict[str, Any]]
) -> None:
    """Reject an omitted split edge unless the resulting blend covers it."""
    names = _face_records(faces)
    for edge in required:
        prefix = f"F{feature}:blend({edge})"
        if not any(name == prefix or name.startswith(prefix + "#") for name in names):
            raise _invalid("Tangent chain did not cover the original profile edge.")


def observe_join_inputs(
    target_faces: list[dict[str, Any]],
    tool_faces: list[dict[str, Any]],
    first_selector: Faces,
    second_selector: Faces,
    previous: tuple[str, str | None] | None,
    *,
    select_tool: bool,
) -> tuple[str, str | None]:
    """Capture original operand faces before the join consumes the tool."""
    target = _face_records(target_faces)
    tool = _face_records(tool_faces)
    first, second = (
        (_exact_cardinal(target, first_selector), None)
        if previous is None
        else previous
    )
    for name in (first, second):
        if name is not None and (
            name not in target or target[name].get("exact") is not True or name in tool
        ):
            raise _invalid("Missing or overlapping receiver face lineage.")
    if select_tool:
        if second is not None:
            raise _invalid("Join tool lineage was already captured.")
        second = _exact_cardinal(tool, second_selector)
        if second in target:
            raise _invalid("Overlapping join operand face identities.")
    return first, second


def validate_join_result(
    pair: tuple[str, str | None],
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
) -> int | None:
    """Require surviving receiver lineage and exactly one established join edge."""
    first, second = pair
    if second is None:
        records = _face_records(faces)
        if first not in records or records[first].get("exact") is not True:
            raise _invalid("Missing exact original receiver face lineage.")
        return None
    indices = select_provenance_edges(
        frozenset((first,)), frozenset((second,)), edges, faces
    )
    if len(indices) != 1:
        raise _invalid("Expected one exact surviving join edge.")
    return indices[0]


def adjacent_faces(name: str, names: set[str]) -> frozenset[str] | None:
    """Resolve native adjacency against complete observed face names.

    History names can contain separators and numeric suffixes. A repeated
    edge may append ~N to its pair; consider both exact and numbered
    interpretations and accept only one distinct observed adjacency.
    """
    matches: set[frozenset[str]] = set()
    if name in names:
        matches.add(frozenset((name,)))
    candidates = [name]
    base, separator, number = name.rpartition("~")
    if (
        separator
        and number.isascii()
        and number.isdecimal()
        and not number.startswith("0")
    ):
        candidates.append(base)
    for candidate in candidates:
        for i, char in enumerate(candidate):
            if char == "|" and candidate[:i] in names and candidate[i + 1 :] in names:
                matches.add(frozenset((candidate[:i], candidate[i + 1 :])))
    if len(matches) != 1:
        return None
    return next(iter(matches))


def _joined_extrusion_rims(
    selection: Edges,
    generated: frozenset[str],
    pairs: tuple[tuple[int, frozenset[str]], ...],
    records: dict[str, dict[str, Any]],
) -> tuple[int, ...]:
    """Select exposed cap/side edges of an exact applied sketch join."""
    if not selection.faces or selection.include_repeated:
        raise _invalid("Joined extrusion rims require explicit cardinal cap faces.")

    def role(name: str) -> str:
        return name.split("#", 1)[0].split(":")[1]

    sides = {name for name in generated if role(name) == "side"}
    caps: set[str] = set()
    for cardinal in selection.faces:
        matches = {
            name
            for name in generated
            if role(name) in {"top", "bottom"}
            and _matches_normal(records[name].get("plane_normal"), _NORMALS[cardinal])
        }
        if not matches:
            raise _invalid(f"No generated extrusion {cardinal.value} cap.")
        caps.update(matches)
    selected: list[int] = []
    contributed: set[str] = set()
    for index, pair in pairs:
        if pair & caps and pair & sides:
            contributed.update(pair & caps)
            selected.append(index)
    if not selected or contributed != caps:
        raise _invalid("Missing exact joined extrusion cap boundary.")
    return tuple(selected)


def _provenance_pairs(
    edges: list[dict[str, Any]], names: set[str]
) -> Iterator[tuple[int, frozenset[str]]]:
    """Validate all observed edge indices and yield non-seam face pairs."""
    observed: set[int] = set()
    for edge in edges:
        index, name = edge.get("index"), edge.get("name")
        if type(index) is not int or index < 0 or index in observed:
            raise _invalid("Invalid native edge index.")
        observed.add(index)
        pair = adjacent_faces(name, names) if isinstance(name, str) else None
        if pair is None:
            raise _invalid("Unresolved native edge adjacency.")
        if len(pair) == 2:
            yield index, pair


def _face_records(faces: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    for face in faces:
        name = face.get("name")
        if not isinstance(name, str) or not name or name in records:
            raise _invalid("Missing or repeated native face names.")
        records[name] = face
    if not records:
        raise _invalid("Missing native faces.")
    return records


def _exact_cardinal(records: dict[str, dict[str, Any]], selector: Faces) -> str:
    matches = [
        name
        for name, face in records.items()
        if _matches_normal(face.get("plane_normal"), _NORMALS[selector])
    ]
    if len(matches) != 1 or records[matches[0]].get("exact") is not True:
        raise _invalid(f"Expected one exact {selector.value} operand face.")
    return matches[0]


def _matches_normal(normal: object, expected: tuple[int, int, int]) -> bool:
    return (
        isinstance(normal, list)
        and len(normal) == 3
        and all(isinstance(v, (int, float)) for v in normal)
        and math.dist(normal, expected) < _TOL
    )


def _straight_direction(edge: dict[str, Any]) -> tuple[float, float, float] | None:
    start, end = edge.get("start"), edge.get("end")
    if not all(
        isinstance(point, list)
        and len(point) == 3
        and all(type(v) in (int, float) and math.isfinite(v) for v in point)
        for point in (start, end)
    ):
        return None
    if start is None or end is None:
        return None
    x, y, z = (b - a for a, b in zip(start, end))
    chord = math.hypot(x, y, z)
    length = edge.get("length")
    if (
        chord <= _TOL
        or not isinstance(length, (int, float))
        or not math.isclose(length, chord, rel_tol=_TOL, abs_tol=_TOL)
    ):
        return None
    return (x / chord, y / chord, z / chord)


def _sheet_face_role(name: str) -> str:
    # SolidCraft sheet_role distinguishes cap, rim and bend provenance.
    # A rim/rim intersection is an edge across thickness, not a fold line.
    feature, separator, tail = name.partition(":")
    if not separator or not feature.startswith("F") or not feature[1:].isdigit():
        raise _invalid("Unknown native sheet face lineage.")
    role = tail.split(":", 1)[0]
    if role in ("top", "bottom"):
        return "skin"
    if role in ("side", "far", "end0", "end1", "past0", "past1"):
        return "rim"
    if role in ("bend.inner", "bend.outer", "bend.end0", "bend.end1"):
        return "bend"
    raise _invalid("Unknown native sheet face role.")


def _horizontal(edge: dict[str, Any], faces: list[dict[str, Any]]) -> bool:
    # A boundary of an exact horizontal plane lies in that plane, even
    # when it is an arc or circle and the reported length is approximate.
    if any(
        f.get("exact") is True
        and any(
            _matches_normal(f.get("plane_normal"), n) for n in ((0, 0, 1), (0, 0, -1))
        )
        for f in faces
    ):
        return True
    delta = _straight_direction(edge)
    if delta is not None:
        return abs(delta[2]) < _TOL
    start, end = edge.get("start"), edge.get("end")
    if (
        isinstance(start, list)
        and isinstance(end, list)
        and len(start) == len(end) == 3
    ):
        if abs(start[2] - end[2]) > _TOL:
            return False
    # Endpoints alone cannot establish planarity of an arbitrary curve.
    raise _invalid(
        "Cannot prove horizontal membership for an unclassified curved edge."
    )


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_EDGE_SELECTION", message, "backend_execution")
