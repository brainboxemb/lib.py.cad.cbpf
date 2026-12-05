"""Public applied additive patterns retain one exact editable native join."""

import math

import pytest

_BASE = """
from forge import Anchor, Box, Circle2D, Cylinder, Faces, Rectangle2D, Sketch

height_mm = 4
pitch_x_mm = 40
pitch_y_mm = 20

plate = Box(100, 60, 2, anchor=Anchor.BOTTOM, name="Plate")
"""
_SEEDS = {
    "cylinder": """
post = Cylinder(d=6, h=height_mm, anchor=Anchor.BOTTOM).move(-20, -10, 2)
""",
    "extrude": """
with Sketch("Seed", plane=plate.face(Faces.TOP)) as sketch:
    Rectangle2D(6, 4).move(-20, -10)
post = sketch.extrude(height_mm)
""",
    "annulus": """
with Sketch("Seed", plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=6).move(-20, -10)
    Circle2D(d=2.5).move(-20, -10)
post = sketch.extrude(height_mm)
""",
}
_PATTERN = """
plate = plate + post
plate = plate.rectangular_pattern(
    post, count=(2, 2), spacing=(pitch_x_mm, pitch_y_mm)
)
"""


@pytest.mark.parametrize("kind", ["cylinder", "extrude", "annulus"])
def test_applied_additive_pattern_native(
    kind, native_case, native_query, forge_session
):
    """Given: A direct additive seed selected by its authored operand.
    When: Execute its rectangular pattern, reopen and edit three parameters.
    Then: Retain one closed receiver, exact feature history and four stations.
    """
    output, command = native_case(f"applied_additive_{kind}")
    seed_command = "solid.cylinder" if kind == "cylinder" else "solid.extrude"
    design = output / "model.sc"
    with forge_session(output, command, "initial-session.json") as (forge, backend):
        model = forge.load_model(
            _BASE + _SEEDS[kind] + _PATTERN, filename=f"additive_{kind}.py"
        )
        assert len(model.objects) == 1
        result = forge.execute(model)
        assert result.created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        (seed,) = [item for item in commands if item["command"] == seed_command]
        assert seed["params"]["operation"] == "join"
        assert seed["params"]["targets"] == ["Plate"]
        (pattern,) = [
            item for item in commands if item["command"] == "solid.pattern.rectangular"
        ]
        observed = native_query(
            backend, "timeline.inspect", {"feature": _feature(backend, seed_command)}
        )
        assert pattern["params"]["features"] == [observed["name"]]
        assert "bodies" not in pattern["params"]
        assert not any(item["command"] == "solid.combine" for item in commands)
        _verify(forge, backend, native_query, kind, 4, 40, 20)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(design.resolve())})
        _verify(fresh, reopened, native_query, kind, 4, 40, 20)
        for name, value, expected in (
            ("height_mm", 5, (5, 40, 20)),
            ("pitch_x_mm", 38, (5, 38, 20)),
            ("pitch_y_mm", 18, (5, 38, 18)),
            ("height_mm", 4, (4, 38, 18)),
            ("pitch_x_mm", 40, (4, 40, 18)),
            ("pitch_y_mm", 20, (4, 40, 20)),
        ):
            change = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert change["errors"] == [], (name, change)
            _verify(fresh, reopened, native_query, kind, *expected)
        fresh.save(output / "restored.sc")


def _feature(backend, command):
    (request,) = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == command
    ]
    (response,) = [
        row["response"]
        for row in backend.trace
        if row.get("response", {}).get("id") == request["id"]
    ]
    identity = backend._payload(response["result"])["feature"]
    assert type(identity) is int and identity >= 0
    return identity


def _verify(forge, backend, query, kind, height, px, py):
    (body,) = forge.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-50, -30, 0))
    assert body.maximum == pytest.approx((50, 30, 2 + height))
    area = {"cylinder": math.pi * 9, "extrude": 24, "annulus": math.pi * (9 - 1.25**2)}
    assert body.volume_mm3 == pytest.approx(
        12000 + 4 * area[kind] * height, abs=1e-4, rel=0
    )
    offsets = (0, 2, 4) if kind == "annulus" else (0, 4)
    heights = [2, 2 + height, 2] if kind == "annulus" else [2 + height, 2]
    points = [
        (-20 + i * px + offset, -10 + j * py)
        for i in range(2)
        for j in range(2)
        for offset in offsets
    ]
    hits = query(
        backend,
        "view.pick",
        {
            "bodies": [body.name],
            "clouds": False,
            "rays": [{"origin": [x, y, 34], "dir": [0, 0, -1]} for x, y in points],
        },
    )["hits"]
    assert len(hits) == len(points)
    assert [hit["point"][2] for hit in hits] == pytest.approx(heights * 4)
