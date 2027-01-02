"""Measure ordinary patterned cylinder tools through the neutral adapter."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR
from cbpf.shared.geometry import Anchor


@pytest.mark.verifies(
    "VER-SHAPE-PATTERN-TOOL-GEOMETRY", id="TEST-SHAPE-PATTERN-TOOL-GEOMETRY"
)
@pytest.mark.parametrize(
    ("operation", "layout", "initial_count"),
    [
        ("join", "grid", 1),
        ("join", "grid", 3),
        ("cut", "grid", 1),
        ("cut", "grid", 3),
        ("join", "overlap", 3),
        ("cut", "overlap", 3),
        ("cut", "outside", 1),
        ("cut", "outside", 3),
    ],
)
def test_ordinary_pattern_tool(
    operation, layout, initial_count, native_case, native_session, native_query
):
    """Given: A direct cylindrical tool patterned before the ordinary Boolean.
    When: Execute, grow and shrink counts, edit pitch and size, save and reopen.
    Then: The receiver alone survives with exact applied feature and geometry.
    """
    output, command = native_case(
        f"ordinary_pattern_tool_{operation}_{layout}_{initial_count}"
    )
    design = output / "model.sc"
    cut = operation == "cut"
    initial = {
        "tool_count": initial_count,
        "row_count": 2 if layout == "grid" and initial_count == 3 else 1,
        "pitch_mm": 3 if layout == "overlap" else 10,
        "row_pitch_mm": 12,
        "height_mm": 5 if cut else 8,
        "diameter_mm": 4,
    }
    values = initial.copy()
    params = {
        name: ParameterIR(
            name, LiteralIR(value), "" if name.endswith("_count") else "mm"
        )
        for name, value in initial.items()
    }
    x0 = -5 if layout == "outside" else 10
    z = 3 if cut else 4
    plate = Shape3DIR(
        BoxIR(60, 40, 5),
        position=(30, 20, 0),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    seed = Shape3DIR(
        CylinderIR(params["diameter_mm"], params["height_mm"]),
        position=(x0, 15, z),
        anchor=Anchor.BOTTOM,
    )
    tools = Shape3DIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (params["tool_count"], params["row_count"]),
            (params["pitch_mm"], params["row_pitch_mm"]),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    root = Shape3DIR(BooleanIR(plate, tools, operation))
    model = ModelIR((root,))
    authored = model.to_dict()

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        count, rows = values["tool_count"], values["row_count"]
        pitch, dy = values["pitch_mm"], values["row_pitch_mm"]
        height, radius = values["height_mm"], values["diameter_mm"] / 2
        xs = [x0 + i * pitch for i in range(count) if x0 + i * pitch >= 0]
        ys = [15 + j * dy for j in range(rows)]
        overlap = (
            2 * radius**2 * math.acos(pitch / (2 * radius))
            - pitch / 2 * math.sqrt(4 * radius**2 - pitch**2)
            if pitch < 2 * radius
            else 0
        )
        area = rows * (len(xs) * math.pi * radius**2 - max(0, len(xs) - 1) * overlap)
        expected = 12000 + area * (z - 5 if cut else z + height - 5)
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((0, 0, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (60, 40, 5 if cut else z + height), abs=1e-5
        )
        centers = [(x, y) for x in xs for y in ys]
        points = [(2, 5)] + [
            (x, y + offset)
            for x in xs + [(a + b) / 2 for a, b in zip(xs, xs[1:])]
            for y in ys
            for offset in (0, 3)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [{"origin": [x, y, 30], "dir": [0, 0, -1]} for x, y in points],
            },
        )["hits"]
        assert len(hits) == len(points)
        for hit, (x, y) in zip(hits, points, strict=True):
            covered = any(
                (x - cx) ** 2 + (y - cy) ** 2 < radius**2 for cx, cy in centers
            )
            expected_z = (z if cut else z + height) if covered else 5
            assert hit["point"] == pytest.approx((x, y, expected_z), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert result.created_bodies == ("Plate",)
        assert model.to_dict() == authored
        commands = [item.to_dict() for item in backend.last_commands]
        (seed_command,) = [
            row for row in commands if row["command"] == "solid.cylinder"
        ]
        assert seed_command["params"]["operation"] == operation
        assert seed_command["params"]["targets"] == ["Plate"]
        (pattern,) = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        assert pattern["params"]["features"] == [_observed_seed(backend, native_query)]
        assert pattern["params"]["count1"] == "tool_count"
        assert pattern["params"]["count2"] == "row_count"
        assert pattern["params"]["spacing1"] == "pitch_mm"
        assert pattern["params"]["spacing2"] == "row_pitch_mm"
        assert "bodies" not in pattern["params"]
        assert not any(row["command"] == "solid.combine" for row in commands)
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        # Measure every edit. Reopen at count growth, layout/pitch change,
        # changed dimensions, collapse to one, regrowth and final restoration.
        edits = [("tool_count", 4, True)]
        if layout == "grid":
            edits.extend([("row_count", 2, False), ("row_pitch_mm", 10, True)])
        edits.append(("pitch_mm", 1.5 if layout == "overlap" else 8, True))
        edits.extend(
            [
                ("height_mm", initial["height_mm"] + 1, False),
                ("diameter_mm", 4.6, True),
                ("tool_count", 2, False),
                ("tool_count", 1, True),
                ("tool_count", 3, True),
                ("pitch_mm", 10, True),
            ]
        )
        edits.extend((name, value, False) for name, value in initial.items())
        for index, (name, value, reopen) in enumerate(edits):
            change = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert change["errors"] == [], (name, change)
            values[name] = value
            verify(backend)
            if reopen or index == len(edits) - 1:
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)


def _observed_seed(backend, native_query):
    (request,) = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == "solid.cylinder"
    ]
    (response,) = [
        row["response"]
        for row in backend.trace
        if row.get("response", {}).get("id") == request["id"]
    ]
    identity = backend._payload(response["result"])["feature"]
    assert type(identity) is int and identity >= 0
    return native_query(backend, "timeline.inspect", {"feature": identity})["name"]
