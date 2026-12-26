"""Measure regular polygon placement and size after saved-model edits."""

import math

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import RegularPolygon2DIR


@pytest.mark.verifies("VER-SC-POLYGON-CENTER-EDIT", id="TEST-SC-POLYGON-CENTER-EDIT")
@pytest.mark.parametrize(("sides", "center_mode"), [(6, "both"), (4, "x"), (8, "y")])
@pytest.mark.parametrize("convention", ["flats", "corners"])
@pytest.mark.parametrize("symbolic_size", [False, True])
def test_polygon_center_after_reopen(
    sides,
    center_mode,
    convention,
    symbolic_size,
    native_case,
    native_session,
    native_query,
):
    """Measure a polygon before and after independent position and size edits.

    Given: A polygon centered at (-8, 12) with size 13 mm and depth 5 mm.
    When: Reopen, edit one or both center coordinates and a named size to 16 mm.
    Then: The vertices, support circles, body volume and bounds agree with
          the authored dimensions, retaining curve and parameter identities.
    """
    output, command = native_case(
        f"polygon_center_{sides}_{center_mode}_{convention}_{symbolic_size}"
    )
    x = (
        ParameterIR("center_x_mm", LiteralIR(-8), "mm")
        if center_mode in ("both", "x")
        else -8
    )
    y = (
        ParameterIR("center_y_mm", LiteralIR(12), "mm")
        if center_mode in ("both", "y")
        else 12
    )
    size = ParameterIR("size_mm", LiteralIR(13), "mm") if symbolic_size else 13
    polygon = RegularPolygon2DIR(
        sides,
        size if convention == "flats" else None,
        size if convention == "corners" else None,
        (x, y),
    )
    model = ModelIR((Shape3DIR(ExtrudeIR(polygon, 5)),))
    path = output / "model.sc"
    with native_session(output, command) as backend:
        executed = backend.execute(model)
        (sketch,) = executed.created_sketches
        identities = _assert_polygon(
            backend, native_query, sketch, sides, convention, (-8, 12), 13
        )
        backend.save(path)
    edits = []
    center = (-8, 12)
    expected = set()
    if isinstance(x, ParameterIR):
        center = (5, center[1])
        edits.append((x.name, 5, center, 13))
        expected.add(x.name)
    if isinstance(y, ParameterIR):
        center = (center[0], -3)
        edits.append((y.name, -3, center, 13))
        expected.add(y.name)
    if symbolic_size:
        edits.append(("size_mm", 16, center, 16))
        expected.add("size_mm")
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert (
            _assert_polygon(
                backend, native_query, sketch, sides, convention, (-8, 12), 13
            )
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
                    backend, native_query, sketch, sides, convention, center, diameter
                )
                == identities
            )
        table = native_query(backend, "parameters.list", {"filter": "user"})
        assert table["cycles"] == []
        assert {row["name"] for row in table["parameters"]} == expected
        backend.save(output / "edited.sc")


def _assert_polygon(backend, query, sketch, sides, convention, center, size):
    half_angle = math.pi / sides
    radius = size / (2 * math.cos(half_angle)) if convention == "flats" else size / 2
    apothem = radius * math.cos(half_angle)
    observed = query(backend, "sketch.inspect", {"sketch": sketch})
    assert observed["failing"] == []
    assert observed["dof"] == 0
    boundary = [curve for curve in observed["curves"] if not curve["construction"]]
    circles = [curve for curve in observed["curves"] if curve["construction"]]
    assert len(boundary) == sides
    assert len(circles) == 2
    assert sorted(circle["radius"] for circle in circles) == pytest.approx(
        [apothem, radius]
    )
    for circle in circles:
        assert circle["center_at"] == pytest.approx(center, abs=1e-8)
    vertices = [curve["start_at"] for curve in boundary]
    expected_vertices = []
    for index in range(sides):
        angle = math.pi / 2 + half_angle + 2 * math.pi * index / sides
        point = (
            center[0] + radius * math.cos(angle),
            center[1] + radius * math.sin(angle),
        )
        expected_vertices.append(point)
        assert any(math.dist(vertex, point) < 1e-7 for vertex in vertices)
    assert all(
        math.dist(curve["start_at"], curve["end_at"])
        == pytest.approx(2 * radius * math.sin(half_angle))
        for curve in boundary
    )
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        5 * sides * apothem**2 * math.tan(half_angle)
    )
    xs, ys = zip(*expected_vertices, strict=True)
    assert body.minimum == pytest.approx((min(xs), min(ys), 0), abs=1e-7)
    assert body.maximum == pytest.approx((max(xs), max(ys), 5), abs=1e-7)
    return {curve["id"] for curve in observed["curves"]}
