"""Measure independent oriented results through one SolidCraft partition."""

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Move3DIR, SplitIR, SplitSideIR
from cbpf.shared.geometry import Keep, Plane


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-ROLES-REPLAY", id="TEST-SPLIT-ROLES-REPLAY")
@pytest.mark.parametrize("order", [(1, -1), (-1, 1), (1,), (-1,)])
@pytest.mark.parametrize("linked", [False, True])
def test_move_independent_roles(
    order, linked, native_case, native_session, native_query
):
    """Given: A convex partition, independent move expressions and a witness.
    When: Move either or both sides, edit stock and plane, and reopen the model.
    Then: Preserve the shared producer, both role geometries and feature identities.
    """
    output, command = native_case(f"split_roles_{order}_{linked}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    shift = ParameterIR("stock_x_mm", LiteralIR(1), "mm")
    stock = Shape3DIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    stock = Shape3DIR(Move3DIR(stock, (shift, 0, 0)), name="Stock")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(
        Plane.YZ, moves=((section, 0, 0),), rotations=((0, 0, angle),)
    )
    producer = Shape3DIR(SplitIR(stock, plane))
    sides = {
        1: Shape3DIR(SplitSideIR(producer, Keep.POSITIVE)),
        -1: Shape3DIR(SplitSideIR(producer, Keep.NEGATIVE)),
    }
    names = {1: "positive_y_mm", -1: "negative_y_mm"}
    values = {"height_mm": 6, "section_mm": 2, "angle_deg": 0, "stock_x_mm": 1}
    for side in order:
        initial = 0 if side == 1 else -15
        values[names[side]] = initial
        distance = ParameterIR(names[side], LiteralIR(initial), "mm")
        sides[side] = sides[side].translated(0, distance, 0).translated(0, 0, 1)
    ordered = (*order, *(side for side in (1, -1) if side not in order))
    roots = tuple(sides[side] for side in ordered)
    if linked:
        part = ComponentIR("Part", roots)
        occurrence = OccurrenceIR(part, "Linked", inherit_pose=False)
        model = ModelIR(
            (
                witness,
                part,
                PlacementIR(part, "at", (100, 10, 0), (0, 0, 90)),
                occurrence,
                PlacementIR(occurrence, "at", (200, 20, 0), (0, 0, -90)),
            )
        )
    else:
        model = ModelIR((witness, *roots))

    def verify(backend):
        h, x, angle_value, dx = (
            values[key]
            for key in ("height_mm", "section_mm", "angle_deg", "stock_x_mm")
        )
        sign = 1 if angle_value == 0 else -1
        expected = [((49, -1, 0), (51, 1, 2), 8)]
        for side in (1, -1):
            lo, hi = (x, dx + 10) if side * sign > 0 else (dx - 10, x)
            dy = values.get(names[side], 0)
            z = int(side in order)
            volume = (hi - lo) * 8 * h
            if linked:
                expected.extend(
                    [
                        ((96 - dy, 10 + lo, z), (104 - dy, 10 + hi, h + z), volume),
                        ((196 + dy, 20 - hi, z), (204 + dy, 20 - lo, h + z), volume),
                    ]
                )
            else:
                expected.append(((lo, dy - 4, z), (hi, dy + 4, h + z), volume))
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        if linked:
            assert set(nodes) == {0, component}
            assert nodes[0]["bodies"] == ["Sentinel"]
            assert set(nodes[component]["bodies"]) == set(role_bodies.values())
            assert {row["id"] for row in nodes[component]["occurrences"]} == {
                source_id,
                linked_id,
            }
        else:
            assert set(nodes) == {0}
            assert set(nodes[0]["bodies"]) == {"Sentinel", *role_bodies.values()}
        for identity, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        wire = [item.to_dict() for item in backend.last_commands]
        (split,) = [
            row["params"] for row in wire if row["command"] == "solid.split_body"
        ]
        if linked:
            (definition,) = result.created_components
            component, source_id = definition.component, definition.occurrence
            (linked_result,) = result.created_occurrences
            linked_id = linked_result.occurrence
            assert linked_result.component == component
            bodies = set(definition.bodies)
        else:
            bodies = set(result.created_bodies) - {"Sentinel"}
        # At the initial section, the negative piece has the larger volume.
        negative = split["body"]
        (positive,) = bodies - {negative}
        role_bodies = {1: positive, -1: negative}
        moves = [row["params"] for row in wire if row["command"] == "solid.move"]
        assert moves[-2 * len(order) :] == [
            move
            for side in order
            for move in (
                {"bodies": [role_bodies[side]], "translate": [0, names[side], 0]},
                {"bodies": [role_bodies[side]], "translate": [0, 0, 1]},
            )
        ]
        assert not any(row["command"] == "solid.remove" for row in wire)
        feature_ids = result.created_features[-(1 + 2 * len(order)) :]
        partition = feature_ids[0]
        assert len(set(feature_ids)) == 1 + 2 * len(order)
        features = [
            (
                identity,
                native_query(backend, "timeline.inspect", {"feature": identity})[
                    "name"
                ],
            )
            for identity in feature_ids
        ]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        failed = native_query(
            backend,
            "parameters.change",
            {"name": "section_mm", "expression": 40},
        )
        assert any(
            error["feature"] == dict(features)[partition]
            and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        edits = [
            ("section_mm", 2),
            ("height_mm", 9),
            ("section_mm", -3),
            ("angle_deg", 180),
            ("stock_x_mm", 3),
            *[(names[side], 20 * side) for side in order],
            ("angle_deg", 0),
            ("stock_x_mm", -2),
            ("section_mm", 4),
            *[(names[side], 0) for side in order],
        ]
        for key, value in edits:
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-ROLES-REPLAY", id="TEST-SPLIT-ROLES-TWINS")
def test_independent_equal_partitions(native_case, native_session, native_query):
    """Given: Two equal but independently authored partitions of separate stock.
    When: Move all four sides to distinct places and edit their common dimension.
    Then: Preserve two producers, four disjoint bodies and exact role bindings.
    """
    output, command = native_case("split_roles_independent_equal")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    producers = tuple(
        Shape3DIR(SplitIR(Shape3DIR(BoxIR(20, 8, height), anchor="bottom"), Plane.YZ))
        for _ in range(2)
    )
    assert producers[0] == producers[1] and producers[0] is not producers[1]
    roots = tuple(
        Shape3DIR(SplitSideIR(producer, role)).translated(dx, dy, 0)
        for producer, dy in zip(producers, (-20, 20), strict=True)
        for role, dx in ((Keep.NEGATIVE, -15), (Keep.POSITIVE, 15))
    )
    model = ModelIR(roots)

    def verify(backend, h):
        measured = {body.name: body for body in backend.measure()}
        assert len(measured) == 4 and set(measured) == set(expected)
        for name, (x, y) in expected.items():
            body = measured[name]
            assert body.closed
            assert body.minimum == pytest.approx((x, y - 4, 0))
            assert body.maximum == pytest.approx((x + 10, y + 4, h))
            assert body.volume_mm3 == pytest.approx(80 * h)
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(expected)
        for identity, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        wire = [item.to_dict() for item in backend.last_commands]
        splits = [row["params"] for row in wire if row["command"] == "solid.split_body"]
        moves = [row["params"] for row in wire if row["command"] == "solid.move"]
        assert len(splits) == 2 and len(moves) == 4
        expected = {}
        for i, dy in enumerate((-20, 20)):
            negative, positive = moves[2 * i : 2 * i + 2]
            assert negative["translate"] == [-15, dy, 0]
            assert positive["translate"] == [15, dy, 0]
            assert positive["bodies"] == [splits[i]["body"]]
            (negative_body,) = negative["bodies"]
            (positive_body,) = positive["bodies"]
            expected[negative_body] = (-25, dy)
            expected[positive_body] = (15, dy)
        assert len(expected) == 4
        assert set(result.created_bodies) == set(expected)
        assert not any(row["command"] == "solid.remove" for row in wire)
        features = [
            (
                identity,
                native_query(backend, "timeline.inspect", {"feature": identity})[
                    "name"
                ],
            )
            for identity in result.created_features
        ]
        assert len(features) == len({identity for identity, _ in features})
        verify(backend, 6)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 6)
        edit = native_query(
            backend, "parameters.change", {"name": "height_mm", "expression": 9}
        )
        assert edit["errors"] == [], edit
        verify(backend, 9)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 9)
