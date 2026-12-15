"""Research independently editable finite and mixed extrusion sides."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("direction", ["positive", "negative"])
@pytest.mark.parametrize("initial_second", [4, 0])
def test_independent_finite_sides(
    direction, initial_second, native_case, native_session, native_query
):
    """Given: Two independent length parameters on opposite sketch sides.
    When: Save and edit each side separately without recreating the feature.
    Then: Exact bounds, volume, feature and unrelated body remain valid.
    """
    output, command = native_case(f"finite_sides_{direction}_{initial_second}")
    path = output / "model.sc"
    query = native_query
    first, second = 10, initial_second

    def verify(backend):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Witness", "Extrusion"}
        witness, result = bodies["Witness"], bodies["Extrusion"]
        assert witness.closed and result.closed
        assert witness.minimum == pytest.approx((99, -1, -1))
        assert witness.maximum == pytest.approx((101, 1, 1))
        assert witness.volume_mm3 == pytest.approx(8)
        lower, upper = (-second, first) if direction == "positive" else (-first, second)
        assert result.minimum == pytest.approx((-5, -5, lower))
        assert result.maximum == pytest.approx((5, 5, upper))
        assert result.volume_mm3 == pytest.approx(math.pi * 25 * (first + second))
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        witness = ShapeIR(BoxIR(2, 2, 2), position=(100, 0, 0), name="Witness")
        backend.execute(ModelIR((witness,)))
        sketch = _circle_sketch(backend, query, "Profile", 0)
        for key, value in (("first_mm", first), ("second_mm", second)):
            query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": "mm"},
            )
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "distance": "first_mm",
                "distance2": "second_mm",
                "direction": direction,
                "operation": "new",
                "body_name": "Extrusion",
            },
        )["feature"]
        name = query(backend, "timeline.inspect", {"feature": feature})["name"]
        verify(backend)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        verify(backend)
        for key, value in (
            ("first_mm", 17),
            ("second_mm", 7),
            ("first_mm", 10),
            ("second_mm", initial_second),
        ):
            edited = query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edited["errors"] == []
            if key == "first_mm":
                first = value
            else:
                second = value
            verify(backend)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            verify(backend)


@pytest.mark.parametrize("unbounded_side", ["positive", "negative"])
@pytest.mark.parametrize("initial_finite", [5, 0])
def test_mixed_cut_sides(
    unbounded_side, initial_finite, native_case, native_session, native_query
):
    """Given: A finite opposite side and a selected through-all target.
    When: Edit stock height and finite side independently, then reopen.
    Then: Only the selected body changes, even with other intersected bodies.
    """
    case = f"mixed_sides_{unbounded_side}"
    output, command = native_case(f"{case}_zero" if initial_finite == 0 else case)
    path = output / "model.sc"
    query = native_query
    height, finite = 40, initial_finite

    def verify(backend):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Stock", "Above", "Below"}
        stock = bodies["Stock"]
        assert stock.closed
        assert stock.minimum == pytest.approx((-20, -20, -height / 2))
        assert stock.maximum == pytest.approx((20, 20, height / 2))
        reach = height / 2 + (-10 if unbounded_side == "positive" else 10)
        assert stock.volume_mm3 == pytest.approx(
            1600 * height - math.pi * 25 * (reach + finite)
        )
        for name, z in (("Above", 100), ("Below", -100)):
            witness = bodies[name]
            assert witness.closed and witness.volume_mm3 == pytest.approx(800)
            assert witness.minimum == pytest.approx((-10, -10, z - 1))
            assert witness.maximum == pytest.approx((10, 10, z + 1))
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == feature_name

    with native_session(output, command, role="build") as backend:
        dimension = ParameterIR("stock_mm", LiteralIR(height), "mm")
        stock = ShapeIR(BoxIR(40, 40, dimension), name="Stock")
        above = ShapeIR(BoxIR(20, 20, 2), position=(0, 0, 100), name="Above")
        below = ShapeIR(BoxIR(20, 20, 2), position=(0, 0, -100), name="Below")
        backend.execute(ModelIR((stock, above, below)))
        sketch = _circle_sketch(backend, query, "Bore", 10)
        query(
            backend,
            "parameters.add",
            {"name": "finite_mm", "expression": finite, "unit": "mm"},
        )
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "through_all": True,
                "distance2": "finite_mm",
                "direction": unbounded_side,
                "operation": "cut",
                "targets": ["Stock"],
            },
        )["feature"]
        feature_name = query(backend, "timeline.inspect", {"feature": feature})["name"]
        verify(backend)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        verify(backend)
        for key, value in (
            ("stock_mm", 50),
            ("finite_mm", 8),
            ("stock_mm", 40),
            ("finite_mm", initial_finite),
        ):
            edited = query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edited["errors"] == []
            if key == "stock_mm":
                height = value
            else:
                finite = value
            verify(backend)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            verify(backend)


def _circle_sketch(backend, query, name, z):
    # Direct command probe: do not ask CBPF to admit a mixed planar root.
    sketch = query(
        backend,
        "sketch.create",
        {
            "name": name,
            "plane": {
                "origin": [0, 0, z],
                "x_dir": [1, 0, 0],
                "y_dir": [0, 1, 0],
            },
        },
    )["sketch"]
    query(backend, "sketch.circle.center", {"center": [0, 0], "radius": 5})
    query(backend, "sketch.finish", {})
    return sketch
