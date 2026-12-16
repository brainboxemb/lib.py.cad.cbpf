"""SolidCraft body and cut patterns that remain editable at count one."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR


@pytest.mark.parametrize("kind", ["linear", "rectangular"])
@pytest.mark.parametrize("applied", [False, True])
@pytest.mark.verifies("VER-SOLPAT-COUNT-ONE-EDIT", id="TEST-SOLPAT-COUNT-ONE-EDIT")
def test_adapter_pattern_one_original_saved_edits(
    kind, applied, native_case, native_session, native_query
):
    """Keep a one-instance pattern editable without replacing its source.

    Given: A linear or rectangular pattern of one box or one drilled cut.
    When: Save, reopen and change the copy count from one to two and back.
    Then: Body count, cut centers, bounds, volume and pattern identity agree.
    """
    output, command = native_case(f"pattern_one_{kind}_{applied}")
    count = ParameterIR("copies_count", LiteralIR(1), "")
    if applied:
        base = ShapeIR(BoxIR(60, 40, 8), name="Plate")
        tool = ShapeIR(CylinderIR(4, 20), position=(-15, 0, 0))
        source = ShapeIR(BooleanIR(base, tool, "cut"))
    else:
        source = ShapeIR(BoxIR(10, 6, 4), name="Seed")
    if kind == "linear":
        pattern = BodyPatternIR(
            source,
            kind,
            (count,),
            (20,),
            (1, 0, 0),
            source_step=0 if applied else None,
        )
    else:
        pattern = BodyPatternIR(
            source,
            kind,
            (count, 1),
            (20, 20),
            (1, 0, 0),
            (0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            source_step=0 if applied else None,
        )
    model = ModelIR((ShapeIR(pattern),))
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        (original,) = executed.created_bodies
        identity = executed.created_features[-1]
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        commands = [c.to_dict() for c in backend.last_commands]
        (native,) = [
            c["params"] for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert native["count1"] == "copies_count"
        assert ("features" in native) is applied
        assert ("bodies" in native) is not applied
        _verify_pattern_one(backend, native_query, original, applied, 1)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_pattern_one(backend, native_query, original, applied, 1)
        for value in (2, 1):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "copies_count", "expression": value},
            )
            assert edit["errors"] == []
            _verify_pattern_one(backend, native_query, original, applied, value)
            observed = native_query(backend, "timeline.inspect", {"feature": identity})
            assert observed["name"] == name
            saved = output / f"copies-{value}.sc"
            backend.save(saved)
            native_query(backend, "doc.open", {"path": str(saved)})
            _verify_pattern_one(backend, native_query, original, applied, value)


def _verify_pattern_one(backend, query, original, applied, count):
    bodies = backend.measure()
    if applied:
        (body,) = bodies
        assert body.name == original and body.closed
        assert body.minimum == pytest.approx((-30, -20, -4))
        assert body.maximum == pytest.approx((30, 20, 4))
        assert body.volume_mm3 == pytest.approx((60 * 40 - count * math.pi * 4) * 8)
        faces = query(backend, "model.faces", {"body": original})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert centers == {(-15 + i * 20, 0) for i in range(count)}
    else:
        assert len(bodies) == count
        assert all(
            body.closed and body.volume_mm3 == pytest.approx(240) for body in bodies
        )
        assert sorted(tuple(body.minimum) for body in bodies) == [
            (-5 + i * 20, -3, -2) for i in range(count)
        ]
        seed = next(body for body in bodies if body.name == original)
        assert seed.minimum == pytest.approx((-5, -3, -2))
        assert seed.maximum == pytest.approx((5, 3, 2))


@pytest.mark.parametrize("layout", ["start", "center_reversed", "grid"])
@pytest.mark.parametrize("applied", [False, True])
@pytest.mark.verifies("VER-SOLPAT-COUNT-ONE-EDIT", id="TEST-SOLPAT-SIGNED-SPACING-EDIT")
def test_adapter_signed_spacing_saved_edits(
    layout, applied, native_case, native_session, native_query
):
    """Given: A body or applied cut with an initially negative named pitch.
    When: Save, change pitch sign, reduce count to one and restore the row.
    Then: Preserve the original, exact positions and any omitted logical slot.
    """
    output, command = native_case(f"signed_spacing_{layout}_{applied}")
    design = output / "model.sc"
    grid = layout == "grid"
    centered = layout == "center_reversed"
    count = ParameterIR("copies_count", LiteralIR(4), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(-15), "mm")
    if applied:
        base = ShapeIR(BoxIR(200, 80, 8), name="Plate")
        tool = ShapeIR(CylinderIR(4, 20))
        source = ShapeIR(BooleanIR(base, tool, "cut"))
    else:
        source = ShapeIR(BoxIR(10, 6, 4), name="Seed")
    omissions = ((1, 0),) if grid else (0,) if centered else (1,)
    pattern = BodyPatternIR(
        source,
        "rectangular" if grid else "linear",
        (count, 2) if grid else (count,),
        (pitch, -12) if grid else (pitch,),
        (1, 0, 0),
        (0, 1, 0) if grid else None,
        alignment=("start", "start") if grid else ("center" if centered else "start",),
        reversed=(False, False) if grid else (centered,),
        source_step=0 if applied else None,
        suppress=omissions if applied else (),
    )
    model = ModelIR((ShapeIR(pattern),))
    initial = [0, 15, -15, 30] if centered else [0, -15, -30, -45]
    positive = [0, -15, 15, -30] if centered else [0, 15, 30, 45]

    def verify(backend, xs):
        stations = {
            (i, j): (x, y)
            for i, x in enumerate(xs)
            for j, y in enumerate([0, -12] if grid else [0])
        }
        if applied:
            stations.pop((2, 1 if grid else 0), None)
            (plate,) = backend.measure()
            assert plate.closed and plate.name == original
            assert plate.minimum == pytest.approx((-100, -40, -4))
            assert plate.maximum == pytest.approx((100, 40, 4))
            assert plate.volume_mm3 == pytest.approx(
                200 * 80 * 8 - len(stations) * 32 * math.pi
            )
            faces = native_query(backend, "model.faces", {"body": original})["faces"]
            centers = {
                tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
                for face in faces
                if face.get("cylinder")
                and face["cylinder"]["radius"] == pytest.approx(2)
            }
            assert centers == set(stations.values())
        else:
            bodies = backend.measure()
            assert len(bodies) == len(stations)
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(240) for body in bodies
            )
            assert sorted(tuple(body.minimum) for body in bodies) == sorted(
                (x - 5, y - 3, -2) for x, y in stations.values()
            )
            seed = next(body for body in bodies if body.name == original)
            assert seed.minimum == pytest.approx((-5, -3, -2))
            assert seed.maximum == pytest.approx((5, 3, 2))
        assert (
            native_query(backend, "timeline.inspect", {"feature": identity})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        original = "Plate" if applied else "Seed"
        assert original in executed.created_bodies
        identity = executed.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": identity})[
            "name"
        ]
        (wire,) = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == "solid.pattern.rectangular"
        ]
        assert wire["count1"] == "copies_count"
        assert wire["spacing1"] == "pitch_mm"
        assert ("features" in wire) is applied
        assert ("bodies" in wire) is not applied
        assert wire["reversed"] is centered
        if grid:
            assert wire["spacing2"] == -12
        if applied:
            assert wire["skip"] == ([6] if grid else [3])
        else:
            assert "skip" not in wire
        verify(backend, initial)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial)
        for key, value, xs in (
            ("pitch_mm", 15, positive),
            ("copies_count", 1, [0]),
            ("copies_count", 4, positive),
            ("pitch_mm", -15, initial),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            verify(backend, xs)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, xs)
