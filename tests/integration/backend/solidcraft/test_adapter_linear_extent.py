"""Adapter count/extent patterns, measured through saved parameter edits."""

import math

import pytest

from cbpf.ir import BoxIR, Circle2DIR, ModelIR, Shape3DIR, SketchIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.profile_selection import PatternProfileSelectionIR
from cbpf.ir.scalar import LiteralIR, scale_scalar
from cbpf.ir.shape import BodyPatternIR, BooleanIR, Face
from cbpf.ir.sketch_pattern import LocalSourceIR, RectangularPatternIR
from cbpf.shared.geometry import Faces, Plane


@pytest.mark.parametrize("kind", ["body", "sketch"])
@pytest.mark.parametrize("centered", [False, True])
@pytest.mark.verifies(
    "VER-PAT-LINEAR-EXTENT-REPLAY", id="TEST-PAT-LINEAR-EXTENT-REPLAY"
)
def test_adapter_count_extent_original_only_replay(
    kind, centered, native_case, native_session, native_query
):
    """Given: A single seed and independent count and extent parameters.
    When: Start at count one, grow, edit extent, shrink and reopen.
    Then: Preserve the seed and verify physical stations and saved associations.
    """
    output, command = native_case(f"count_extent_{kind}_{centered}")
    path = output / "model.sc"
    query = native_query
    count, extent = 1, 60

    def verify(backend):
        expected = _stations(count, extent, centered)
        if kind == "body":
            bodies = backend.measure()
            assert len(bodies) == count + 1
            by_name = {body.name: body for body in bodies}
            witness = by_name.pop("Witness")
            assert witness.volume_mm3 == pytest.approx(8)
            assert witness.minimum == pytest.approx((-1, 99, -1))
            assert witness.maximum == pytest.approx((1, 101, 1))
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(24)
                for body in by_name.values()
            )
            positions = {
                name: (body.minimum[0] + body.maximum[0]) / 2
                for name, body in by_name.items()
            }
            assert positions["Seed"] == pytest.approx(0)
            assert sorted(positions.values()) == pytest.approx(expected)
            row = query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == feature_name
            return {}
        state = query(backend, "sketch.inspect", {"sketch": sketch})
        circles = [curve for curve in state["curves"] if curve["type"] == "circle"]
        assert len(circles) == count
        assert all(
            curve["radius"] == pytest.approx(2)
            and curve["center_at"][1] == pytest.approx(0, abs=1e-6)
            for curve in circles
        )
        positions = {curve["id"]: curve["center_at"][0] for curve in circles}
        assert positions[seed] == pytest.approx(0, abs=1e-6)
        assert sorted(positions.values()) == pytest.approx(expected, abs=1e-6)
        assert not state["failing"]
        assert backend.measure() == ()
        pitch = extent / (count - 1) if count > 1 else 1
        return {round(x / pitch): identity for identity, x in positions.items()}

    with native_session(output, command, role="build") as backend:
        n = ParameterIR("copies_count", LiteralIR(count), "")
        length = ParameterIR("extent_mm", LiteralIR(extent), "mm")
        alignment = "center" if centered else "start"
        if kind == "body":
            pattern = BodyPatternIR(
                Shape3DIR(BoxIR(4, 3, 2), name="Seed"),
                "linear",
                (n,),
                (),
                (1, 0, 0),
                alignment=(alignment,),
                reversed=(centered,),
                extent=length,
            )
            witness = Shape3DIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness")
            executed = backend.execute(ModelIR((witness, Shape3DIR(pattern))))
            feature = executed.created_features[-1]
            feature_name = query(backend, "timeline.inspect", {"feature": feature})[
                "name"
            ]
        else:
            pattern = RectangularPatternIR(
                LocalSourceIR("entity", 0),
                n,
                None,
                1,
                None,
                (1, 0),
                None,
                alignment,
                "start",
                centered,
                False,
                extent=length,
            )
            (sketch,) = backend.execute(
                ModelIR(
                    (
                        SketchIR(
                            "SeedSketch",
                            Plane.XY,
                            (Circle2DIR(4),),
                            patterns=(pattern,),
                        ),
                    )
                )
            ).created_sketches
            (curve,) = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            seed = curve["id"]
        _verify_wire(backend, kind)
        previous = verify(backend)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert verify(backend) == previous
        for name, value, reopen in (
            ("copies_count", 4, False),
            ("extent_mm", 90, True),
            ("copies_count", 3, False),
            ("copies_count", 1, True),
            ("copies_count", 4, True),
        ):
            result = query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == [], result
            if name == "copies_count":
                count = value
            else:
                extent = value
            current = verify(backend)
            # Sketch instance identity is distinct from generated body names.
            assert all(
                current[slot] == previous[slot]
                for slot in current.keys() & previous.keys()
            )
            if reopen:
                backend.save(path)
                query(backend, "doc.open", {"path": str(path)})
                assert verify(backend) == current
            previous = current


@pytest.mark.parametrize("centered", [False, True])
@pytest.mark.verifies("VER-PAT-LINEAR-EXTENT-REPLAY", id="TEST-PAT-LINEAR-EXTENT-CUT")
def test_adapter_count_extent_applied_cut_replay(
    centered, native_case, native_session, native_query
):
    """Given: A plate with one applied bore and editable count and extent.
    When: Repeat the exact observed cut through growth, shrink and reopening.
    Then: Preserve the receiver, source feature and independent hole positions.
    """
    output, command = native_case(f"count_extent_applied_{centered}")
    path = output / "model.sc"
    query = native_query
    plate = Shape3DIR(BoxIR(240, 40, 8), name="Plate")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness")
    count, extent = 1, 60

    def verify(backend):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Plate", "Witness"}
        body, sentinel = bodies["Plate"], bodies["Witness"]
        assert body.closed and sentinel.closed
        assert body.minimum == pytest.approx((-120, -20, -4))
        assert body.maximum == pytest.approx((120, 20, 4))
        assert body.volume_mm3 == pytest.approx(240 * 40 * 8 - count * 32 * math.pi)
        assert sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((-1, 99, -1))
        assert sentinel.maximum == pytest.approx((1, 101, 1))
        faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert len(centers) == count
        assert sorted(x for x, _ in centers) == pytest.approx(
            _stations(count, extent, centered), abs=1e-6
        )
        assert all(y == 0 for _, y in centers)
        for identity, name in ((source, source_name), (feature, feature_name)):
            row = query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        n = ParameterIR("copies_count", LiteralIR(count), "")
        length = ParameterIR("extent_mm", LiteralIR(extent), "mm")
        cutter = Shape3DIR(CylinderIR(4, 20))
        bore = Shape3DIR(BooleanIR(plate, cutter, "cut"))
        pattern = BodyPatternIR(
            bore,
            "linear",
            (n,),
            (),
            (1, 0, 0),
            alignment=("center" if centered else "start",),
            reversed=(centered,),
            operation_refs=(0,),
            extent=length,
        )
        executed = backend.execute(ModelIR((witness, Shape3DIR(pattern))))
        feature = executed.created_features[-1]
        feature_name = query(backend, "timeline.inspect", {"feature": feature})["name"]
        params = _verify_wire(backend, "body")
        (source_name,) = params["features"]
        (request,) = [
            row["request"]
            for row in backend.trace
            if row.get("request", {})
            .get("params", {})
            .get("arguments", {})
            .get("command")
            == "solid.cylinder"
        ]
        (response,) = [
            row["response"]
            for row in backend.trace
            if row.get("response", {}).get("id") == request["id"]
        ]
        source = backend._payload(response["result"])["feature"]
        assert feature != source
        verify(backend)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        verify(backend)
        for name, value, reopen in (
            ("copies_count", 4, False),
            ("extent_mm", 90, True),
            ("copies_count", 3, False),
            ("copies_count", 1, True),
            ("copies_count", 4, True),
        ):
            result = query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == [], result
            if name == "copies_count":
                count = value
            else:
                extent = value
            verify(backend)
            if reopen:
                backend.save(path)
                query(backend, "doc.open", {"path": str(path)})
                verify(backend)


@pytest.mark.parametrize("count", [1, 4])
@pytest.mark.verifies(
    "VER-PAT-LINEAR-EXTENT-PROFILE", id="TEST-PAT-LINEAR-EXTENT-PROFILE"
)
def test_adapter_extent_selected_profiles(
    count, native_case, native_session, native_query
):
    """Given: A face-attached extent row with selected initial profiles.
    When: Save, reopen and edit the extent with a fixed count.
    Then: Preserve the selected original and third disk, or just the original.
    """
    output, command = native_case(f"extent_profiles_{count}")
    path = output / "model.sc"
    stock = Shape3DIR(BoxIR(240, 40, 8), name="Plate")
    length = ParameterIR("extent_mm", LiteralIR(90), "mm")
    pattern = RectangularPatternIR(
        LocalSourceIR("entity", 0),
        count,
        None,
        1,
        None,
        (1, 0),
        None,
        "start",
        "start",
        False,
        False,
        extent=length,
    )
    sketch = SketchIR(
        "Selected row", Face(stock, Faces.TOP), (Circle2DIR(4),), patterns=(pattern,)
    )
    indices = ((0, 0),) if count == 1 else ((0, 0), (2, 0))
    cut = Shape3DIR(
        ExtrudeIR(
            sketch,
            None,
            through_all=True,
            profiles=PatternProfileSelectionIR(0, indices),
        )
    )
    model = ModelIR((Shape3DIR(BooleanIR(stock, cut, "cut")),))

    def verify(backend, extent):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        assert body.volume_mm3 == pytest.approx(
            240 * 40 * 8 - len(indices) * 32 * math.pi
        )
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert centers == (
            {(0, 0)} if count == 1 else {(0, 0), (round(2 * extent / 3, 6), 0)}
        )
        inspected = native_query(backend, "sketch.inspect", {"sketch": sketch_id})
        selected_centers = {
            tuple(round(v, 6) for v in curve["center_at"])
            for curve in inspected["curves"]
            if curve["id"] in selected_ids
        }
        assert selected_centers == centers

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        (params,) = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == "solid.extrude"
        ]
        sketch_id = params["sketch"]
        selected_ids = {profile["curves"][0] for profile in params["profiles"]}
        assert len(selected_ids) == len(indices)
        verify(backend, 90)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend, 90)
        for extent in (60, 90):
            edited = native_query(
                backend,
                "parameters.change",
                {"name": "extent_mm", "expression": extent},
            )
            assert edited["errors"] == []
            verify(backend, extent)


def _verify_wire(backend, kind):
    command = (
        "solid.pattern.rectangular" if kind == "body" else "sketch.pattern.rectangular"
    )
    (params,) = [
        c.to_dict()["params"]
        for c in backend.last_commands
        if c.to_dict()["command"] == command
    ]
    assert params["distance1"] == "count_extent"
    assert params["extent1"] == "extent_mm"
    assert params["count1" if kind == "body" else "count"] == "copies_count"
    assert "spacing1" not in params and "spacing" not in params
    return params


def _stations(count, extent, centered):
    if count == 1:
        return [0]
    pitch = extent / (count - 1)
    if centered:
        # Original, negative, positive, negative, ... for reversed center.
        return sorted(
            (-(index + 1) // 2 if index % 2 else index // 2) * pitch
            for index in range(count)
        )
    return [index * pitch for index in range(count)]


@pytest.mark.parametrize(
    "kind,mode",
    [
        ("body", "count_list"),
        ("body", "spacing_extent"),
        ("sketch", "count_list"),
        ("sketch", "spacing_extent"),
        ("cut", "count_list"),
        ("cut", "spacing_extent"),
        ("cut", "count_extent"),
    ],
)
@pytest.mark.verifies(
    "VER-PAT-LINEAR-DISTANCES-REPLAY", id="TEST-PAT-LINEAR-DISTANCES-REPLAY"
)
def test_adapter_linear_distance_replay(
    kind, mode, native_case, native_session, native_query
):
    """Given: A row with editable cyclic gaps or derived count.
    When: Save, change distances and membership, and reopen after each edit.
    Then: Retain exact geometry, source ownership and surviving curve identities.
    """
    output, command = native_case(f"linear_distances_{kind}_{mode}")
    path = output / "model.sc"
    query = native_query
    centered = kind == "sketch"
    alignment = "center" if centered else "start"
    stock = Shape3DIR(BoxIR(480, 40, 8), name="Plate")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness")
    if mode == "count_list":
        n = ParameterIR("copies_count", LiteralIR(5), "")
        gap = ParameterIR("gap_mm", LiteralIR(10), "mm")
        pitch = None
        options = {"spacing_list": (gap, scale_scalar(gap, 2), scale_scalar(gap, 3))}
        initial = (0, -10, 10, -30, 30) if centered else (0, 10, 30, 60, 70)
        moved = (0, -15, 15, -45, 45) if centered else (0, 15, 45, 90, 105)
        edits = (
            ("gap_mm", 15, moved),
            ("copies_count", 1, (0,)),
            ("copies_count", 5, moved),
            ("gap_mm", 10, initial),
        )
        omitted = 2
    elif mode == "count_extent":
        n = ParameterIR("copies_count", LiteralIR(5), "")
        pitch = None
        length = ParameterIR("extent_mm", LiteralIR(80), "mm")
        options = {"extent": length}
        initial = (0, 20, 40, 60, 80)
        moved = (0, 30, 60, 90, 120)
        edits = (
            ("extent_mm", 120, moved),
            ("copies_count", 1, (0,)),
            ("copies_count", 5, moved),
            ("extent_mm", 80, initial),
        )
        omitted = 2
    else:
        n = None
        pitch = 30
        length = ParameterIR("extent_mm", LiteralIR(80), "mm")
        options = {"extent": length, "copy_at_end": True}
        initial = (0, -30, 30, -40, 40) if centered else (0, 30, 60, 80)
        edits = (
            (
                "extent_mm",
                120 if centered else 90,
                (0, -30, 30, -60, 60) if centered else (0, 30, 60, 90),
            ),
            (
                "extent_mm",
                150 if centered else 110,
                (0, -30, 30, -60, 60, -75, 75) if centered else (0, 30, 60, 90, 110),
            ),
            (
                "extent_mm",
                60 if centered else 30,
                (0, -30, 30) if centered else (0, 30),
            ),
            ("extent_mm", 80, initial),
        )
        omitted = 3

    def verify(backend, stations):
        if kind == "sketch":
            state = query(backend, "sketch.inspect", {"sketch": sketch})
            circles = [curve for curve in state["curves"] if curve["type"] == "circle"]
            assert len(circles) == len(stations)
            assert all(curve["radius"] == pytest.approx(2) for curve in circles)
            observed = {
                tuple(round(v, 6) for v in curve["center_at"]): curve["id"]
                for curve in circles
            }
            assert set(observed) == {(x, 0) for x in stations}
            assert observed[0, 0] == seed_id
            assert not state["failing"]
            assert backend.measure() == ()
            return {i: observed[x, 0] for i, x in enumerate(stations)}
        bodies = {body.name: body for body in backend.measure()}
        sentinel = bodies.pop("Witness")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((-1, 99, -1))
        assert sentinel.maximum == pytest.approx((1, 101, 1))
        if kind == "body":
            assert len(bodies) == len(stations)
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(24)
                for body in bodies.values()
            )
            positions = {
                name: (body.minimum[0] + body.maximum[0]) / 2
                for name, body in bodies.items()
            }
            assert positions["Seed"] == pytest.approx(0)
            assert sorted(positions.values()) == pytest.approx(sorted(stations))
        else:
            expected = {x for i, x in enumerate(stations) if i != omitted}
            assert set(bodies) == {"Plate"}
            plate = bodies["Plate"]
            assert plate.closed
            assert plate.minimum == pytest.approx((-240, -20, -4))
            assert plate.maximum == pytest.approx((240, 20, 4))
            assert plate.volume_mm3 == pytest.approx(
                480 * 40 * 8 - len(expected) * 32 * math.pi
            )
            faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
            centers = {
                tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
                for face in faces
                if face.get("cylinder")
                and face["cylinder"]["radius"] == pytest.approx(2)
            }
            assert centers == {(x, 0) for x in expected}
            row = query(backend, "timeline.inspect", {"feature": source_name})
            assert row["id"] == source_id
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == feature_name
        return {}

    with native_session(output, command, role="build") as backend:
        if kind == "sketch":
            pattern = RectangularPatternIR(
                LocalSourceIR("entity", 0),
                n,
                pitch,
                1,
                None,
                (1, 0),
                None,
                alignment,
                "start",
                centered,
                False,
                **options,
            )
            (sketch,) = backend.execute(
                ModelIR(
                    (
                        SketchIR(
                            "SeedSketch",
                            Plane.XY,
                            (Circle2DIR(4),),
                            patterns=(pattern,),
                        ),
                    )
                )
            ).created_sketches
            curves = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            (seed_id,) = (
                curve["id"] for curve in curves if curve["center_at"] == [0, 0]
            )
        else:
            source = Shape3DIR(BoxIR(4, 3, 2), name="Seed")
            if kind == "cut":
                source = Shape3DIR(
                    BooleanIR(stock, Shape3DIR(CylinderIR(4, 20)), "cut")
                )
            pattern = BodyPatternIR(
                source,
                "linear",
                () if n is None else (n,),
                () if pitch is None else (pitch,),
                (1, 0, 0),
                operation_refs=(0,) if kind == "cut" else None,
                suppress=(omitted,) if kind == "cut" else (),
                **options,
            )
            executed = backend.execute(ModelIR((witness, Shape3DIR(pattern))))
            feature = executed.created_features[-1]
            feature_name = query(backend, "timeline.inspect", {"feature": feature})[
                "name"
            ]
        cmd = (
            "sketch.pattern.rectangular"
            if kind == "sketch"
            else "solid.pattern.rectangular"
        )
        (params,) = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == cmd
        ]
        assert params["distance1"] == mode
        if mode == "count_list":
            assert params["spacing_list1"][0] == "gap_mm"
            assert params["count" if kind == "sketch" else "count1"] == "copies_count"
        elif mode == "count_extent":
            assert params["extent1"] == "extent_mm"
            assert params["count1"] == "copies_count"
            assert "spacing1" not in params
        else:
            assert params["extent1"] == "extent_mm" and params["copy_at_end1"]
            assert "count1" not in params and "count" not in params
        if kind == "cut":
            (source_name,) = params["features"]
            source_id = query(backend, "timeline.inspect", {"feature": source_name})[
                "id"
            ]
            assert source_id != feature
            assert params["skip"] == [omitted + 1]
        previous = verify(backend, initial)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert verify(backend, initial) == previous
        for parameter, value, stations in edits:
            edited = query(
                backend, "parameters.change", {"name": parameter, "expression": value}
            )
            assert edited["errors"] == [], edited
            current = verify(backend, stations)
            assert all(
                current[i] == previous[i] for i in current.keys() & previous.keys()
            )
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert verify(backend, stations) == current
            previous = current


@pytest.mark.parametrize("mode", ["count_list", "spacing_extent"])
@pytest.mark.verifies(
    "VER-PAT-LINEAR-DISTANCES-PROFILE", id="TEST-PAT-LINEAR-DISTANCES-PROFILE"
)
def test_adapter_nonuniform_selected_profiles(
    mode, native_case, native_session, native_query
):
    """Given: A nonuniform face-attached row and two fixed profile selections.
    When: Edit gaps or extent and reopen the saved model.
    Then: Preserve the selected original and logical slot, not a moving endpoint.
    """
    output, command = native_case(f"nonuniform_profiles_{mode}")
    path = output / "model.sc"
    stock = Shape3DIR(BoxIR(480, 40, 8), name="Plate")
    if mode == "count_list":
        count = ParameterIR("copies_count", LiteralIR(5), "")
        gap = ParameterIR("gap_mm", LiteralIR(10), "mm")
        spacing = None
        options = {"spacing_list": (gap, scale_scalar(gap, 2), 30)}
        indices = ((0, 0), (2, 0))
        initial = 30
        edits = (
            ("gap_mm", 15, 45),
            ("copies_count", 3, 45),
            ("copies_count", 5, 45),
            ("gap_mm", 10, 30),
        )
    else:
        count = None
        spacing = 30
        extent = ParameterIR("extent_mm", LiteralIR(80), "mm")
        options = {"extent": extent, "copy_at_end": True}
        indices = ((0, 0), (3, 0))
        initial = 80
        edits = (("extent_mm", 90, 90), ("extent_mm", 110, 90), ("extent_mm", 80, 80))
    row = RectangularPatternIR(
        LocalSourceIR("entity", 0),
        count,
        spacing,
        1,
        None,
        (1, 0),
        None,
        "start",
        "start",
        False,
        False,
        **options,
    )
    sketch = SketchIR(
        "Selected row", Face(stock, Faces.TOP), (Circle2DIR(4),), patterns=(row,)
    )
    cut = Shape3DIR(
        ExtrudeIR(
            sketch,
            None,
            through_all=True,
            profiles=PatternProfileSelectionIR(0, indices),
        )
    )
    model = ModelIR((Shape3DIR(BooleanIR(stock, cut, "cut")),))

    def verify(backend, selected_x):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        assert body.minimum == pytest.approx((-240, -20, -4))
        assert body.maximum == pytest.approx((240, 20, 4))
        assert body.volume_mm3 == pytest.approx(480 * 40 * 8 - 64 * math.pi)
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert centers == {(0, 0), (selected_x, 0)}
        inspected = native_query(backend, "sketch.inspect", {"sketch": sketch_id})
        selected_centers = {
            tuple(round(v, 6) for v in curve["center_at"])
            for curve in inspected["curves"]
            if curve["id"] in selected_ids
        }
        assert selected_centers == centers

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        (params,) = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == "solid.extrude"
        ]
        sketch_id = params["sketch"]
        selected_ids = {profile["curves"][0] for profile in params["profiles"]}
        assert len(selected_ids) == 2
        verify(backend, initial)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend, initial)
        for parameter, value, selected_x in edits:
            edited = native_query(
                backend, "parameters.change", {"name": parameter, "expression": value}
            )
            assert edited["errors"] == [], edited
            verify(backend, selected_x)
            backend.save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            verify(backend, selected_x)
