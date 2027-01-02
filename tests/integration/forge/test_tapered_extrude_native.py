"""Native single-sided tapered extrusion proof (#450)."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf import (
    Anchor,
    Circle2D,
    Direction,
    Parameter,
    Rectangle2D,
    Sketch,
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

    with forge_session(output, command, role="build") as (forge, backend):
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

    with forge_session(output, command, "reopen-session.json", role="verify") as (
        fresh,
        backend,
    ):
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

    with forge_session(output, command, role="build") as (forge, backend):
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

    with forge_session(output, command, "reopen-session.json", role="verify") as (
        fresh,
        backend,
    ):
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

    with forge_session(output, command, role="build") as (forge, backend):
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

    with forge_session(output, command, "reopen-session.json", role="verify") as (
        fresh,
        backend,
    ):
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


@pytest.mark.verifies("VER-EXTRUDE-TAPER-REGIONS", id="TEST-EXTRUDE-TAPER-REGIONS")
@pytest.mark.parametrize(
    "kind", ["path", "polygon", "rounded", "annulus", "join", "cut"]
)
def test_tapered_sketch_regions(native_case, forge_session, native_query, kind):
    """Given: Closed sketch regions drawn with distinct geometry and a signed angle.
    When: Extrude, reopen and edit dimensions and angle.
    Then: The closed body, bounds, volume and far-end area match independent values.
    """
    common = """
from cbpf import *
size_mm = 100
height_mm = 12
c_mm = 30
h = half(size_mm)
c = c_mm
flat = size_mm - 2*c
"""
    profiles = {
        "path": """
    Path2D([Start(-h,-h), Right(size_mm), Up(size_mm), Left(size_mm), Close()])
""",
        "polygon": """
    Polygon2D([(-h,-h), (h,-h), (h,h), (-h,h)])
""",
        "rounded": """
    RoundedRectangle2D(size_mm, size_mm, radius=10)
""",
        "annulus": """
    Circle2D(d=size_mm)
    Circle2D(d=40)
""",
        "join": """
    Path2D([Start(-h+c,-h), Right(flat), LineBy(c,c), Up(flat),
            LineBy(-c,c), Left(flat), LineBy(-c,-c), Down(flat), Close()])
""",
        "cut": """
    Polygon2D([(-20,-20), (20,-20), (20,20), (-20,20)])
""",
    }
    initial = -30 if kind == "join" else -5
    source = common + f"draft_deg = {initial}\n"
    if kind == "join":
        source += """
with Sketch("Flange") as flange_profile:
    Path2D([Start(-h+10,-h), Right(size_mm-20), LineBy(10,10),
            Up(size_mm-20), LineBy(-10,10), Left(size_mm-20),
            LineBy(-10,-10), Down(size_mm-20), Close()])
base = flange_profile.extrude(3)
with Sketch("Upper", plane=base.top) as profile:
"""
    elif kind == "cut":
        source += """
with Sketch("Stock") as stock:
    Rectangle2D(size_mm, size_mm)
base = stock.extrude(30)
with Sketch("Pocket", plane=base.top) as profile:
"""
    else:
        source += 'with Sketch("Profile") as profile:\n'
    source += profiles[kind]
    if kind == "join":
        source += "model = base + profile.extrude(height_mm, taper_deg=draft_deg)\n"
    elif kind == "cut":
        source += (
            "model = base - profile.extrude(height_mm, dir=Direction.NEGATIVE, "
            "taper_deg=draft_deg)\n"
        )
    else:
        selection = ", profiles=[(35,0)]" if kind == "annulus" else ""
        source += (
            f"model = profile.extrude(height_mm, taper_deg=draft_deg{selection})\n"
        )
    output, command = native_case(f"taper_region_{kind}")
    design = output / "model.sc"

    def check(forge, backend, size, height, angle, corner):
        d = height * math.tan(math.radians(angle))
        extra = 0
        if kind == "rounded":
            area = size**2 - (4 - math.pi) * 100
            perimeter = 4 * (size - 20) + 20 * math.pi
            k = math.pi
        elif kind == "annulus":
            area = math.pi * ((size / 2) ** 2 - 20**2)
            perimeter = 2 * math.pi * (size / 2 + 20)
            k = 0
        elif kind == "join":
            area = size**2 - 2 * corner**2
            perimeter = 4 * (size - 2 * corner) + 4 * math.sqrt(2) * corner
            k = 8 * (math.sqrt(2) - 1)
            extra = 3 * (size**2 - 200)
        elif kind == "cut":
            area, perimeter, k = 1600, 160, 4
        else:
            area, perimeter, k = size**2, 4 * size, 4
        volume = height * (area + perimeter * d / 2 + k * d**2 / 3)
        cap_area = area + perimeter * d + k * d**2
        expected = 30 * size**2 - volume if kind == "cut" else extra + volume
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(expected, abs=0.05, rel=0)
        top = 30 if kind == "cut" else height + (3 if kind == "join" else 0)
        assert body.minimum == pytest.approx((-size / 2, -size / 2, 0), abs=0.01)
        assert body.maximum == pytest.approx((size / 2, size / 2, top), abs=0.01)
        z = 30 - height if kind == "cut" else top
        faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
        (cap,) = [
            face
            for face in faces
            if face.get("plane_normal") is not None
            and face["plane_normal"][2] == pytest.approx(1)
            and face["point"][2] == pytest.approx(z, abs=1e-5)
        ]
        assert cap["area"] == pytest.approx(cap_area, abs=0.01, rel=0)

    with forge_session(output, command, role="build") as (forge, backend):
        forge.execute(forge.load_model(source, filename="taper_regions.py"))
        commands = [item.to_dict() for item in backend.last_commands]
        (taper,) = [
            item["params"]
            for item in commands
            if item["command"] == "solid.extrude" and "taper" in item["params"]
        ]
        assert taper["taper"] == "draft_deg"
        assert taper["distance"] == "height_mm"
        if kind in ("join", "cut"):
            assert taper["operation"] == kind
        check(forge, backend, 100, 12, initial, 30)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        check(forge, backend, 100, 12, initial, 30)
        angle = -20 if kind == "join" else -10
        edits = [
            ("height_mm", 14, 100, 14, initial, 30),
            ("draft_deg", angle, 100, 14, angle, 30),
            ("size_mm", 110, 110, 14, angle, 30),
        ]
        if kind == "join":
            edits.append(("c_mm", 25, 110, 14, angle, 25))
        for name, value, size, height, draft, corner in edits:
            result = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == []
            check(forge, backend, size, height, draft, corner)
