"""Measure ordinary attached rectangular and annular tool grids."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, EdgeModifierIR, Face, ShellIR
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR
from cbpf.shared.geometry import Anchor, Edges, Faces


@pytest.mark.verifies(
    "VER-SHAPE-ATTACHED-PATTERN-GEOMETRY", id="TEST-SHAPE-ATTACHED-PATTERN-GEOMETRY"
)
@pytest.mark.parametrize("kind", ["rectangle", "annulus"])
@pytest.mark.parametrize("initial_count", [1, 2])
def test_adapter_attached_pattern_tool(
    kind, initial_count, native_case, native_session, native_query
):
    """Given: An ordinary attached rectangle or annulus grid.
    When: Join it, edit every parameter, and reopen selected grid states.
    Then: Only one receiver remains with the calculated geometry.
    """
    output, command = native_case(f"attached_tool_{kind}_{initial_count}")
    design = output / "model.sc"
    annulus = kind == "annulus"
    values = {
        "height_mm": 4,
        "nx": initial_count,
        "ny": initial_count,
        "pitch_x_mm": 58 if annulus else 15,
        "pitch_y_mm": 49 if annulus else 20,
    }
    if annulus:
        values["wall_mm"] = 2
    initial = values.copy()
    params = {
        name: ParameterIR(name, LiteralIR(value), "" if name in {"nx", "ny"} else "mm")
        for name, value in values.items()
    }
    plate = Shape3DIR(
        BoxIR(95, 66, 24) if annulus else BoxIR(60, 40, 5),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    if annulus:
        plate = Shape3DIR(EdgeModifierIR(plate, 5, Edges.VERTICAL), name="Plate")
        plate = Shape3DIR(ShellIR(plate, params["wall_mm"], (Faces.TOP,)), name="Plate")
    x0, y0 = (-39, -24.5) if annulus else (-20, -10)
    entities = (
        (Circle2DIR(6, (x0, y0)), Circle2DIR(2.5, (x0, y0)))
        if annulus
        else (Rectangle2DIR(4, 6, (x0, y0)),)
    )
    sketch = SketchIR(
        "Post", Face(plate, Faces.INNER_BOTTOM if annulus else Faces.TOP), entities
    )
    seed = Shape3DIR(ExtrudeIR(sketch, params["height_mm"]))
    tools = Shape3DIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (params["nx"], params["ny"]),
            (params["pitch_x_mm"], params["pitch_y_mm"]),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    root = Shape3DIR(BooleanIR(plate, tools, "join"))
    model = ModelIR((root,))
    before = model.to_dict()

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        h, nx, ny, px, py = (
            values[key] for key in ("height_mm", "nx", "ny", "pitch_x_mm", "pitch_y_mm")
        )
        floor = values["wall_mm"] if annulus else 5
        if annulus:
            outer = 95 * 66 - (4 - math.pi) * 25
            inner = (95 - 2 * floor) * (66 - 2 * floor) - (4 - math.pi) * (
                5 - floor
            ) ** 2
            volume = (
                24 * outer
                - (24 - floor) * inner
                + nx * ny * math.pi * (9 - 1.25**2) * h
            )
            bounds = ((-47.5, -33, 0), (47.5, 33, 24))
            offsets = (0, 2, 4)
            expected_z = [floor, floor + h, floor]
        else:
            volume = 12000 + nx * ny * 24 * h
            bounds = ((-30, -20, 0), (30, 20, 5 + h))
            offsets = (0, 4)
            expected_z = [floor + h, floor]
        assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx(bounds[0], abs=1e-5)
        assert body.maximum == pytest.approx(bounds[1], abs=1e-5)
        points = [
            (x0 + i * px + offset, y0 + j * py)
            for i in range(nx)
            for j in range(ny)
            for offset in offsets
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [{"origin": [x, y, 34], "dir": [0, 0, -1]} for x, y in points],
            },
        )["hits"]
        assert len(hits) == len(points)
        assert [hit["point"][2] for hit in hits] == pytest.approx(
            expected_z * (nx * ny), abs=1e-5
        )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert result.created_bodies == ("Plate",)
        assert model.to_dict() == before
        commands = [item.to_dict() for item in backend.last_commands]
        (seed_command,) = [row for row in commands if row["command"] == "solid.extrude"]
        assert seed_command["params"]["operation"] == "join"
        assert seed_command["params"]["targets"] == ["Plate"]
        (repeat,) = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        (request,) = [
            row["request"]
            for row in backend.trace
            if row.get("request", {})
            .get("params", {})
            .get("arguments", {})
            .get("command")
            == "solid.extrude"
        ]
        (response,) = [
            row["response"]
            for row in backend.trace
            if row.get("response", {}).get("id") == request["id"]
        ]
        identity = backend._payload(response["result"])["feature"]
        observed = native_query(backend, "timeline.inspect", {"feature": identity})
        assert repeat["params"]["features"] == [observed["name"]]
        assert "bodies" not in repeat["params"]
        assert not any(row["command"] == "solid.combine" for row in commands)
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [("pitch_x_mm", 29 if annulus else 12), ("nx", 3)]
        if initial_count == 1:
            edits.append(("ny", 2))
        edits.extend([("height_mm", 5), ("pitch_y_mm", 47 if annulus else 18)])
        if annulus:
            edits.append(("wall_mm", 3))
        edits.extend([("nx", 1), ("ny", 1), ("nx", 2), ("ny", 2)])
        if initial_count == 1:
            edits.extend([("nx", 1), ("ny", 1)])
        edits.extend(
            (name, value) for name, value in initial.items() if name not in {"nx", "ny"}
        )
        for index, (name, value) in enumerate(edits):
            change = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert change["errors"] == [], (name, change)
            values[name] = value
            verify(backend)
            # Retain saved growth, the combined changed dimensions, one
            # station and the final state; measure all intermediate edits.
            if (
                name == "nx" and value == 3
                or name == ("wall_mm" if annulus else "pitch_y_mm")
                and value == (3 if annulus else 18)
                or name == "ny" and value == 1
                or index == len(edits) - 1
            ):
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)
