"""Native single-sided tapered extrusion proof (#450)."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf import (
    Anchor,
    Axis,
    Box,
    Close,
    Circle2D,
    Direction,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Rectangle2D,
    Right,
    Sketch,
    Start,
    TaperedBox,
)
from cbpf.ir import ModelIR


@pytest.mark.verifies("VER-EXTRUDE-TAPER-NATIVE", id="TEST-EXTRUDE-TAPER-NATIVE")
def test_tapered_rectangle_saved_edits(native_case, forge_session, native_query):
    """Given: A non-square rectangle, height and negative taper.
    When: Extrude once and independently edit native height and draft.
    Then: The far-end area, bounds and integrated volume remain associative.
    """
    height = Parameter("height_mm", 20)
    draft = Parameter("draft_deg", -5)
    shape = Rectangle2D(60, 40).extrude(height, taper_deg=draft, name="Draft")
    output, command = native_case("tapered_rectangle")
    design = output / "model.sc"

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((shape.to_ir(),)))
        assert result.created_bodies == ("Draft",)
        (extrusion,) = [
            item.to_dict()
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert extrusion["params"]["taper"] == "draft_deg"
        assert extrusion["params"]["distance"] == "height_mm"
        _verify(forge, backend, native_query, 20, -5)
        forge.save(design)

    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify(fresh, backend, native_query, 20, -5)
        for name, value, h, angle in (
            ("draft_deg", 5, 20, 5),
            ("height_mm", 24, 24, 5),
            ("draft_deg", -5, 24, -5),
            ("height_mm", 20, 20, -5),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify(fresh, backend, native_query, h, angle)


def _verify(forge, backend, query, height, angle):
    (body,) = forge.measure()
    assert body.name == "Draft" and body.closed
    delta = height * math.tan(math.radians(angle))
    growth = max(0, delta)
    volume = height * (2400 + 100 * delta + 4 * delta**2 / 3)
    assert body.minimum == pytest.approx((-30 - growth, -20 - growth, 0), abs=1e-5)
    assert body.maximum == pytest.approx((30 + growth, 20 + growth, height), abs=1e-5)
    assert body.volume_mm3 == pytest.approx(volume, rel=1e-7)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    (top,) = [
        face
        for face in faces
        if face.get("plane_normal") is not None
        and face["plane_normal"][2] == pytest.approx(1)
        and face["point"][2] == pytest.approx(height)
    ]
    assert top["area"] == pytest.approx((60 + 2 * delta) * (40 + 2 * delta), rel=1e-7)


@pytest.mark.verifies("VER-TAPERED-BOX-NATIVE", id="TEST-TAPERED-BOX-NATIVE")
def test_tapered_box_saved_edits(native_case, forge_session, native_query):
    """Given: A top-corner anchored rectangular base with drafted upper walls.
    When: Save, reopen and edit total height and top inset.
    Then: The exact native join, volume and outer anchor remain associative.
    """
    height = Parameter("height_mm", 20)
    inset = Parameter("inset_mm", 2)
    transition = Parameter("transition_mm", 5)
    shape = TaperedBox(
        60,
        40,
        height,
        from_z=transition,
        inset=inset,
        anchor=Anchor.FRONT_TOP_RIGHT,
        name="DraftBox",
    )
    output, command = native_case("tapered_box_saved_edits")
    design = output / "model.sc"

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((shape.to_ir(),)))
        assert result.created_bodies == ("DraftBox",)
        commands = [item.to_dict() for item in backend.last_commands]
        extrusions = [
            item["params"] for item in commands if item["command"] == "solid.extrude"
        ]
        assert len(extrusions) == 2
        assert "taper" not in extrusions[0]
        assert extrusions[1]["operation"] == "join"
        assert not any(
            item["command"] in ("solid.loft", "solid.combine") for item in commands
        )
        _verify_box(forge, backend, native_query, 20, 2, 5)
        forge.save(design)

    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_box(fresh, backend, native_query, 20, 2, 5)
        for name, value, h, i, t in (
            ("height_mm", 24, 24, 2, 5),
            ("inset_mm", 3, 24, 3, 5),
            ("transition_mm", 8, 24, 3, 8),
            ("transition_mm", 5, 24, 3, 5),
            ("inset_mm", 2, 24, 2, 5),
            ("height_mm", 20, 20, 2, 5),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_box(fresh, backend, native_query, h, i, t)


def _verify_box(forge, backend, query, height, inset, transition):
    (body,) = forge.measure()
    assert body.name == "DraftBox" and body.closed
    assert body.minimum == pytest.approx((-60, 0, -height), abs=1e-5)
    assert body.maximum == pytest.approx((0, 40, 0), abs=1e-5)
    volume = 2400 * transition + (height - transition) * (
        2400 - 100 * inset + 4 * inset**2 / 3
    )
    assert body.volume_mm3 == pytest.approx(volume, rel=1e-7)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    (top,) = [
        face
        for face in faces
        if face.get("plane_normal") is not None
        and face["plane_normal"][2] == pytest.approx(1)
        and face["point"][2] == pytest.approx(0, abs=1e-5)
    ]
    assert top["area"] == pytest.approx((60 - 2 * inset) * (40 - 2 * inset))


@pytest.mark.verifies("VER-TAPERED-BOX-NATIVE", id="TEST-TAPERED-BOX-EXAMPLE")
def test_tapered_box_documented_example(native_case, forge_session, snapshot_examples):
    """Given: The documented bottom-anchored tapered box.
    When: Execute the public example and capture actual native evidence.
    Then: The exact closed body has independent bounds and volume.
    """
    output, command = native_case("tapered_box")
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(snapshot_examples / "tapered_box" / "model.py")
        result = forge.execute(model)
        assert not result.simulated
        assert result.created_bodies == ("DraftBox",)
        (body,) = forge.measure()
        assert body.closed
        assert body.minimum == pytest.approx((-30, -20, 0))
        assert body.maximum == pytest.approx((30, 20, 10))
        assert body.volume_mm3 == pytest.approx(12000 + 5 * (2400 - 500 + 100 / 3))
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
        (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
        (output / "execution.json").write_text(
            json.dumps({**asdict(result), "status": "passed"}, indent=2)
        )
        (output / "verification.json").write_text(
            json.dumps(
                {
                    "result": "passed",
                    "execution_id": result.execution_id,
                    "bodies": [asdict(body)],
                },
                indent=2,
            )
        )


@pytest.mark.verifies("VER-EXTRUDE-TAPER-NATIVE", id="TEST-EXTRUDE-TAPER-CIRCLE")
def test_tapered_circle_negative_direction(native_case, forge_session, native_query):
    """Given: A circle on an explicit sketch with initially zero editable taper.
    When: Extrude in the negative direction, reopen and edit angle and height.
    Then: The axial bounds, far cap and independent frustum volume follow edits.
    """
    height = Parameter("height_mm", 12)
    draft = Parameter("draft_deg", 0)
    with Sketch("Round profile") as profile:
        Circle2D(d=20)
    shape = profile.extrude(
        height, dir=Direction.NEGATIVE, taper_deg=draft, name="Draft"
    )
    output, command = native_case("tapered_circle_negative")
    design = output / "model.sc"

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((shape.to_ir(),)))
        assert result.created_bodies == ("Draft",)
        (extrusion,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert extrusion["direction"] == "negative"
        assert extrusion["taper"] == "draft_deg"
        assert extrusion["distance"] == "height_mm"
        _verify_circle(forge, backend, native_query, 12, 0)
        forge.save(design)

    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_circle(fresh, backend, native_query, 12, 0)
        for name, value, h, angle in (
            ("draft_deg", -5, 12, -5),
            ("height_mm", 16, 16, -5),
            ("draft_deg", 5, 16, 5),
            ("draft_deg", 0, 16, 0),
            ("height_mm", 12, 12, 0),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_circle(fresh, backend, native_query, h, angle)


def _verify_circle(forge, backend, query, height, angle):
    (body,) = forge.measure()
    assert body.name == "Draft" and body.closed
    radius = 10 + height * math.tan(math.radians(angle))
    outer = max(10, radius)
    volume = math.pi * height * (100 + 10 * radius + radius**2) / 3
    assert body.minimum == pytest.approx((-outer, -outer, -height), abs=1e-5)
    assert body.maximum == pytest.approx((outer, outer, 0), abs=1e-5)
    assert body.volume_mm3 == pytest.approx(volume, rel=1e-7)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    (cap,) = [
        face
        for face in faces
        if face.get("plane_normal") is not None
        and face["plane_normal"][2] == pytest.approx(-1)
        and face["point"][2] == pytest.approx(-height)
    ]
    assert cap["area"] == pytest.approx(math.pi * radius**2, rel=1e-7)


@pytest.mark.verifies("VER-EXTRUDE-TAPER-NATIVE", id="TEST-EXTRUDE-TAPER-CONTOUR-GEOMETRY")
def test_tapered_trapezoid_saved_edits(native_case, forge_session, native_query):
    """Given: A 10/6 mm trapezoid, 3 mm high, and editable depth and draft.
    When: Extrude, reopen, edit depth and angle, and restore the inputs.
    Then: The far cap and volume follow the independent edge-offset formula.
    """
    depth = Parameter("depth_mm", 8)
    draft = Parameter("draft_deg", -2)
    with Sketch("Dovetail section") as sketch:
        Path2D([Start(-5, 0), Right(10), LineTo(3, 3), LineTo(-3, 3), Close()])
    shape = sketch.extrude(depth, taper_deg=draft, name="Dovetail")
    output, command = native_case("tapered_trapezoid")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((shape.to_ir(),)))
        assert result.created_bodies == ("Dovetail",)
        _verify_trapezoid(forge, backend, native_query, 8, -2)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_trapezoid(fresh, backend, native_query, 8, -2)
        for name, value, height, angle in (
            ("draft_deg", 2, 8, 2),
            ("depth_mm", 10, 10, 2),
            ("draft_deg", -2, 10, -2),
            ("depth_mm", 8, 8, -2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_trapezoid(fresh, backend, native_query, height, angle)


def _verify_trapezoid(forge, backend, query, height, angle):
    (body,) = forge.measure()
    assert body.closed and body.name == "Dovetail"
    delta = height * math.tan(math.radians(angle))
    perimeter = 16 + 2 * math.sqrt(13)
    corner_factor = 4 * math.sqrt(13) / 3
    volume = height * (24 + perimeter * delta / 2 + corner_factor * delta**2 / 3)
    assert body.volume_mm3 == pytest.approx(volume, rel=1e-7)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    (cap,) = [
        face
        for face in faces
        if face.get("plane_normal") is not None
        and face["plane_normal"][2] == pytest.approx(1)
        and face["point"][2] == pytest.approx(height)
    ]
    area = 24 + perimeter * delta + corner_factor * delta**2
    assert cap["area"] == pytest.approx(area, rel=1e-7)


@pytest.mark.verifies("VER-EXTRUDE-TAPER-NATIVE", id="TEST-EXTRUDE-TAPER-LINEAR-PATTERN")
@pytest.mark.parametrize("cut", [False, True])
def test_tapered_contour_linear_pattern(cut, native_case, forge_session, native_query):
    """Given: A plate and a detached trapezoid draft applied to it.
    When: Repeat the exact cut or join, edit count and pitch, and reopen.
    Then: Retain one closed plate and the expected drafted stations and volume.
    """
    count = Parameter("key_count", 3)
    pitch = Parameter("pitch_mm", 20)
    draft = Parameter("draft_deg", -2)
    plate = Box(60, 100, 10, anchor=Anchor.BOTTOM, name="Plate")
    with Sketch("Dovetail", plane=Plane.XY, offset=10) as sketch:
        Path2D([
            Start(-5, -21.5), Right(10), LineTo(3, -18.5),
            LineTo(-3, -18.5), Close(),
        ])
    tool = sketch.extrude(
        3, dir=Direction.NEGATIVE if cut else Direction.POSITIVE, taper_deg=draft,
    )
    plate = plate - tool if cut else plate + tool
    model = plate.linear_pattern(tool, count=count, spacing=pitch, direction=Axis.Y)
    output, command = native_case(f"taper_pattern_{'cut' if cut else 'join'}")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((model.to_ir(),)))
        assert result.created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        (seed,) = [item for item in commands if item["command"] == "solid.extrude"]
        assert seed["params"]["operation"] == ("cut" if cut else "join")
        assert seed["params"]["targets"] == ["Plate"]
        (pattern,) = [
            item for item in commands if item["command"] == "solid.pattern.rectangular"
        ]
        assert len(pattern["params"]["features"]) == 1
        assert "bodies" not in pattern["params"]
        assert not any(item["command"] == "solid.combine" for item in commands)
        _verify_pattern(forge, backend, native_query, cut, 3, 20, -2)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_pattern(fresh, backend, native_query, cut, 3, 20, -2)
        for name, value, n, spacing, angle in (
            ("key_count", 2, 2, 20, -2),
            ("pitch_mm", 18, 2, 18, -2),
            ("key_count", 3, 3, 18, -2),
            ("draft_deg", 2, 3, 18, 2),
            ("draft_deg", -2, 3, 18, -2),
            ("pitch_mm", 20, 3, 20, -2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_pattern(fresh, backend, native_query, cut, n, spacing, angle)


def _verify_pattern(forge, backend, query, cut, count, pitch, angle):
    (body,) = forge.measure()
    assert body.closed and body.name == "Plate"
    delta = 3 * math.tan(math.radians(angle))
    perimeter = 16 + 2 * math.sqrt(13)
    corner_factor = 4 * math.sqrt(13) / 3
    volume = 3 * (24 + perimeter * delta / 2 + corner_factor * delta**2 / 3)
    expected = 60000 + (-1 if cut else 1) * count * volume
    assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    caps = [
        face
        for face in faces
        if face.get("plane_normal") is not None
        and face["plane_normal"][2] == pytest.approx(1)
        and face["point"][2] == pytest.approx(7 if cut else 13)
    ]
    assert len(caps) == count
    area = 24 + perimeter * delta + corner_factor * delta**2
    assert [face["area"] for face in caps] == pytest.approx([area] * count, rel=1e-7)
    stations = sorted(face["point"][1] for face in caps)
    assert [b - a for a, b in zip(stations, stations[1:])] == pytest.approx(
        [pitch] * (count - 1), abs=1e-5,
    )
