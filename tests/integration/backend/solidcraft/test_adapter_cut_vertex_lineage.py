"""Observe exact tool-edge lineage across a SolidCraft Boolean cut."""

import math

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces
from cbpf.ir import ModelIR, ShapeIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.primitives2d.contour import ContourIR, ContourVertexIR, LineSegmentIR
from cbpf.ir.primitives3d import ConeIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.geometry import Anchor, Plane


@pytest.mark.parametrize(
    ("base_diameter", "expected_volume"),
    [(20.0, 5360.086068084302), (20.2, 5417.361984059993)],
    ids=["installed", "free"],
)
def test_cut_preserves_tool_corner_edge_identity(
    base_diameter, expected_volume, native_backend, native_query
):
    """Given: A frustum or cylinder and a separate cross-shaped cutter.
    When: SolidCraft consumes the cutter in a Boolean cut.
    Then: The four exact tool corner edges survive on the receiver.
    """
    receiver = ShapeIR(
        ConeIR(base_diameter, 20, 20),
        position=(0, 0, -20),
        anchor=Anchor.BOTTOM,
        name="Receiver",
    )
    a, b = 0.75, 11.1
    points = (
        (-b, -a),
        (-a, -a),
        (-a, -b),
        (a, -b),
        (a, -a),
        (b, -a),
        (b, a),
        (a, a),
        (a, b),
        (-a, b),
        (-a, a),
        (-b, a),
    )
    contour = ContourIR(
        tuple(ContourVertexIR(point, f"v{i}") for i, point in enumerate(points)),
        tuple(LineSegmentIR(f"s{i}") for i in range(len(points))),
    )
    sketch = SketchIR("Cross", Plane.XY, (contour,), offset=-20)
    cutter = ShapeIR(ExtrudeIR(sketch, 16), name="CrossTool")
    native_backend.execute(ModelIR((receiver, cutter)))
    assert {body.name for body in native_backend.measure()} == {"Receiver", "CrossTool"}
    before = _corner_edges(native_backend, native_query, "CrossTool")
    native_query(
        native_backend,
        "solid.combine",
        {
            "operation": "cut",
            "target": "Receiver",
            "tools": ["CrossTool"],
            "keep_tools": False,
        },
    )
    (body,) = native_backend.measure()
    assert body.name == "Receiver" and body.closed
    # Frustum volume minus the two circular strips, with overlap removed.
    # The independent integral and CadQuery reconstruction agree to 1.5e-8 mm³.
    assert body.volume_mm3 == pytest.approx(expected_volume, abs=0.001, rel=0)
    after = _corner_edges(native_backend, native_query, "Receiver")
    assert after == before, (before, after)


def _corner_edges(backend, query, body):
    """Identify the four intended line segments by independent endpoints."""
    faces = query(backend, "model.faces", {"body": body})["faces"]
    edges = query(backend, "model.edges", {"body": body})["edges"]
    exact = {face["name"] for face in faces if face.get("exact") is True}
    result = {}
    for x, y in ((-0.75, -0.75), (0.75, -0.75), (0.75, 0.75), (-0.75, 0.75)):
        start, end = (x, y, -20), (x, y, -4)
        matches = [
            edge
            for edge in edges
            if math.isclose(edge["length"], 16, abs_tol=1e-6)
            and edge.get("start") is not None
            and edge.get("end") is not None
            and (
                (
                    math.dist(edge["start"], start) < 1e-6
                    and math.dist(edge["end"], end) < 1e-6
                )
                or (
                    math.dist(edge["start"], end) < 1e-6
                    and math.dist(edge["end"], start) < 1e-6
                )
            )
        ]
        assert len(matches) == 1, (body, start, end, matches)
        edge = matches[0]
        pair = adjacent_faces(edge["name"], exact)
        assert pair is not None and len(pair) == 2, (body, edge, exact)
        result[(x, y)] = (edge["name"], tuple(sorted(pair)))
    assert len({name for name, _ in result.values()}) == 4
    return result
