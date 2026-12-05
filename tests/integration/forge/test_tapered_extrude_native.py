"""Native single-sided tapered extrusion proof (#450)."""

import math

import pytest

from forge import Anchor, Parameter, Rectangle2D, TaperedBox
from forge.ir import ModelIR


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
    shape = TaperedBox(
        60,
        40,
        height,
        from_z=5,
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
        _verify_box(forge, backend, native_query, 20, 2)
        forge.save(design)

    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_box(fresh, backend, native_query, 20, 2)
        for name, value, h, i in (
            ("height_mm", 24, 24, 2),
            ("inset_mm", 3, 24, 3),
            ("inset_mm", 2, 24, 2),
            ("height_mm", 20, 20, 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_box(fresh, backend, native_query, h, i)


def _verify_box(forge, backend, query, height, inset):
    (body,) = forge.measure()
    assert body.name == "DraftBox" and body.closed
    assert body.minimum == pytest.approx((-60, 0, -height), abs=1e-5)
    assert body.maximum == pytest.approx((0, 40, 0), abs=1e-5)
    volume = 12000 + (height - 5) * (2400 - 100 * inset + 4 * inset**2 / 3)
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
def test_tapered_box_documented_example(native_case, forge_session):
    """Given: The documented bottom-anchored tapered box.
    When: Execute its literal public construction.
    Then: The exact closed body has independent bounds and volume.
    """
    shape = TaperedBox(
        60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox"
    )
    output, command = native_case("tapered_box")
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((shape.to_ir(),)))
        assert result.created_bodies == ("DraftBox",)
        (body,) = forge.measure()
        assert body.closed
        assert body.minimum == pytest.approx((-30, -20, 0))
        assert body.maximum == pytest.approx((30, 20, 10))
        assert body.volume_mm3 == pytest.approx(12000 + 5 * (2400 - 500 + 100 / 3))
