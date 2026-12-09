"""Investigate exact outer-wall and slot-wall intersection edges."""

import json
import math
import time
from pathlib import Path

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces, select_provenance_edges
from cbpf.backend.solidcraft.faces import _same_lineage

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.mark.parametrize("method", ["sketch_mirror", "mirrored"])
def test_split_stem_mouth_fillet(method, native_case, forge_session, native_query):
    """Given: A mirrored rounded slot and a previously chamfered stem.
    When: Fillet the exact outer-wall/slot intersections and reopen the model.
    Then: The fourfold blend retains independent volume and chamfer geometry.
    """
    filename = f"split_stem_{method}.py.txt"
    source = (
        (FIXTURES / filename)
        .read_text()
        .replace("model = stem - slot", 'slot = slot.rename("Slot")')
    )
    output, command = native_case(f"split_stem_mouth_{method}")
    path = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename=filename.removesuffix(".txt")))
        before_stem = native_query(backend, "model.faces", {"body": "Stem"})["faces"]
        before_slot = native_query(backend, "model.faces", {"body": "Slot"})["faces"]
        assert {body.name for body in forge.measure()} == {"Stem", "Slot"}
        native_query(
            backend,
            "solid.combine",
            {
                "operation": "cut",
                "target": "Stem",
                "tools": ["Slot"],
                "keep_tools": False,
            },
        )
        stem_names = {face["name"] for face in before_stem}
        slot_names = {face["name"] for face in before_slot}
        assert not stem_names & slot_names
        assert all(face["exact"] for face in before_stem + before_slot)
        (bottom,) = [
            face["name"]
            for face in before_stem
            if face.get("plane_normal") == pytest.approx([0, 0, -1], abs=1e-9)
        ]
        included = stem_names - {bottom}
        faces = native_query(backend, "model.faces", {"body": "Stem"})["faces"]
        edges = native_query(backend, "model.edges", {"body": "Stem"})["edges"]
        outer = {face["name"] for face in faces if _outer_face(face)}
        report = {
            "stem_before": before_stem,
            "slot_before": before_slot,
            "faces_after": faces,
            "edges_after": edges,
            "outer_after": sorted(outer),
        }
        (output / "mouth-provenance.json").write_text(json.dumps(report, indent=2))
        forge.save(output / "before-mouth.sc")

        # Select by observed face adjacency; geometry is an independent
        # test oracle for the original stem faces, not a proposed API.
        assert all(
            sum(_same_lineage(face["name"], name) for name in stem_names | slot_names)
            == 1
            for face in faces
        )
        all_boundary = _lineage_edges(faces, edges, stem_names, slot_names)
        excluded = _lineage_edges(faces, edges, {bottom}, slot_names)
        assert len(all_boundary) == 41
        assert len(excluded) == 12
        groups = _mouth_groups(faces, edges, included, slot_names)
        assert sorted(map(len, groups)) == [7, 7, 7, 8]
        remaining = sorted(map(len, groups))
        timings = []
        for volume in (
            5332.884237725,
            5332.528955565,
            5332.173672981,
            5331.818391046,
        ):
            assert sorted(map(len, groups)) == remaining
            # Rebind each group to live indices. The names of later edges
            # can be renumbered when a seam fragment is consumed.
            group = min(groups, key=lambda group: (len(group), group[0]["name"]))
            references = [
                {"body": "Stem", "index": index}
                for index in sorted(edge["index"] for edge in group)
            ]
            start = time.monotonic()
            native_query(
                backend,
                "solid.fillet",
                {
                    "body": "Stem",
                    "edges": references,
                    "radius": 0.2,
                    "fit": "exact",
                    "tangent_chain": False,
                },
            )
            timings.append({"edges": len(group), "s": time.monotonic() - start})
            (output / "mouth-timings.json").write_text(json.dumps(timings, indent=2))
            (body,) = forge.measure()
            assert body.closed
            assert body.volume_mm3 == pytest.approx(volume, abs=0.001, rel=0)
            remaining.remove(len(group))
            faces = native_query(backend, "model.faces", {"body": "Stem"})["faces"]
            edges = native_query(backend, "model.edges", {"body": "Stem"})["edges"]
            groups = _mouth_groups(faces, edges, included, slot_names)
            forge.save(output / f"mouth-{len(timings)}.sc")
        assert not groups
        _verify_mouth(forge, backend, native_query, 5331.818391046, 18.371324294)
        forge.save(path)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(path)})
        _verify_mouth(forge, backend, native_query, 5331.818391046, 18.371324294)
        for name, value, volume, area in (
            ("slot_width_mm", 1.6, 5273.129518155, 18.226975714),
            ("base_diameter_mm", 20.2, 5329.721089324, 18.397848613),
            ("slot_width_mm", 1.5, 5388.795265720, 18.541758176),
            ("base_diameter_mm", 20, 5331.818391046, 18.371324294),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_mouth(forge, backend, native_query, volume, area)
        forge.save(output / "restored.sc")


def _mouth_groups(faces, edges, stem_names, slot_names):
    selected = _lineage_edges(faces, edges, stem_names, slot_names)
    # Independent case-specific oracle, not the selection algorithm.
    assert selected == _oracle_edges(faces, edges, slot_names)
    return _connected_groups([edge for edge in edges if edge["index"] in selected])


def _lineage_edges(faces, edges, stem_names, slot_names):
    first, second = set(), set()
    for face in faces:
        name = face["name"]
        receiver = [source for source in stem_names if _same_lineage(name, source)]
        tool = [source for source in slot_names if _same_lineage(name, source)]
        assert len(receiver) + len(tool) <= 1, (name, receiver, tool)
        if receiver:
            first.add(name)
        if tool:
            second.add(name)
    records = {face["name"]: face for face in faces}
    assert first and second
    assert all(records[name]["exact"] for name in first | second)
    # The existing helper deliberately rejects an empty selection. Detect
    # completion explicitly without weakening that public failure contract.
    pairs = [adjacent_faces(edge["name"], set(records)) for edge in edges]
    assert all(pair is not None for pair in pairs)
    if not any(pair & first and pair & second for pair in pairs):
        return set()
    return set(
        select_provenance_edges(frozenset(first), frozenset(second), edges, faces)
    )


def _oracle_edges(faces, edges, slot_names):
    records = {face["name"]: face for face in faces}
    assert len(records) == len(faces)
    outer = {face["name"] for face in faces if _outer_face(face)}
    selected = set()
    for edge in edges:
        pair = adjacent_faces(edge["name"], set(records))
        assert pair is not None, edge
        if len(pair) != 2 or len(pair & outer) != 1:
            continue
        (other,) = pair - outer
        if other not in slot_names:
            continue
        assert all(records[name].get("exact") is True for name in pair)
        selected.add(edge["index"])
    return selected


def _connected_groups(edges):
    """Partition only already-selected edges by observed endpoint adjacency."""
    remaining = sorted(edges, key=lambda edge: edge["name"])
    assert len({edge["index"] for edge in remaining}) == len(remaining)
    for edge in remaining:
        for point in (edge["start"], edge["end"]):
            assert len(point) == 3 and all(math.isfinite(v) for v in point)
    result = []
    while remaining:
        group = [remaining.pop(0)]
        for edge in group:
            touching = [
                candidate
                for candidate in remaining
                if any(
                    math.dist(edge[a], candidate[b]) <= 1e-7
                    for a in ("start", "end")
                    for b in ("start", "end")
                )
            ]
            group.extend(touching)
            remaining = [
                candidate for candidate in remaining if candidate not in touching
            ]
        result.append(group)
    return result


def _outer_face(face):
    cylinder, cone = face.get("cylinder"), face.get("cone")
    if cylinder:
        axis, point = cylinder["axis"], cylinder["origin"]
    elif cone:
        axis, point = cone["axis"], cone["apex"]
    else:
        return False
    return abs(axis[2]) > 1 - 1e-7 and math.hypot(*point[:2]) < 1e-6


def _verify_mouth(forge, backend, query, volume, chamfer_area):
    (body,) = forge.measure()
    assert body.closed and body.name == "Stem"
    assert body.volume_mm3 == pytest.approx(volume, abs=0.001, rel=0)
    assert body.minimum[2] == pytest.approx(-20, abs=1e-6)
    assert body.maximum[2] == pytest.approx(0, abs=1e-6)
    faces = query(backend, "model.faces", {"body": "Stem"})["faces"]
    chamfers = [
        face for face in faces if _outer_face(face) and face["centroid"][2] < -19
    ]
    assert len(chamfers) == 4
    for face in chamfers:
        assert face["area"] == pytest.approx(chamfer_area, abs=0.001, rel=0)
