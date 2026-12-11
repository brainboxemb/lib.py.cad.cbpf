"""Measure regular polygon placement and size after saved-document edits."""

import math

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import RegularPolygon2DIR


@pytest.mark.verifies("VER-SC-POLYGON-CENTER-EDIT", id="TEST-SC-POLYGON-CENTER-EDIT")
@pytest.mark.parametrize("convention", ["flats", "corners"])
@pytest.mark.parametrize("symbolic_size", [False, True])
def test_polygon_center_after_reopen(
    convention, symbolic_size, native_case, native_session, native_query
):
    """Measure a hexagon before and after independent position and size edits.

    Given: A hexagon centered at (-8, 12) with size 13 mm and depth 5 mm.
    When: Reopen, move its center to (5, -3), and edit a named size to 16 mm.
    Then: The vertices, support circles, body volume and bounds agree with
          the authored dimensions, retaining curve and parameter identities.
    """
    output, command = native_case(f"polygon_center_{convention}_{symbolic_size}")
    x = ParameterIR("center_x_mm", LiteralIR(-8), "mm")
    y = ParameterIR("center_y_mm", LiteralIR(12), "mm")
    size = ParameterIR("size_mm", LiteralIR(13), "mm") if symbolic_size else 13
    polygon = RegularPolygon2DIR(
        6,
        size if convention == "flats" else None,
        size if convention == "corners" else None,
        (x, y),
    )
    model = ModelIR((ShapeIR(ExtrudeIR(polygon, 5)),))
    path = output / "model.sc"
    with native_session(output, command) as backend:
        executed = backend.execute(model)
        (sketch,) = executed.created_sketches
        identities = _assert_polygon(
            backend, native_query, sketch, convention, (-8, 12), 13
        )
        backend.save(path)
    edits = [
        ("center_x_mm", 5, (5, 12), 13),
        ("center_y_mm", -3, (5, -3), 13),
    ]
    if symbolic_size:
        edits.append(("size_mm", 16, (5, -3), 16))
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert (
            _assert_polygon(backend, native_query, sketch, convention, (-8, 12), 13)
            == identities
        )
        for name, value, center, diameter in edits:
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
            assert (
                _assert_polygon(
                    backend, native_query, sketch, convention, center, diameter
                )
                == identities
            )
        table = native_query(backend, "parameters.list", {"filter": "user"})
        assert table["cycles"] == []
        expected = {"center_x_mm", "center_y_mm"}
        if symbolic_size:
            expected.add("size_mm")
        assert {row["name"] for row in table["parameters"]} == expected
        backend.save(output / "edited.sc")


def _assert_polygon(backend, query, sketch, convention, center, size):
    radius = size / (2 * math.cos(math.pi / 6)) if convention == "flats" else size / 2
    apothem = radius * math.cos(math.pi / 6)
    observed = query(backend, "sketch.inspect", {"sketch": sketch})
    assert observed["failing"] == []
    assert observed["dof"] == 0
    boundary = [curve for curve in observed["curves"] if not curve["construction"]]
    circles = [curve for curve in observed["curves"] if curve["construction"]]
    assert len(boundary) == 6
    assert len(circles) == 2
    assert sorted(circle["radius"] for circle in circles) == pytest.approx(
        [apothem, radius]
    )
    for circle in circles:
        assert circle["center_at"] == pytest.approx(center, abs=1e-8)
    vertices = [curve["start_at"] for curve in boundary]
    for index in range(6):
        angle = index * math.pi / 3
        point = (
            center[0] + radius * math.cos(angle),
            center[1] + radius * math.sin(angle),
        )
        assert any(math.dist(vertex, point) < 1e-7 for vertex in vertices)
    assert all(
        math.dist(curve["start_at"], curve["end_at"]) == pytest.approx(radius)
        for curve in boundary
    )
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(15 * math.sqrt(3) * radius**2 / 2)
    assert body.minimum == pytest.approx(
        (center[0] - radius, center[1] - apothem, 0), abs=1e-7
    )
    assert body.maximum == pytest.approx(
        (center[0] + radius, center[1] + apothem, 5), abs=1e-7
    )
    return {curve["id"] for curve in observed["curves"]}
