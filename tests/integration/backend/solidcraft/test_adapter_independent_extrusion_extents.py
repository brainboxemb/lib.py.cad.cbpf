"""Independent extrusion extents through the neutral SolidCraft adapter."""

import math

import pytest

from cbpf.ir import BoxIR, Circle2DIR, ModelIR, Shape3DIR, SketchIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.extrude import ExtrudeIR, ToObjectIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.ir.shape import BooleanIR, Face
from cbpf.shared.geometry import Direction, Faces, Plane


def _parameter(name, value):
    return ParameterIR(name, LiteralIR(value), "mm")


def _edit(backend, query, name, value):
    result = query(backend, "parameters.change", {"name": name, "expression": value})
    assert result["errors"] == []


def _profile(name="Profile", plane=Plane.XY):
    return SketchIR(name, plane, (Circle2DIR(10),))


def _verify_cylinder(backend, query, feature, lower, upper):
    bodies = {body.name: body for body in backend.measure()}
    assert set(bodies) == {"Witness", "Cylinder"}
    body, witness = bodies["Cylinder"], bodies["Witness"]
    assert body.closed and witness.closed
    assert body.minimum == pytest.approx((-5, -5, lower), abs=1e-6)
    assert body.maximum == pytest.approx((5, 5, upper), abs=1e-6)
    assert body.volume_mm3 == pytest.approx(25 * math.pi * (upper - lower))
    assert witness.minimum == pytest.approx((99, -1, -1))
    assert witness.maximum == pytest.approx((101, 1, 1))
    assert witness.volume_mm3 == pytest.approx(8)
    assert query(backend, "timeline.inspect", {"feature": feature})["id"] == feature


@pytest.mark.parametrize("initial", [(0, 10), (4, 0), (4, 10)])
@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-REPLAY", id="TEST-FINITE-SIDE-EDITS"
)
def test_finite_side_edits(initial, native_case, native_session, native_query):
    """Given: A cylinder with independently authored signed endpoints, including initial zero.
    When: Edit both endpoints independently and reopen every saved result.
    Then: The exact feature and independent witness retain expected bounds and volume.
    """
    output, command = native_case(f"finite_sides_{initial[0]}_{initial[1]}")
    path = output / "model.sc"
    query = native_query
    back, front = initial
    lower = _parameter("back_mm", back)
    upper = _parameter("front_mm", front)
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(100, 0, 0), name="Witness")
    cylinder = Shape3DIR(
        ExtrudeIR(_profile(), (scale_scalar(lower, -1), upper)), name="Cylinder"
    )
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((witness, cylinder)))
        feature = executed.created_features[-1]
        _verify_cylinder(backend, query, feature, -back, front)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        _verify_cylinder(backend, query, feature, -back, front)
        for key, value in (
            ("back_mm", 8),
            ("front_mm", 17),
            ("back_mm", 0),
            ("back_mm", 4),
            ("front_mm", 0),
            ("front_mm", 10),
        ):
            _edit(backend, query, key, value)
            if key == "back_mm":
                back = value
            else:
                front = value
            _verify_cylinder(backend, query, feature, -back, front)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            _verify_cylinder(backend, query, feature, -back, front)


@pytest.mark.parametrize("mode", ["positive", "negative", "both", "from", "offset"])
@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-REPLAY", id="TEST-REFERENCE-AND-START-REPLAY"
)
def test_reference_and_start_replay(mode, native_case, native_session, native_query):
    """Given: A cylinder with a reference termination or independent start offset.
    When: Edit the reference plane, offset or finite length and reopen.
    Then: The exact feature preserves its selected plane and analytic geometry.
    """
    output, command = native_case(f"extent_reference_{mode}")
    path = output / "model.sc"
    query = native_query
    reach = _parameter("reach_mm", 20)
    extra = _parameter("extra_mm", 3)
    distance = _parameter("length_mm", 10)
    upper = ConstructionPlaneIR(Plane.XY, moves=((0, 0, reach),))
    lower = ConstructionPlaneIR(Plane.XY, moves=((0, 0, scale_scalar(reach, -1)),))
    source = _profile()
    if mode == "positive":
        intent = ExtrudeIR(source, (0, ToObjectIR(upper, extra)))
    elif mode == "negative":
        intent = ExtrudeIR(source, (ToObjectIR(lower, extra), 0))
    elif mode == "both":
        intent = ExtrudeIR(source, (ToObjectIR(lower, extra), ToObjectIR(upper)))
    elif mode == "from":
        intent = ExtrudeIR(source, distance, start_offset=extra, from_object=upper)
    else:
        intent = ExtrudeIR(source, distance, Direction.BOTH, start_offset=extra)
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(100, 0, 0), name="Witness")
    cylinder = Shape3DIR(intent, name="Cylinder")

    def check(backend, reach, extra, distance):
        lo, hi = {
            "positive": (0, reach + extra),
            "negative": (-reach - extra, 0),
            "both": (-reach - extra, reach),
            "from": (reach + extra, reach + extra + distance),
            "offset": (extra - distance / 2, extra + distance / 2),
        }[mode]
        _verify_cylinder(backend, query, feature, lo, hi)

    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((witness, cylinder)))
        feature = executed.created_features[-1]
        commands = [item.to_dict() for item in backend.last_commands]
        extrusion = next(
            item["params"] for item in commands if item["command"] == "solid.extrude"
        )
        for field in ("to", "to2", "from"):
            if field in extrusion:
                assert type(extrusion[field]["plane"]) is int
        check(backend, 20, 3, 10)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        reach_value, extra_value, length_value = 20, 3, 10
        check(backend, reach_value, extra_value, length_value)
        edits = [("extra_mm", -2), ("extra_mm", 5)]
        if mode != "offset":
            edits.insert(0, ("reach_mm", 30))
        if mode in {"from", "offset"}:
            edits.append(("length_mm", 17))
        for key, value in edits:
            _edit(backend, query, key, value)
            if key == "reach_mm":
                reach_value = value
            elif key == "extra_mm":
                extra_value = value
            else:
                length_value = value
            check(backend, reach_value, extra_value, length_value)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, reach_value, extra_value, length_value)


@pytest.mark.parametrize("both", [False, True])
@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-REPLAY", id="TEST-EXACT-SUPPORT-OPEN-INTERVAL"
)
def test_exact_support_open_interval(both, native_case, native_session, native_query):
    """Given: An attached bore with an inward open side and a finite or open opposite side.
    When: Edit the receiver height and any finite endpoint, including zero, and reopen.
    Then: Only the exact receiver is cut; the independent witness is unchanged.
    """
    output, command = native_case(f"open_interval_{both}")
    path = output / "model.sc"
    query = native_query
    height = _parameter("height_mm", 40)
    finite = _parameter("outward_mm", 0)
    stock = Shape3DIR(BoxIR(40, 40, height), name="Stock")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(100, 0, 0), name="Witness")
    tool = Shape3DIR(
        ExtrudeIR(
            _profile("Bore", Face(stock, Faces.TOP)),
            (None, None if both else finite),
        )
    )
    result = Shape3DIR(BooleanIR(stock, tool, "cut"))

    def check(backend, height):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Stock", "Witness"}
        body, sentinel = bodies["Stock"], bodies["Witness"]
        assert body.closed and sentinel.closed
        assert body.volume_mm3 == pytest.approx((1600 - 25 * math.pi) * height)
        assert body.minimum == pytest.approx((-20, -20, -height / 2))
        assert body.maximum == pytest.approx((20, 20, height / 2))
        assert sentinel.volume_mm3 == pytest.approx(8)
        assert query(backend, "timeline.inspect", {"feature": feature})["id"] == feature

    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((witness, result)))
        feature = executed.created_features[-1]
        check(backend, 40)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 40)
        if not both:
            _edit(backend, query, "outward_mm", 5)
            check(backend, 40)
            _edit(backend, query, "outward_mm", 0)
            check(backend, 40)
        for height_value in (50, 30, 40):
            _edit(backend, query, "height_mm", height_value)
            check(backend, height_value)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, height_value)


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-REPLAY", id="TEST-TO-NEXT-REPLAY"
)
def test_to_next_tracks_nearest_body(native_case, native_session, native_query):
    """Given: A cylinder directed toward two earlier independent slabs.
    When: Move the near slab beyond and back before the far slab; reopen after edits.
    Then: The cylinder follows the nearest stop without consuming either slab.
    """
    output, command = native_case("to_next_replay")
    path = output / "model.sc"
    query = native_query
    near = _parameter("near_mm", 20)
    slab = Shape3DIR(BoxIR(20, 20, 2), name="Near").translated(
        0, 0, add_scalar(near, 1)
    )
    far = Shape3DIR(BoxIR(20, 20, 2), position=(0, 0, 41), name="Far")
    cylinder = Shape3DIR(ExtrudeIR(_profile(), None, to_next=True), name="Cylinder")

    def check(backend, distance):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Near", "Far", "Cylinder"}
        for name in ("Near", "Far"):
            assert bodies[name].closed
            assert bodies[name].volume_mm3 == pytest.approx(800)
        assert bodies["Near"].minimum[2] == pytest.approx(distance)
        assert bodies["Far"].minimum[2] == pytest.approx(40)
        body = bodies["Cylinder"]
        upper = min(distance, 40)
        assert body.closed
        assert body.minimum == pytest.approx((-5, -5, 0))
        assert body.maximum == pytest.approx((5, 5, upper))
        assert body.volume_mm3 == pytest.approx(25 * math.pi * upper)
        assert query(backend, "timeline.inspect", {"feature": feature})["id"] == feature

    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((slab, far, cylinder)))
        feature = executed.created_features[-1]
        check(backend, 20)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20)
        for distance in (50, 10, 20):
            _edit(backend, query, "near_mm", distance)
            check(backend, distance)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, distance)


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-REPLAY", id="TEST-REFERENCE-JOIN-REPLAY"
)
def test_reference_join_keeps_stop_independent(
    native_case, native_session, native_query
):
    """Given: A named receiver and a separate slab at the reference plane.
    When: Join the cylinder to the receiver and independently edit the stopping plane.
    Then: The receiver grows to the plane while the stop stays independent.
    """
    output, command = native_case("reference_join_replay")
    path = output / "model.sc"
    query = native_query
    reach = _parameter("reach_mm", 30)
    stock = Shape3DIR(BoxIR(40, 40, 10), position=(0, 0, 5), name="Stock")
    stop = Shape3DIR(BoxIR(20, 20, 2), name="Stop").translated(
        0, 0, add_scalar(reach, 1)
    )
    plane = ConstructionPlaneIR(Plane.XY, moves=((0, 0, reach),))
    tool = Shape3DIR(
        ExtrudeIR(_profile("Boss", Face(stock, Faces.TOP)), (0, ToObjectIR(plane)))
    )
    result = Shape3DIR(BooleanIR(stock, tool, "join"))

    def check(backend, height):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Stock", "Stop"}
        body, lid = bodies["Stock"], bodies["Stop"]
        assert body.closed and lid.closed
        assert body.minimum == pytest.approx((-20, -20, 0))
        assert body.maximum == pytest.approx((20, 20, height))
        assert body.volume_mm3 == pytest.approx(16000 + 25 * math.pi * (height - 10))
        assert lid.minimum == pytest.approx((-10, -10, height))
        assert lid.maximum == pytest.approx((10, 10, height + 2))
        assert lid.volume_mm3 == pytest.approx(800)
        assert query(backend, "timeline.inspect", {"feature": feature})["id"] == feature

    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((stop, result)))
        feature = executed.created_features[-1]
        check(backend, 30)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 30)
        for height in (40, 20, 30):
            _edit(backend, query, "reach_mm", height)
            check(backend, height)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, height)


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-REPLAY", id="TEST-EXACT-RECEIVER-EXTENT-MODES"
)
@pytest.mark.parametrize(
    "mode", ["outward_open", "mixed_reference", "next", "to_plane"]
)
def test_exact_receiver_additional_modes(
    mode, native_case, native_session, native_query
):
    """Given: A supported top face and two independent axial witness slabs.
    When: Apply outward-open, mixed-reference, To Next or plane-limited cuts.
    Then: Only the exact receiver changes, with independently editable depth.
    """
    output, command = native_case(f"receiver_extent_{mode}")
    path = output / "model.sc"
    query = native_query
    height = _parameter("height_mm", 40)
    depth = _parameter("depth_mm", 5)
    stock = Shape3DIR(BoxIR(40, 40, height), name="Stock")
    above = Shape3DIR(BoxIR(20, 20, 2), position=(0, 0, 81), name="Above")
    below = Shape3DIR(BoxIR(20, 20, 2), position=(0, 0, -81), name="Below")
    source = _profile("Bore", Face(stock, Faces.TOP))
    stop = ConstructionPlaneIR(
        Plane.XY,
        moves=((0, 0, add_scalar(scale_scalar(height, 0.5), scale_scalar(depth, -1))),),
    )
    if mode == "outward_open":
        intent = ExtrudeIR(source, (scale_scalar(depth, -1), None))
    elif mode == "mixed_reference":
        intent = ExtrudeIR(source, (ToObjectIR(stop), None))
    elif mode == "next":
        intent = ExtrudeIR(source, None, Direction.NEGATIVE, to_next=True)
    else:
        intent = ExtrudeIR(source, (ToObjectIR(stop), 0))
    result = Shape3DIR(BooleanIR(stock, Shape3DIR(intent), "cut"))

    def check(backend, height_value, depth_value):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Stock", "Above", "Below"}
        body = bodies["Stock"]
        assert body.closed
        cut_depth = height_value if mode == "next" else depth_value
        assert body.volume_mm3 == pytest.approx(
            1600 * height_value - 25 * math.pi * cut_depth
        )
        assert body.minimum == pytest.approx((-20, -20, -height_value / 2))
        assert body.maximum == pytest.approx((20, 20, height_value / 2))
        for name, lower, upper in (("Above", 80, 82), ("Below", -82, -80)):
            witness = bodies[name]
            assert witness.closed
            assert witness.minimum == pytest.approx((-10, -10, lower))
            assert witness.maximum == pytest.approx((10, 10, upper))
            assert witness.volume_mm3 == pytest.approx(800)
        assert query(backend, "timeline.inspect", {"feature": feature})["id"] == feature

    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((above, below, result)))
        feature = executed.created_features[-1]
        check(backend, 40, 5)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        height_value, depth_value = 40, 5
        check(backend, height_value, depth_value)
        edits = [("height_mm", 50), ("height_mm", 30), ("height_mm", 40)]
        if mode != "next":
            edits[1:1] = [("depth_mm", 8), ("depth_mm", 3)]
        for key, value in edits:
            _edit(backend, query, key, value)
            if key == "height_mm":
                height_value = value
            else:
                depth_value = value
            check(backend, height_value, depth_value)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, height_value, depth_value)
