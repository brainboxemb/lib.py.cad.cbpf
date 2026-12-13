"""Research an unchanged original cut followed by intersecting pattern copies."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR
from cbpf.shared.geometry import Anchor


@pytest.mark.parametrize("initial_count", [1, 3])
def test_pattern_original_cut_outside(
    initial_count, native_case, native_session, native_query
):
    """Given: A seed cut completely outside the material receiver.
    When: Apply and repeat it, then edit count and pitch in the saved model.
    Then: Every subsequent intersecting station removes material, with
          no surviving tool or missing feature even if the seed is unchanged.
    """
    output, command = native_case(f"outside_original_cut_{initial_count}")
    design = output / "model.sc"
    count = ParameterIR("tool_count", LiteralIR(initial_count), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(10), "mm")
    plate = ShapeIR(
        BoxIR(60, 40, 5), position=(30, 20, 0), anchor=Anchor.BOTTOM,
        name="Plate",
    )
    seed = ShapeIR(
        CylinderIR(4, 5), position=(-5, 15, 3), anchor=Anchor.BOTTOM,
    )
    applied = ShapeIR(BooleanIR(plate, seed, "cut"))
    row = ShapeIR(
        BodyPatternIR(
            applied, "rectangular", (count, 1), (pitch, 20),
            (1, 0, 0), direction2=(0, 1, 0),
            alignment=("start", "start"), reversed=(False, False),
            source_step=0,
        )
    )

    def verify(backend, n, spacing):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        assert body.volume_mm3 == pytest.approx(
            12000 - (n - 1) * 8 * math.pi, abs=1e-4, rel=0
        )
        assert body.minimum == pytest.approx((0, 0, 0), abs=1e-5)
        assert body.maximum == pytest.approx((60, 40, 5), abs=1e-5)
        points = [(2, 10)] + [
            (-5 + i * spacing, y) for i in range(1, n) for y in (15, 18)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"], "clouds": False,
                "rays": [
                    {"origin": [x, y, 20], "dir": [0, 0, -1]}
                    for x, y in points
                ],
            },
        )["hits"]
        assert len(hits) == len(points)
        for hit, (x, y) in zip(hits, points, strict=True):
            assert hit["point"] == pytest.approx(
                [x, y, 3 if y == 15 else 5], abs=1e-5
            )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(ModelIR((row,)))
        assert result.created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        (seed_command,) = [c for c in commands if c["command"] == "solid.cylinder"]
        assert seed_command["params"]["operation"] == "cut"
        (repeat,) = [
            c for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert len(repeat["params"]["features"]) == 1
        verify(backend, initial_count, 10)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_count, 10)
        for name, value, n, spacing in (
            ("tool_count", 4, 4, 10),
            ("pitch_mm", 8, 4, 8),
            ("tool_count", 1, 1, 8),
            ("tool_count", 3, 3, 8),
            ("pitch_mm", 10, 3, 10),
            ("tool_count", initial_count, initial_count, 10),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            verify(backend, n, spacing)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, n, spacing)
