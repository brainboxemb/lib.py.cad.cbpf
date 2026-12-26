"""SolidCraft pattern quantity, source identity and saved-edit evidence."""

import math

import pytest

from cbpf.ir import BoxIR, Circle2DIR, ModelIR, Shape3DIR, SketchIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.profile_selection import PatternProfileSelectionIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, Face
from cbpf.ir.sketch_pattern import LocalSourceIR, RectangularPatternIR
from cbpf.shared.geometry import Faces, Plane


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
        base = Shape3DIR(BoxIR(60, 40, 8), name="Plate")
        tool = Shape3DIR(CylinderIR(4, 20), position=(-15, 0, 0))
        source = Shape3DIR(BooleanIR(base, tool, "cut"))
    else:
        source = Shape3DIR(BoxIR(10, 6, 4), name="Seed")
    if kind == "linear":
        pattern = BodyPatternIR(
            source,
            kind,
            (count,),
            (20,),
            (1, 0, 0),
            operation_refs=(0,) if applied else None,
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
            operation_refs=(0,) if applied else None,
        )
    model = ModelIR((Shape3DIR(pattern),))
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
        base = Shape3DIR(BoxIR(200, 80, 8), name="Plate")
        tool = Shape3DIR(CylinderIR(4, 20))
        source = Shape3DIR(BooleanIR(base, tool, "cut"))
    else:
        source = Shape3DIR(BoxIR(10, 6, 4), name="Seed")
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
        operation_refs=(0,) if applied else None,
        suppress=omissions if applied else (),
    )
    model = ModelIR((Shape3DIR(pattern),))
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


@pytest.mark.parametrize("layout", ["start", "center_reversed", "grid"])
@pytest.mark.parametrize("suppressed", [False, True])
@pytest.mark.verifies("VER-SKPAT-SIGNED-REPLAY", id="TEST-SKPAT-SIGNED-REPLAY")
def test_adapter_signed_sketch_saved_edits(
    layout, suppressed, native_case, native_session, native_query
):
    """Given: A signed sketch row or grid and an optional generated omission.
    When: Save, change both pitch signs and edit count without retiring the
    omitted slot.
    Then: Preserve the original, surviving logical IDs and construction flags.
    """
    output, command = native_case(f"signed_sketch_{layout}_{suppressed}")
    design = output / "model.sc"
    grid = layout == "grid"
    centered = layout == "center_reversed"
    count = ParameterIR("copies_count", LiteralIR(4), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(-15), "mm")
    second = ParameterIR("second_mm", LiteralIR(-12), "mm") if grid else None
    omission = (1, 0) if grid else (0, 0) if centered else (1, 0)
    omitted_slot = (2, 1 if grid else 0)
    pattern = RectangularPatternIR(
        LocalSourceIR("entity", 0),
        count,
        pitch,
        2 if grid else 1,
        second,
        (1, 0),
        (0, 1) if grid else None,
        "center" if centered else "start",
        "start",
        centered,
        False,
        suppress=(omission,) if suppressed else (),
    )
    model = ModelIR(
        (SketchIR("SeedSketch", Plane.XY, (Circle2DIR(4),), patterns=(pattern,)),)
    )
    initial = [0, 15, -15, 30] if centered else [0, -15, -30, -45]
    positive = [0, -15, 15, -30] if centered else [0, 15, 30, 45]

    def verify(backend, xs, y2):
        expected = {
            (i, j): (x, y)
            for i, x in enumerate(xs)
            for j, y in enumerate([0, y2] if grid else [0])
        }
        state = native_query(backend, "sketch.inspect", {"sketch": sketch})
        assert not state["failing"]
        circles = [curve for curve in state["curves"] if curve["type"] == "circle"]
        assert len(circles) == len(expected)
        by_point = {
            tuple(round(v, 6) for v in curve["center_at"][:2]): curve
            for curve in circles
        }
        assert set(by_point) == set(expected.values())
        identities = {}
        for slot, point in expected.items():
            curve = by_point[point]
            assert curve["radius"] == pytest.approx(2)
            assert bool(curve.get("construction")) == (
                suppressed and slot == omitted_slot
            )
            identities[slot] = curve["id"]
        assert identities[(0, 0)] == seed
        assert backend.measure() == ()
        return identities

    with native_session(output, command, role="build") as backend:
        (sketch,) = backend.execute(model).created_sketches
        (wire,) = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == "sketch.pattern.rectangular"
        ]
        (seed,) = wire["entities"]
        assert wire["count"] == "copies_count"
        assert wire["spacing"] == "pitch_mm"
        assert wire["dir"] == [1, 0]
        assert wire["reversed"] is centered
        if grid:
            assert wire["spacing2"] == "second_mm"
            assert wire["dir2"] == [0, 1]
            assert wire["reversed2"] is False
        previous = verify(backend, initial, -12)
        if suppressed:
            (toggle,) = [
                c.to_dict()["params"]
                for c in backend.last_commands
                if c.to_dict()["command"] == "sketch.construction"
            ]
            assert toggle["curves"] == [previous[omitted_slot]]
            assert toggle["value"] is True
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        assert verify(backend, initial, -12) == previous
        retained_count = 3 if suppressed else 1
        stages = [
            ("pitch_mm", 15, positive, -12),
            ("copies_count", retained_count, positive[:retained_count], -12),
            ("copies_count", 4, positive, -12),
            ("pitch_mm", -15, initial, -12),
        ]
        if grid:
            stages.append(("second_mm", 12, initial, 12))
        for key, value, xs, y2 in stages:
            result = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert result["errors"] == [], (key, result)
            current = verify(backend, xs, y2)
            assert all(
                current[slot] == previous[slot]
                for slot in current.keys() & previous.keys()
            )
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            assert verify(backend, xs, y2) == current
            previous = current


@pytest.mark.parametrize("grid", [False, True])
@pytest.mark.verifies("VER-PROFSEL-SIGNED-REPLAY", id="TEST-PROFSEL-SIGNED-REPLAY")
def test_adapter_signed_selected_profiles(
    grid, native_case, native_session, native_query
):
    """Given: A signed sketch grid with the original and a generated disk selected.
    When: Save, reopen and independently change the authored pitch signs.
    Then: The exact initially selected IDs cut at the independently expected centers.
    """
    output, command = native_case(f"signed_selected_profiles_{grid}")
    design = output / "model.sc"
    stock = Shape3DIR(BoxIR(200, 80, 8), name="Plate")
    pitch = ParameterIR("pitch_mm", LiteralIR(-15), "mm")
    second = ParameterIR("second_mm", LiteralIR(-12), "mm") if grid else None
    pattern = RectangularPatternIR(
        LocalSourceIR("entity", 0),
        4,
        pitch,
        2 if grid else 1,
        second,
        (1, 0),
        (0, 1) if grid else None,
        "start",
        "start",
        False,
        False,
    )
    sketch = SketchIR(
        "Selected disks",
        Face(stock, Faces.TOP),
        (Circle2DIR(4),),
        patterns=(pattern,),
    )
    indices = ((3, 1), (1, 0)) if grid else ((3, 0), (1, 0))
    cut = Shape3DIR(
        ExtrudeIR(
            sketch,
            None,
            through_all=True,
            profiles=PatternProfileSelectionIR(0, indices),
        )
    )
    model = ModelIR((Shape3DIR(BooleanIR(stock, cut, "cut")),))

    def verify(backend, x, y):
        expected = {(0, 0), (x, y)}
        (plate,) = backend.measure()
        assert plate.name == "Plate" and plate.closed
        assert plate.minimum == pytest.approx((-100, -40, -4))
        assert plate.maximum == pytest.approx((100, 40, 4))
        assert plate.volume_mm3 == pytest.approx(200 * 80 * 8 - 64 * math.pi)
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert centers == expected
        state = native_query(backend, "sketch.inspect", {"sketch": sketch_id})
        selected = {
            curve["id"]: tuple(round(v, 6) for v in curve["center_at"][:2])
            for curve in state["curves"]
            if curve["id"] in selected_ids
        }
        assert set(selected) == selected_ids
        assert set(selected.values()) == expected
        assert selected[seed] == (0, 0)
        return selected

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        commands = [c.to_dict() for c in backend.last_commands]
        (row,) = [
            c["params"]
            for c in commands
            if c["command"] == "sketch.pattern.rectangular"
        ]
        (extrusion,) = [
            c["params"] for c in commands if c["command"] == "solid.extrude"
        ]
        assert row["spacing"] == "pitch_mm"
        if grid:
            assert row["spacing2"] == "second_mm"
        (seed,) = row["entities"]
        sketch_id = extrusion["sketch"]
        selected_ids = {profile["curves"][0] for profile in extrusion["profiles"]}
        assert len(selected_ids) == 2 and seed in selected_ids
        before = verify(backend, -30, -12 if grid else 0)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        assert verify(backend, -30, -12 if grid else 0) == before
        stages = [("pitch_mm", 15, 30, -12 if grid else 0)]
        if grid:
            stages.append(("second_mm", 12, 30, 12))
        stages.append(("pitch_mm", -15, -30, 12 if grid else 0))
        for key, value, x, y in stages:
            result = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert result["errors"] == [], (key, result)
            current = verify(backend, x, y)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            assert verify(backend, x, y) == current
