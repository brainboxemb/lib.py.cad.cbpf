"""Compare overlapping ordinary tool geometry with the applied repeat route."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR
from cbpf.shared.geometry import Anchor


@pytest.mark.parametrize("cut", [False, True])
@pytest.mark.parametrize("applied", [False, True])
def test_overlapping_pattern_members(
    cut, applied, native_case, native_session, native_query
):
    """Given: Cylindrical pattern stations whose volumes may overlap.
    When: Combine the initial tool set or repeat an applied material operation.
    Then: The receiver matches the independent union-area oracle; the
          associative route also preserves geometry through count/pitch edits.
    """
    operation = "cut" if cut else "join"
    output, command = native_case(f"overlap_{operation}_{applied}")
    design = output / "model.sc"
    height = 5 if cut else 8
    seed_z = 3 if cut else 4
    count = ParameterIR("tool_count", LiteralIR(3), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(3), "mm")
    plate = ShapeIR(
        BoxIR(60, 40, 5), position=(30, 20, 0), anchor=Anchor.BOTTOM,
        name="Plate",
    )
    seed = ShapeIR(
        CylinderIR(4, height), position=(10, 15, seed_z),
        anchor=Anchor.BOTTOM, name=None if applied else "Tool",
    )
    source = ShapeIR(BooleanIR(plate, seed, operation)) if applied else seed
    selector = (
        {"source_step": 0} if cut else {"operation_ref": 0}
    ) if applied else {}
    row = ShapeIR(
        BodyPatternIR(
            source, "rectangular", (count, 1), (pitch, 20),
            (1, 0, 0), direction2=(0, 1, 0),
            alignment=("start", "start"), reversed=(False, False),
            **selector,
        )
    )

    def verify(backend, n, spacing):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        # The equal disks partition at perpendicular midplanes. For a
        # collinear sequence, each added disk contributes its area minus
        # the overlap with its nearest predecessor, including triple overlap.
        overlap = (
            8 * math.acos(spacing / 4)
            - spacing / 2 * math.sqrt(16 - spacing**2)
            if spacing < 4 else 0
        )
        area = n * 4 * math.pi - (n - 1) * overlap
        expected = 12000 + area * (-2 if cut else height - 1)
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((0, 0, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (60, 40, 5 if cut else seed_z + height), abs=1e-5
        )
        centers = [10 + i * spacing for i in range(n)]
        xs = sorted(
            centers + [(a + b) / 2 for a, b in zip(centers, centers[1:])]
        )
        points = [(x, y) for x in xs for y in (15, 17.2)]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"], "clouds": False,
                "rays": [
                    {"origin": [x, y, 30], "dir": [0, 0, -1]}
                    for x, y in points
                ],
            },
        )["hits"]
        assert len(hits) == len(points)
        for hit, (x, y) in zip(hits, points, strict=True):
            covered = min((x - c)**2 + (y - 15)**2 for c in centers) < 4
            z = (3 if cut else seed_z + height) if covered else 5
            assert hit["point"] == pytest.approx((x, y, z), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        if applied:
            result = backend.execute(ModelIR((row,)))
            assert result.created_bodies == ("Plate",)
            commands = [item.to_dict() for item in backend.last_commands]
            assert not any(c["command"] == "solid.combine" for c in commands)
            (repeat,) = [
                c for c in commands if c["command"] == "solid.pattern.rectangular"
            ]
            assert len(repeat["params"]["features"]) == 1
        else:
            backend.execute(ModelIR((plate, row)))
            measured = backend.measure()
            tools = [body.name for body in measured if body.name != "Plate"]
            assert len(tools) == 3
            reply = native_query(
                backend,
                "solid.combine",
                {"operation": operation, "target": "Plate",
                 "tools": tools, "keep_tools": False},
            )
            assert reply["bodies"] == ["Plate"]
            assert set(reply["removed_bodies"]) == set(tools)
        verify(backend, 3, 3)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 3, 3)
        if applied:
            for name, value, n, spacing in (
                ("pitch_mm", 1.5, 3, 1.5),
                ("tool_count", 4, 4, 1.5),
                ("pitch_mm", 6, 4, 6),
                ("tool_count", 1, 1, 6),
                ("pitch_mm", 10, 1, 10),
                ("tool_count", 3, 3, 10),
                ("pitch_mm", 3, 3, 3),
            ):
                change = native_query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == [], (name, change)
                verify(backend, n, spacing)
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend, n, spacing)
