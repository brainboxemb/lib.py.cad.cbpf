"""Measure neutral joint-cut execution, cardinality and saved edits."""

import math

import pytest

from cbpf.ir import (
    BoxIR,
    Circle2DIR,
    ComponentIR,
    CylinderIR,
    ExtrudeIR,
    ModelIR,
    OccurrenceIR,
    PlacementIR,
    Rectangle2DIR,
    Shape3DIR,
    SketchIR,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, JointCutIR
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize(
    ("split", "initial_depth", "include_sentinel"),
    [(True, 2, True), (True, 10, True), (False, 10, True), (False, 10, False)],
)
@pytest.mark.verifies("VER-SC-SHAPE-JOINT-CUT-REPLAY", id="TEST-JOINT-CUT-REPLAY-ROOT")
def test_joint_cut_adapter_replay(
    split, initial_depth, include_sentinel, native_case, native_session, native_query
):
    """Given: Two stable scalar roots and an unrelated intersecting body.
    When: Execute one neutral joint cut through the production adapter.
    Then: The exact result inventory and saved geometry agree across edits.
    """
    output, command = native_case(
        f"joint_cut_adapter_{split}_{initial_depth}_{include_sentinel}"
    )
    design = output / "model.sc"
    sources = (("A", 0), ("B", 10))
    if include_sentinel:
        sources += (("Sentinel", 30),)
    roots = tuple(
        Shape3DIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        for name, x in sources
    )

    def verify(backend, depth):
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured)
        if include_sentinel:
            sentinel = bodies.pop("Sentinel")
            assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(250)
            assert sentinel.minimum == pytest.approx((30, 0, 0))
            assert sentinel.maximum == pytest.approx((35, 5, 10))
        if depth < 10:
            assert bodies.keys() == {"A", "B"}
            a, b = bodies["A"], bodies["B"]
            area = 5 if split else 25
            assert a.closed and a.volume_mm3 == pytest.approx(250 - area * depth)
            assert a.minimum == pytest.approx((0, 0, 0 if split else depth))
            assert a.maximum == pytest.approx((5, 5, 10))
            assert b.closed and b.volume_mm3 == pytest.approx(25 * (10 - depth))
            assert b.minimum == pytest.approx((10, 0, depth))
            assert b.maximum == pytest.approx((15, 5, 10))
        elif split:
            expected = (((0, 0, 0), (2, 5, 10)), ((3, 0, 0), (5, 5, 10)))
            assert len(bodies) == 2 and "B" not in bodies
            for body, (lo, hi) in zip(
                sorted(bodies.values(), key=lambda item: item.minimum[0]),
                expected,
                strict=True,
            ):
                assert body.closed and body.volume_mm3 == pytest.approx(100)
                assert body.minimum == pytest.approx(lo)
                assert body.maximum == pytest.approx(hi)
        else:
            assert not bodies
        return set(bodies)

    depth = ParameterIR("cut_depth_mm", LiteralIR(initial_depth), "mm")
    first = (
        Rectangle2DIR(1, 7, (2.5, 2.5)) if split else Rectangle2DIR(7, 7, (2.5, 2.5))
    )
    sketch = SketchIR(
        "Cutters",
        Plane.XY,
        (first, Rectangle2DIR(7, 7, (12.5, 2.5)), Rectangle2DIR(7, 7, (32.5, 2.5))),
    )
    tool = Shape3DIR(ExtrudeIR(sketch, depth))
    root = Shape3DIR(JointCutIR((roots[1], roots[0]), tool))
    model = ModelIR((*roots[2:], root))

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        expected = verify(backend, initial_depth)
        if include_sentinel:
            expected.add("Sentinel")
        assert set(result.created_bodies) == expected
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["B", "A"]
        assert wire["distance"] == "cut_depth_mm"
        assert "profiles" not in wire
        assert wire["operation"] == "cut"
        assert len(result.created_features) == len(set(result.created_features))
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_depth)
        for depth in (5, 10, 2, 10, initial_depth):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": depth},
            )
            assert edit["errors"] == [], (depth, edit)
            verify(backend, depth)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, depth)
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == feature_name
            )


@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-REPLAY", id="TEST-JOINT-CUT-REPLAY-NO-CONTACT"
)
def test_joint_cut_adapter_without_initial_contact(
    native_case, native_session, native_query
):
    """Given: Two independently moved roots initially outside the cutter.
    When: Execute a joint cut and edit the saved move and cut depth.
    Then: The complete fixed result participates even without initial contact.
    """
    output, command = native_case("joint_cut_adapter_no_contact")
    design = output / "model.sc"
    shift = ParameterIR("shift_mm", LiteralIR(30), "mm")
    targets = []
    for name, x in (("A", 0), ("B", 10)):
        seed = Shape3DIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        targets.append(Shape3DIR(BodyMoveIR(seed, (shift, 0, 0)), name=name))
    sentinel = Shape3DIR(BoxIR(2, 2, 4), position=(7.5, 2.5, 2), name="Sentinel")
    depth = ParameterIR("depth_mm", LiteralIR(3), "mm")
    sketch = SketchIR("Cutter", Plane.XY, (Rectangle2DIR(19, 7, (8.5, 2.5)),))
    tool = Shape3DIR(ExtrudeIR(sketch, depth))
    model = ModelIR((sentinel, Shape3DIR(JointCutIR(tuple(targets), tool))))
    values = {"shift_mm": 30, "depth_mm": 3}
    feature = None
    feature_name = None

    def verify(backend):
        offset, depth = values["shift_mm"], values["depth_mm"]
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured) == 3
        assert bodies.keys() == {"A", "B", "Sentinel"}
        fixed = bodies.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(16)
        assert fixed.minimum == pytest.approx((6.5, 1.5, 0))
        assert fixed.maximum == pytest.approx((8.5, 3.5, 4))
        for name, origin in (("A", 0), ("B", 10)):
            body = bodies[name]
            left = origin + offset
            overlap = max(0, min(left + 5, 18) - left)
            assert body.closed
            assert body.volume_mm3 == pytest.approx(250 - 5 * overlap * depth)
            assert body.minimum == pytest.approx(
                (left, 0, depth if overlap == 5 else 0)
            )
            assert body.maximum == pytest.approx((left + 5, 5, 10))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"A", "B", "Sentinel"}
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["A", "B"]
        assert wire["distance"] == "depth_mm"
        assert "profiles" not in wire
        assert len(result.created_features) == len(set(result.created_features))
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("shift_mm", 1),
            ("shift_mm", 5),
            ("depth_mm", 6),
            ("shift_mm", 30),
            ("shift_mm", 1),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("mixed_profiles", [False, True])
@pytest.mark.verifies("VER-SC-SHAPE-JOINT-CUT-REPLAY", id="TEST-JOINT-CUT-REPLAY-MIXED")
def test_joint_cut_mixed_primitive_families(
    mixed_profiles, native_case, native_session, native_query
):
    """Given: A Box, Cylinder and unrelated intersecting Cylinder.
    When: Apply one explicit two-participant cut using separate circular or rectangular profiles.
    Then: Preserve the selection and exact volumes through saved dimension edits.
    """
    output, command = native_case(f"joint_cut_mixed_primitives_{mixed_profiles}")
    design = output / "model.sc"
    side = ParameterIR("box_side_mm", LiteralIR(10), "mm")
    diameter = ParameterIR("cylinder_diameter_mm", LiteralIR(10), "mm")
    a = Shape3DIR(BoxIR(side, side, 10), position=(0, 0, 5), name="A")
    b = Shape3DIR(CylinderIR(diameter, 10), position=(20, 0, 5), name="B")
    sentinel = Shape3DIR(CylinderIR(10, 10), position=(40, 0, 5), name="Sentinel")
    first = Rectangle2DIR(4, 4) if mixed_profiles else Circle2DIR(4)
    sketch = SketchIR(
        "Cutters",
        Plane.XY,
        (first, Circle2DIR(4, (20, 0)), Circle2DIR(4, (40, 0))),
    )
    cut_depth = ParameterIR("depth_mm", LiteralIR(3), "mm")
    tool = Shape3DIR(ExtrudeIR(sketch, cut_depth))
    model = ModelIR((sentinel, Shape3DIR(JointCutIR((b, a), tool))))
    values = {"box_side_mm": 10, "cylinder_diameter_mm": 10, "depth_mm": 3}
    feature = None
    feature_name = None

    def verify(backend):
        side_mm = values["box_side_mm"]
        radius = values["cylinder_diameter_mm"] / 2
        depth = values["depth_mm"]
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured) == 3
        assert bodies.keys() == {"A", "B", "Sentinel"}
        a, b, fixed = (bodies[name] for name in ("A", "B", "Sentinel"))
        assert a.closed and b.closed and fixed.closed
        area = 16 if mixed_profiles else math.pi * 4
        assert a.volume_mm3 == pytest.approx(10 * side_mm**2 - area * depth)
        assert b.volume_mm3 == pytest.approx(math.pi * (10 * radius**2 - 4 * depth))
        assert fixed.volume_mm3 == pytest.approx(250 * math.pi)
        half = side_mm / 2
        assert a.minimum == pytest.approx((-half, -half, 0), abs=1e-5)
        assert a.maximum == pytest.approx((half, half, 10), abs=1e-5)
        assert b.minimum == pytest.approx((20 - radius, -radius, 0), abs=1e-5)
        assert b.maximum == pytest.approx((20 + radius, radius, 10), abs=1e-5)
        assert fixed.minimum == pytest.approx((35, -5, 0), abs=1e-5)
        assert fixed.maximum == pytest.approx((45, 5, 10), abs=1e-5)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"A", "B", "Sentinel"}
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["B", "A"]
        assert "profiles" not in wire
        assert wire["distance"] == "depth_mm"
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("depth_mm", 10),
            ("box_side_mm", 8),
            ("cylinder_diameter_mm", 12),
            ("depth_mm", 1),
            ("cylinder_diameter_mm", 6),
            ("box_side_mm", 12),
            ("depth_mm", 10),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.verifies("VER-SC-SHAPE-JOINT-CUT-REPLAY", id="TEST-JOINT-CUT-REPLAY-THREE")
def test_joint_cut_three_participants_and_completed_owners(
    native_case, native_session, native_query
):
    """Given: Three fixed targets between separate completed owner groups.
    When: Apply one joint cut and restore a consumed body through saved edits.
    Then: Preserve the unchanged participant and every unrelated owner.
    """
    output, command = native_case("joint_cut_three_participants")
    design = output / "model.sc"

    def box(name, x):
        return Shape3DIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)

    a, b, c = box("A", 0), box("B", 10), box("C", 20)
    before, after = box("RootBefore", -20), box("RootAfter", 60)
    first = ComponentIR("First", (box("LocalBefore", 30),))
    second = ComponentIR("Second", (box("LocalAfter", 50),))
    depth = ParameterIR("depth_mm", LiteralIR(10), "mm")
    sketch = SketchIR(
        "Cutters",
        Plane.XY,
        (
            Rectangle2DIR(2, 2, (2.5, 2.5)),
            Rectangle2DIR(7, 7, (12.5, 2.5)),
            Rectangle2DIR(7, 7, (32.5, 2.5)),
            Rectangle2DIR(7, 7, (-17.5, 2.5)),
        ),
    )
    tool = Shape3DIR(ExtrudeIR(sketch, depth))
    root = Shape3DIR(JointCutIR((c, b, a), tool))
    model = ModelIR((before, first, root, second, after))
    component_members = {}
    feature = None
    feature_name = None

    def verify(backend, depth_mm):
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured)
        for name, x in (
            ("RootBefore", -20),
            ("LocalBefore", 30),
            ("LocalAfter", 50),
            ("RootAfter", 60),
            ("C", 20),
        ):
            body = bodies.pop(name)
            assert body.closed and body.volume_mm3 == pytest.approx(250)
            assert body.minimum == pytest.approx((x, 0, 0))
            assert body.maximum == pytest.approx((x + 5, 5, 10))
        a_body = bodies.pop("A")
        assert a_body.closed
        assert a_body.volume_mm3 == pytest.approx(250 - 4 * depth_mm)
        assert a_body.minimum == pytest.approx((0, 0, 0))
        assert a_body.maximum == pytest.approx((5, 5, 10))
        if depth_mm < 10:
            b_body = bodies.pop("B")
            assert b_body.closed
            assert b_body.volume_mm3 == pytest.approx(25 * (10 - depth_mm))
            assert b_body.minimum == pytest.approx((10, 0, depth_mm))
            assert b_body.maximum == pytest.approx((15, 5, 10))
        assert not bodies
        by_id = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert len(component_members) == 2
        for identity, names in component_members.items():
            assert set(by_id[identity]["bodies"]) == names
        expected = {"RootBefore", "RootAfter", "A", "C"}
        if depth_mm < 10:
            expected.add("B")
        assert set(by_id[0]["bodies"]) == expected
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {body.name for body in backend.measure()}
        component_members = {
            item.component: set(item.bodies) for item in result.created_components
        }
        assert set(map(frozenset, component_members.values())) == {
            frozenset({"LocalBefore"}),
            frozenset({"LocalAfter"}),
        }
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["C", "B", "A"]
        assert "profiles" not in wire
        assert len(result.created_features) == len(set(result.created_features))
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        verify(backend, 10)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 10)
        for value in (5, 10, 2, 10):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "depth_mm", "expression": value},
            )
            assert edit["errors"] == [], edit
            verify(backend, value)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, value)


@pytest.mark.parametrize("initial_depth", [5, 10])
@pytest.mark.parametrize("split", [False, True])
@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-REPLAY", id="TEST-JOINT-CUT-REPLAY-LINKED"
)
def test_component_local_joint_cut_replays(
    initial_depth, split, native_case, native_session, native_query
):
    """Given: Two bodies in a linked definition and an intersecting root sentinel.
    When: Apply a joint cut and edit through splitting or complete consumption.
    Then: Preserve the shared definition, occurrence poses and exact material.
    """
    output, command = native_case(f"component_joint_adapter_{initial_depth}_{split}")
    design = output / "model.sc"
    a = Shape3DIR(BoxIR(5, 5, 10), position=(2.5, 2.5, 5), name="A")
    b = Shape3DIR(BoxIR(5, 5, 10), position=(12.5, 2.5, 5), name="B")
    sentinel = Shape3DIR(BoxIR(5, 5, 10), position=(32.5, 2.5, 5), name="Sentinel")
    first = (
        Rectangle2DIR(1, 7, (2.5, 2.5)) if split else Rectangle2DIR(7, 7, (2.5, 2.5))
    )
    sketch = SketchIR(
        "Cutters",
        Plane.XY,
        (first, Rectangle2DIR(7, 7, (12.5, 2.5)), Rectangle2DIR(7, 7, (32.5, 2.5))),
    )
    depth = ParameterIR("cut_depth_mm", LiteralIR(initial_depth), "mm")
    tool = Shape3DIR(ExtrudeIR(sketch, depth))
    part = ComponentIR("Part", (Shape3DIR(JointCutIR((b, a), tool)),))
    link = OccurrenceIR(part, "Linked")
    model = ModelIR((sentinel, part, link, PlacementIR(link, "at", (60, 0, 0))))
    component_id = None
    occurrence_ids = set()
    feature = None
    feature_name = None

    def verify(backend, height):
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        expected = [((30, 0, 0), (35, 5, 10), 250)]
        for offset in (0, 60):
            if height < 10:
                area = 5 if split else 25
                expected.extend(
                    [
                        (
                            (offset, 0, 0 if split else height),
                            (offset + 5, 5, 10),
                            250 - area * height,
                        ),
                        (
                            (offset + 10, 0, height),
                            (offset + 15, 5, 10),
                            25 * (10 - height),
                        ),
                    ]
                )
            elif split:
                expected.extend(
                    [
                        ((offset, 0, 0), (offset + 2, 5, 10), 100),
                        ((offset + 3, 0, 0), (offset + 5, 5, 10), 100),
                    ]
                )
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo)
            assert body.maximum == pytest.approx(hi)
            assert body.volume_mm3 == pytest.approx(volume)
        tree = native_query(backend, "component.list", {})
        nodes = {entry["id"]: entry for entry in tree["components"]}
        assert set(nodes) == {0, component_id}
        assert nodes[0]["bodies"] == ["Sentinel"]
        definition = nodes[component_id]
        assert definition["parent"] == 0
        local = definition["bodies"]
        assert len(local) == len(set(local))
        if height < 10:
            assert set(local) == {"A", "B"}
        elif split:
            assert len(local) == 2 and "B" not in local
        else:
            assert not local
        occurrences = {
            entry["id"]: entry["transform"] for entry in definition["occurrences"]
        }
        assert set(occurrences) == occurrence_ids
        poses = sorted(tuple(matrix[3][:3]) for matrix in occurrences.values())
        assert poses == [(0, 0, 0), (60, 0, 0)]
        assert {entry["id"] for entry in nodes[0]["children"]} == occurrence_ids
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )
        return set(local)

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        (definition,) = result.created_components
        (linked,) = result.created_occurrences
        component_id = definition.component
        occurrence_ids = {definition.occurrence, linked.occurrence}
        assert len(occurrence_ids) == 2 and linked.component == component_id
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["B", "A"]
        assert "profiles" not in wire
        assert wire["distance"] == "cut_depth_mm"
        assert len(result.created_features) == len(set(result.created_features))
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        local = verify(backend, initial_depth)
        assert set(definition.bodies) == local
        assert set(result.created_bodies) == local | {"Sentinel"}
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_depth)
        for height in (10, 5, 2, 10, 5):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": height},
            )
            assert edit["errors"] == [], edit
            verify(backend, height)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, height)


@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-REPLAY", id="TEST-JOINT-CUT-REPLAY-NESTED"
)
def test_nested_joint_cut_uses_actual_owner_local_body_identities(
    native_case, native_session, native_query
):
    """Given: Two definitions with the same authored body names and a linked child.
    When: Cut the nested definition and edit through complete material removal.
    Then: Resolve only its actual body identities and preserve the other owner.
    """
    output, command = native_case("nested_joint_cut_owner_local_labels")
    design = output / "model.sc"

    def box(name, x, y=0):
        return Shape3DIR(BoxIR(5, 5, 10), position=(x + 2.5, y + 2.5, 5), name=name)

    first = ComponentIR("First", (box("A", 0, 100), box("B", 10, 100)))
    a, b = box("A", 0), box("B", 10)
    depth = ParameterIR("cut_depth_mm", LiteralIR(5), "mm")
    sketch = SketchIR(
        "Cutters",
        Plane.XY,
        (Rectangle2DIR(7, 7, (2.5, 2.5)), Rectangle2DIR(7, 7, (12.5, 2.5))),
    )
    tool = Shape3DIR(ExtrudeIR(sketch, depth))
    part = ComponentIR("Part", (Shape3DIR(JointCutIR((b, a), tool)),))
    link = OccurrenceIR(part, "Linked")
    assembly = ComponentIR(
        "Assembly", (part, link, PlacementIR(link, "at", (60, 0, 0))), assembly=True
    )
    model = ModelIR((first, assembly))
    first_id = part_id = assembly_id = None
    local_names = set()
    occurrences = set()
    feature = feature_name = None

    def verify(backend, height):
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        expected = [((x, 100, 0), (x + 5, 105, 10), 250) for x in (0, 10)]
        if height < 10:
            expected.extend(
                ((x, 0, height), (x + 5, 5, 10), 25 * (10 - height))
                for x in (0, 10, 60, 70)
            )
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo)
            assert body.maximum == pytest.approx(hi)
            assert body.volume_mm3 == pytest.approx(volume)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, first_id, part_id, assembly_id}
        assert set(nodes[first_id]["bodies"]) == {"A", "B"}
        assert not nodes[0]["bodies"] and not nodes[assembly_id]["bodies"]
        definition = nodes[part_id]
        assert definition["parent"] == assembly_id
        assert set(definition["bodies"]) == (local_names if height < 10 else set())
        actual = {
            item["id"]: tuple(item["transform"][3][:3])
            for item in definition["occurrences"]
        }
        assert set(actual) == occurrences
        assert set(actual.values()) == {(0, 0, 0), (60, 0, 0)}
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        definitions = {item.name: item for item in result.created_components}
        first_id = definitions["First"].component
        part_id = definitions["Part"].component
        assembly_id = definitions["Assembly"].component
        local_names = set(definitions["Part"].bodies)
        assert len(local_names) == 2 and not local_names & {"A", "B"}
        (linked,) = result.created_occurrences
        assert linked.component == part_id
        occurrences = {definitions["Part"].occurrence, linked.occurrence}
        assert len(occurrences) == 2
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert tuple(wire["targets"]) == definitions["Part"].bodies
        assert set(result.created_bodies) == local_names | {"A", "B"}
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        verify(backend, 5)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 5)
        for height in (10, 2, 10, 5):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": height},
            )
            assert edit["errors"] == [], edit
            verify(backend, height)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, height)


@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-REPLAY", id="TEST-JOINT-CUT-REPLAY-PROFILE"
)
def test_joint_cut_retains_nested_sketch_material_selection(
    native_case, native_session, native_query
):
    """Given: Two selected boxes and an unselected box under annular profiles.
    When: Apply the default extrusion material as a joint cutter and edit depth.
    Then: Preserve the inner islands instead of cutting every enclosed region.
    """
    output, command = native_case("joint_cut_annular_material")
    design = output / "model.sc"
    a, b, sentinel = (
        Shape3DIR(BoxIR(10, 10, 10), position=(x, 0, 5), name=name)
        for x, name in ((0, "A"), (20, "B"), (40, "Sentinel"))
    )
    sketch = SketchIR(
        "Annuli",
        Plane.XY,
        tuple(Circle2DIR(diameter, (x, 0)) for x in (0, 20, 40) for diameter in (6, 2)),
    )
    depth = ParameterIR("depth_mm", LiteralIR(2), "mm")
    tool = Shape3DIR(ExtrudeIR(sketch, depth))
    model = ModelIR((sentinel, Shape3DIR(JointCutIR((b, a), tool))))
    feature = feature_name = None

    def verify(backend, height):
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(measured) == len(bodies) == 3
        assert bodies.keys() == {"A", "B", "Sentinel"}
        for x, name in ((0, "A"), (20, "B"), (40, "Sentinel")):
            body = bodies[name]
            expected = 1000 if name == "Sentinel" else 1000 - 8 * math.pi * height
            assert body.closed
            assert body.volume_mm3 == pytest.approx(expected, abs=1e-5)
            assert body.minimum == pytest.approx((x - 5, -5, 0), abs=1e-5)
            assert body.maximum == pytest.approx((x + 5, 5, 10), abs=1e-5)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"A", "B", "Sentinel"}
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["B", "A"]
        assert "profiles" not in wire
        assert wire["distance"] == "depth_mm"
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        verify(backend, 2)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 2)
        for height in (5, 8, 2):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "depth_mm", "expression": height},
            )
            assert edit["errors"] == [], edit
            verify(backend, height)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, height)
