"""Read-only native Boolean ancestry probe for #294; never merge this branch."""

import json
import math

import pytest

from forge.backend.solidcraft.edges import adjacent_faces
from forge.ir.extrude import ExtrudeIR
from forge.ir.model import ModelIR
from forge.ir.parameter import ParameterIR
from forge.ir.primitives2d.contour import (
    ArcThroughSegmentIR,
    ContourIR,
    ContourVertexIR,
    LineSegmentIR,
)
from forge.ir.scalar import LiteralIR, add_scalar, scale_scalar
from forge.ir.shape import BodyCopyIR, BodyMirrorIR, ShapeIR
from forge.ir.sketch import SketchIR
from forge.shared.geometry import Plane


def test_native_join_transition_ancestry(native_case, native_session, native_query):
    """Observe two join-generated root edges and the survival of one after a lug.

    Given: A base, overlapping retaining lip and a later overlapping lug.
    When: Join both tools, inspect actual native adjacency, then fillet the
      inner vertical root using its observed edge index and save/reopen.
    Then: The exact root remains present, the analytic volumes agree, and
      retained evidence identifies whether the original faces survive.
    """
    output, command = native_case("boolean_edge_lineage_probe")
    query = native_query
    report = {}
    with native_session(output, command) as backend:
        _box(backend, query, "Base", (10, 20, 20), (-10, -10, 0))
        _box(backend, query, "Lip", (6, 3, 16), (-1, -5, 2))
        report["base"] = _topology(backend, query, "Base")
        report["lip"] = _topology(backend, query, "Lip")
        report["join"] = _join(backend, query, "Lip")
        report["after_lip"] = _topology(backend, query, "Base")
        _verify_body(backend, 4240)
        first = _root(report["after_lip"], -2)
        other = _root(report["after_lip"], -5)
        assert first["index"] != other["index"]

        _box(backend, query, "Lug", (2, 2.5, 10), (2, -3.5, 5))
        report["lug"] = _topology(backend, query, "Lug")
        report["second_join"] = _join(backend, query, "Lug")
        report["after_lug"] = _topology(backend, query, "Base")
        _verify_body(backend, 4260)
        final = _root(report["after_lug"], -2)
        report["root_before_lug"] = first
        report["other_root"] = other
        report["root_after_lug"] = final
        report["root_adjacency_before"] = _pair(report["after_lip"], first)
        report["root_adjacency_after"] = _pair(report["after_lug"], final)
        (output / "topology.json").write_text(json.dumps(report, indent=2))
        query(
            backend,
            "solid.fillet",
            {
                "body": "Base",
                "edges": [{"body": "Base", "index": final["index"]}],
                "radius": 0.8,
                "fit": "exact",
                "tangent_chain": False,
            },
        )
        volume = 4260 + (1 - math.pi / 4) * 0.8**2 * 16
        _verify_body(backend, volume)
        backend.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_body(backend, volume)


def _box(backend, query, name, size, corner):
    query(
        backend,
        "solid.box",
        {
            "length": size[0],
            "width": size[1],
            "height": size[2],
            "corner": list(corner),
            "operation": "new",
            "body_name": name,
        },
    )


def _join(backend, query, tool):
    return query(
        backend,
        "solid.combine",
        {"target": "Base", "tools": [tool], "operation": "join", "keep_tools": False},
    )


def _topology(backend, query, name):
    return {
        "faces": query(backend, "model.faces", {"body": name})["faces"],
        "edges": query(backend, "model.edges", {"body": name})["edges"],
    }


def _root(topology, y):
    # Coordinate checks are the independent diagnostic oracle, not a proposed
    # public selector or an implementation of persistent lineage.
    start, end = (0, y, 2), (0, y, 18)
    (edge,) = [
        item
        for item in topology["edges"]
        if item["start"] is not None
        and item["end"] is not None
        and (
            (
                math.dist(item["start"], start) < 1e-6
                and math.dist(item["end"], end) < 1e-6
            )
            or (
                math.dist(item["start"], end) < 1e-6
                and math.dist(item["end"], start) < 1e-6
            )
        )
    ]
    assert edge["length"] == pytest.approx(16)
    return edge


def _pair(topology, edge):
    exact = {face["name"] for face in topology["faces"] if face["exact"]}
    pair = adjacent_faces(edge["name"], exact)
    assert pair is not None and len(pair) == 2
    return sorted(pair)


def _verify_body(backend, volume):
    (body,) = backend.measure()
    assert body.closed and body.name == "Base"
    assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)
    assert body.minimum == pytest.approx((-10, -10, 0))
    assert body.maximum == pytest.approx((5, 10, 20))


def test_mft_mirrored_join_roots(native_case, native_session, native_query):
    """Observe the real MFT contour and mirrored lip roots across four joins.

    Given: Nominal contours from the pinned catalog insert, with an editable
      body height, S92 positioned sketch planes and the existing copy/rotate/
      mirror chain. No consumer frontend or new selector is used.
    When: Join both retaining lips and both click lugs, inspect actual native
      adjacency, fillet the two observed roots, then reopen and edit height.
    Then: The complete insert follows the catalog's independent volume and
      bounds; evidence records the two native pairs and any changed ancestry.
    """
    output, command = native_case("mft_mirrored_join_roots")
    query = native_query
    report = {}
    height = ParameterIR("body_height_mm", LiteralIR(26.6), "mm")
    d = math.sqrt(0.5)
    e, n, r = 3.2 * d, 13.2 * d, 1.2 * d
    base = _profile_body(
        "CornerInsert",
        (
            (-18, 0),
            (-2 * e, 0),
            (-e - r, -e + r),
            (-n - r, -n + r),
            (-n + r, -n - r),
            (-e + r, -e - r),
            (0, -2 * e),
            (0, -18),
        ),
        height,
        arcs={3: (-n - r, -n - r), 7: (-18 * d, -18 * d)},
    )
    lip = _profile_body(
        "LipY",
        ((-1, -16.5), (4.5, -16.5), (5.5, -15.5), (5.5, -13.3), (-1, -13.3)),
        17.5,
        offset=scale_scalar(add_scalar(height, -17.5), 0.5),
    )
    lug = _profile_body(
        "LugY",
        ((0.5, -16), (0.5, -18.25), (3.3, -18.25), (4.5, -16.5), (4.5, -16)),
        12,
        offset=scale_scalar(add_scalar(height, -12), 0.5),
    )
    lip_x, lug_x = _perpendicular(lip, "LipX"), _perpendicular(lug, "LugX")
    model = ModelIR((base, lip, lip_x, lug, lug_x))
    with native_session(output, command) as backend:
        backend.execute(model)
        assert {body.name for body in backend.measure()} == {
            "CornerInsert",
            "LipY",
            "LipX",
            "LugY",
            "LugX",
        }
        report["operands"] = {
            name: _topology(backend, query, name)
            for name in ("CornerInsert", "LipY", "LipX", "LugY", "LugX")
        }
        for tool in ("LipY", "LipX", "LugY", "LugX"):
            transition = query(
                backend,
                "solid.combine",
                {
                    "target": "CornerInsert",
                    "tools": [tool],
                    "operation": "join",
                    "keep_tools": False,
                },
            )
            report[tool] = {
                "join": transition,
                "topology": _topology(backend, query, "CornerInsert"),
            }
        _verify_insert(backend, 26.6, filleted=False)
        final = report["LugX"]["topology"]
        first = _insert_root(report["LipY"]["topology"], (0, -13.3))
        second = _insert_root(report["LipX"]["topology"], (-13.3, 0))
        roots = [_insert_root(final, xy) for xy in ((0, -13.3), (-13.3, 0))]
        assert roots[0]["index"] != roots[1]["index"]
        report["root_pairs_before"] = [
            _observed_pair(report["LipY"]["topology"], first),
            _observed_pair(report["LipX"]["topology"], second),
        ]
        report["root_pairs_after"] = [_observed_pair(final, edge) for edge in roots]
        report["roots_after"] = roots
        (output / "topology.json").write_text(json.dumps(report, indent=2))
        query(
            backend,
            "solid.fillet",
            {
                "body": "CornerInsert",
                "edges": [
                    {"body": "CornerInsert", "index": edge["index"]} for edge in roots
                ],
                "radius": 0.8,
                "fit": "exact",
                "tangent_chain": False,
            },
        )
        _verify_insert(backend, 26.6, filleted=True)
        backend.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_insert(backend, 26.6, filleted=True)
        changed = query(
            backend, "parameters.change", {"name": "body_height_mm", "expression": 27.6}
        )
        assert changed["errors"] == []
        _verify_insert(backend, 27.6, filleted=True)
        backend.save(output / "edited.sc")


def _profile_body(name, points, height, *, offset=0, arcs=None):
    """Translate the catalog's literal nominal contour into neutral IR."""
    arcs = arcs or {}
    vertices = tuple(ContourVertexIR(point, f"v{i}") for i, point in enumerate(points))
    segments = tuple(
        ArcThroughSegmentIR(f"s{i}", arcs[i]) if i in arcs else LineSegmentIR(f"s{i}")
        for i in range(len(points))
    )
    sketch = SketchIR(name, Plane.XY, (ContourIR(vertices, segments),), offset=offset)
    return ShapeIR(ExtrudeIR(sketch, height), name=name)


def _perpendicular(seed, name):
    """Retain the existing catalog copy/rotate/mirror history."""
    rotated = ShapeIR(BodyCopyIR(seed), name=name).rotated(0, 0, 90)
    return ShapeIR(BodyMirrorIR(rotated, Plane.YZ), name=name)


def _insert_root(topology, xy):
    """Match the independent catalog endpoint oracle, not proposed selector."""
    start, end = (*xy, 4.55), (*xy, 22.05)
    (edge,) = [
        item
        for item in topology["edges"]
        if item["start"] is not None
        and item["end"] is not None
        and (
            (
                math.dist(item["start"], start) < 1e-6
                and math.dist(item["end"], end) < 1e-6
            )
            or (
                math.dist(item["start"], end) < 1e-6
                and math.dist(item["end"], start) < 1e-6
            )
        )
    ]
    assert edge["length"] == pytest.approx(17.5)
    return edge


def _observed_pair(topology, edge):
    """Return exact name decomposition if the native history exposes one."""
    exact = {face["name"] for face in topology["faces"] if face["exact"]}
    pair = adjacent_faces(edge["name"], exact)
    return None if pair is None else sorted(pair)


def _verify_insert(backend, height, *, filleted):
    """Use the catalog's independent geometric equation, not measured values."""
    area = math.pi * 18**2 / 4 - 3.2**2 - 2 * 1.2 * 10 - math.pi * 1.2**2 / 2
    volume = area * height + 2 * 17.1 * 17.5 + 2 * 5.95 * 12
    if filleted:
        volume += 2 * (1 - math.pi / 4) * 0.8**2 * 17.5
    (body,) = backend.measure()
    assert body.closed and body.name == "CornerInsert"
    assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)
    assert body.minimum == pytest.approx((-18.25, -18.25, 0))
    assert body.maximum == pytest.approx((5.5, 5.5, height))
