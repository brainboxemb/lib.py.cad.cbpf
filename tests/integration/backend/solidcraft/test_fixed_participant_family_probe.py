"""Measure fixed participation across distinct stable primitive families."""

import math

import pytest

from cbpf.ir import BoxIR, CylinderIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


def test_fixed_participants_mixed_primitives_and_circular_profiles(
    native_case, native_session, native_query
):
    """Given: A Box, Cylinder and unrelated intersecting Cylinder.
    When: Apply one explicit two-participant cut using separate circular profiles.
    Then: Preserve the selection and exact volumes through saved dimension edits.
    """
    output, command = native_case("fixed_participants_mixed_primitives")
    design = output / "model.sc"
    side = ParameterIR("box_side_mm", LiteralIR(10), "mm")
    diameter = ParameterIR("cylinder_diameter_mm", LiteralIR(10), "mm")
    model = ModelIR(
        (
            ShapeIR(BoxIR(side, side, 10), position=(0, 0, 5), name="A"),
            ShapeIR(CylinderIR(diameter, 10), position=(20, 0, 5), name="B"),
            ShapeIR(CylinderIR(10, 10), position=(40, 0, 5), name="Sentinel"),
        )
    )
    values = {"box_side_mm": 10, "cylinder_diameter_mm": 10, "depth_mm": 3}
    feature = None
    feature_name = None

    def verify(backend):
        side_mm = values["box_side_mm"]
        radius = values["cylinder_diameter_mm"] / 2
        depth = values["depth_mm"]
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured) == 3
        assert bodies.keys() == {"A", "B", "Sentinel"}
        a, b, fixed = (bodies[name] for name in ("A", "B", "Sentinel"))
        assert a.closed and b.closed and fixed.closed
        assert a.volume_mm3 == pytest.approx(10 * side_mm**2 - math.pi * 4 * depth)
        assert b.volume_mm3 == pytest.approx(math.pi * (10 * radius**2 - 4 * depth))
        assert fixed.volume_mm3 == pytest.approx(250 * math.pi)
        half = side_mm / 2
        assert a.minimum == pytest.approx((-half, -half, 0), abs=1e-5)
        assert a.maximum == pytest.approx((half, half, 10), abs=1e-5)
        assert b.minimum == pytest.approx((20 - radius, -radius, 0), abs=1e-5)
        assert b.maximum == pytest.approx((20 + radius, radius, 10), abs=1e-5)
        assert fixed.minimum == pytest.approx((35, -5, 0), abs=1e-5)
        assert fixed.maximum == pytest.approx((45, 5, 10), abs=1e-5)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "depth_mm", "expression": 3, "unit": "mm"},
        )
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Cutters"})
        for x in (0, 20, 40):
            native_query(
                backend,
                "sketch.circle.center",
                {"center": [x, 0], "diameter": 4},
            )
        native_query(backend, "sketch.finish", {})
        result = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "Cutters",
                "profiles": "all",
                "distance": "depth_mm",
                "operation": "cut",
                "targets": ["B", "A"],
            },
        )
        assert set(result["bodies"]) == {"A", "B", "Sentinel"}
        assert set(result["changed_bodies"]) == {"A", "B"}
        assert result["removed_bodies"] == result["created_bodies"] == []
        feature = result["feature"]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("depth_mm", 10),
            ("box_side_mm", 8),
            ("cylinder_diameter_mm", 12),
            ("depth_mm", 1),
            ("cylinder_diameter_mm", 6),
            ("box_side_mm", 12),
            ("depth_mm", 10),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
