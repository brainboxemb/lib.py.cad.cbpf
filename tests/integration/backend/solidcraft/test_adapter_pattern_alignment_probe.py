"""Research ordinary versus applied rectangular non-default alignment."""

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
@pytest.mark.parametrize("layout", ["center_end", "end_center"])
def test_nondefault_alignment_equivalence(
    cut, applied, layout, native_case, native_session, native_query
):
    """Given: Cylinders in a mixed aligned and reversed rectangular pattern.
    When: Combine the initial body set or repeat an applied material feature.
    Then: Measure exact physical stations, volume and saved edited geometry.
    """
    operation = "cut" if cut else "join"
    output, command = native_case(f"alignment_{layout}_{operation}_{applied}")
    design = output / "model.sc"
    height, z = (5, 3) if cut else (8, 4)
    alignment, reversed_axes = (
        (("center", "end"), (True, False))
        if layout == "center_end"
        else (("end", "center"), (True, False))
    )
    initial = {"nx": 4, "ny": 2, "dx": 8, "dy": 9}
    values = initial.copy()
    params = {
        name: ParameterIR(name, LiteralIR(value), "" if name[0] == "n" else "mm")
        for name, value in initial.items()
    }
    plate = ShapeIR(
        BoxIR(100, 100, 5),
        position=(50, 50, 0),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    seed = ShapeIR(
        CylinderIR(4, height),
        position=(50, 50, z),
        anchor=Anchor.BOTTOM,
        name=None if applied else "Tool",
    )
    source = ShapeIR(BooleanIR(plate, seed, operation)) if applied else seed
    selector = ({"source_step": 0} if cut else {"operation_ref": 0}) if applied else {}
    row = ShapeIR(
        BodyPatternIR(
            source,
            "rectangular",
            (params["nx"], params["ny"]),
            (params["dx"], params["dy"]),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=alignment,
            reversed=reversed_axes,
            **selector,
        )
    )

    def verify(backend):
        nx, ny, dx, dy = (values[key] for key in ("nx", "ny", "dx", "dy"))
        # Explicit expected coordinate sets for the measured count sequence,
        # independent of the adapter's alignment and slot mapping helpers.
        centered_reverse = {1: (0,), 3: (-1, 0, 1), 4: (-2, -1, 0, 1)}
        centered = {1: (0,), 2: (0, 1), 3: (-1, 0, 1)}
        if layout == "center_end":
            x_offsets = centered_reverse[nx]
            y_offsets = tuple(range(1 - ny, 1))
        else:
            x_offsets = tuple(range(nx))
            y_offsets = centered[ny]
        centers = {
            (50 + i * dx, 50 + j * dy) for i in x_offsets for j in y_offsets
        }
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        assert body.volume_mm3 == pytest.approx(
            50000 + nx * ny * 4 * math.pi * (-2 if cut else 7),
            abs=1e-4,
            rel=0,
        )
        assert body.minimum == pytest.approx((0, 0, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (100, 100, 5 if cut else 12), abs=1e-5
        )
        points = [
            (50 + i * dx, 50 + j * dy)
            for i in range(-3, 4)
            for j in range(-3, 4)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 30], "dir": [0, 0, -1]} for x, y in points
                ],
            },
        )["hits"]
        assert len(hits) == len(points)
        for hit, (x, y) in zip(hits, points, strict=True):
            expected_z = (3 if cut else 12) if (x, y) in centers else 5
            assert hit["point"] == pytest.approx((x, y, expected_z), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        if applied:
            result = backend.execute(ModelIR((row,)))
            assert result.created_bodies == ("Plate",)
        else:
            backend.execute(ModelIR((plate, row)))
            tools = [body.name for body in backend.measure() if body.name != "Plate"]
            assert len(tools) == 8
            result = native_query(
                backend,
                "solid.combine",
                {
                    "operation": operation,
                    "target": "Plate",
                    "tools": tools,
                    "keep_tools": False,
                },
            )
            assert result["bodies"] == ["Plate"]
            assert set(result["removed_bodies"]) == set(tools)
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        if applied:
            edits = [
                ("nx", 3), ("ny", 3), ("dx", 10), ("dy", 11),
                ("nx", 1), ("ny", 1), ("nx", 4), ("ny", 2),
                ("dx", 8), ("dy", 9),
            ]
            for name, value in edits:
                change = native_query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == [], (name, change)
                values[name] = value
                verify(backend)
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)
