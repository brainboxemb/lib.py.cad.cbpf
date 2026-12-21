"""Research oriented convex retention after editable plane rotation."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Move3DIR, SplitIR
from cbpf.shared.geometry import Keep, Plane


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-RETENTION-REPLAY", id="TEST-KEEP-REPLAY")
@pytest.mark.parametrize("side", [-1, 1])
@pytest.mark.parametrize("moved", [False, True])
def test_retain_oriented_convex_side(
    side, moved, native_case, native_session, native_query
):
    """Given: A convex box partitioned by a parameterized angled plane.
    When: Remove the opposite side and edit the plane past a normal reversal.
    Then: Retain the intended oriented side and recover an invalid plane edit.
    """
    output, command = native_case(f"split_oriented_keep_{side}_{moved}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(30), "deg")
    stock = Shape3DIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    if moved:
        shift = ParameterIR("stock_x_mm", LiteralIR(1), "mm")
        stock = Shape3DIR(Move3DIR(stock, (shift, 0, 0)), name="Stock")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(
        Plane.YZ, moves=((section, 0, 0),), rotations=((0, 0, angle),)
    )
    keep = Keep.POSITIVE if side > 0 else Keep.NEGATIVE
    model = ModelIR((witness, Shape3DIR(SplitIR(stock, plane, keep))))
    values = {"height_mm": 6, "section_mm": 2, "angle_deg": 30}
    if moved:
        values["stock_x_mm"] = 1

    def expected(side):
        theta = math.radians(values["angle_deg"])
        nx, ny = math.cos(theta), math.sin(theta)
        x, h = values["section_mm"], values["height_mm"]
        dx = values.get("stock_x_mm", 0)
        corners = [(a + dx, b) for a, b in ((-10, -4), (10, -4), (10, 4), (-10, 4))]
        polygon = []
        for a, b in zip(corners, corners[1:] + corners[:1], strict=True):
            da = side * (nx * (a[0] - x) + ny * a[1])
            db = side * (nx * (b[0] - x) + ny * b[1])
            if da >= 0:
                polygon.append(a)
            if (da < 0 < db) or (db < 0 < da):
                fraction = da / (da - db)
                polygon.append(
                    tuple(u + fraction * (v - u) for u, v in zip(a, b, strict=True))
                )
        assert len(polygon) >= 3
        area = (
            abs(
                sum(
                    a[0] * b[1] - a[1] * b[0]
                    for a, b in zip(polygon, polygon[1:] + polygon[:1], strict=True)
                )
            )
            / 2
        )
        xs, ys = zip(*polygon, strict=True)
        return (min(xs), min(ys), 0), (max(xs), max(ys), h), area * h

    def verify(backend):
        measured = {body.name: body for body in backend.measure()}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        witness_body = measured.pop("Sentinel")
        assert witness_body.closed and witness_body.volume_mm3 == pytest.approx(8)
        assert witness_body.minimum == pytest.approx((49, -1, 0))
        assert witness_body.maximum == pytest.approx((51, 1, 2))
        assert set(measured) == {kept}
        body = measured[kept]
        lo, hi, volume = expected(side)
        assert body.closed
        assert body.minimum == pytest.approx(lo, abs=1e-5)
        assert body.maximum == pytest.approx(hi, abs=1e-5)
        assert body.volume_mm3 == pytest.approx(volume, rel=1e-6)
        for identity, name in ((partition, partition_name), (removal, removal_name)):
            row = native_query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert len(result.created_bodies) == 2
        (kept,) = set(result.created_bodies) - {"Sentinel"}
        assert (kept == "Stock") is (side > 0)
        partition, removal = result.created_features[-2:]
        partition_name = native_query(
            backend, "timeline.inspect", {"feature": partition}
        )["name"]
        removal_name = native_query(backend, "timeline.inspect", {"feature": removal})[
            "name"
        ]
        wire = [item.to_dict() for item in backend.last_commands]
        (split,) = [row for row in wire if row["command"] == "solid.split_body"]
        (remove,) = [row for row in wire if row["command"] == "solid.remove"]
        assert split["params"]["body"] == "Stock"
        (discarded,) = remove["params"]["bodies"]
        assert discarded != kept
        assert (discarded == "Stock") is (side < 0)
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
            error["feature"] == partition_name and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        edits = [
            ("section_mm", 2),
            ("angle_deg", 60),
            ("section_mm", -1),
            ("height_mm", 9),
            ("angle_deg", -45),
            ("angle_deg", 90),
            ("angle_deg", 135),
            ("angle_deg", 180),
            ("angle_deg", 225),
            ("angle_deg", 270),
            ("section_mm", 2),
            ("height_mm", 6),
            ("angle_deg", 30),
        ]
        if moved:
            edits.extend((("stock_x_mm", -3), ("stock_x_mm", 4), ("stock_x_mm", 1)))
        for key, value in edits:
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-RETENTION-REPLAY", id="TEST-KEEP-LINKED")
@pytest.mark.parametrize("side", [-1, 1])
@pytest.mark.parametrize("moved", [False, True])
def test_retain_convex_side_in_shared_definition(
    side, moved, native_case, native_session, native_query
):
    """Given: A partitioned component and a root with the same authored label.
    When: Retain and optionally move a side before placing two occurrences.
    Then: Preserve the shared material, occurrence poses and unrelated root.
    """
    output, command = native_case(f"split_linked_keep_{side}_{moved}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(7), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    stock = Shape3DIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    plane = ConstructionPlaneIR(
        Plane.YZ, moves=((section, 0, 0),), rotations=((0, 0, angle),)
    )
    keep = Keep.POSITIVE if side > 0 else Keep.NEGATIVE
    retained = Shape3DIR(SplitIR(stock, plane, keep))
    if moved:
        distance = ParameterIR("move_y_mm", LiteralIR(15), "mm")
        retained = retained.translated(0, distance, 0)
    part = ComponentIR("Part", (retained,))
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Stock")
    pose = ParameterIR("pose_mm", LiteralIR(100), "mm")
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    model = ModelIR(
        (
            witness,
            part,
            PlacementIR(part, "at", (pose, 10, 0), (0, 0, 90)),
            linked,
            PlacementIR(linked, "at", (200, 20, 0), (0, 0, -90)),
        )
    )
    values = {"height_mm": 6, "section_mm": 7, "angle_deg": 0, "pose_mm": 100}

    if moved:
        values["move_y_mm"] = 15

    def verify(backend):
        h, x, angle, pose = (
            values[key] for key in ("height_mm", "section_mm", "angle_deg", "pose_mm")
        )
        sign = 1 if angle == 0 else -1
        lo, hi = (0, x) if side * sign < 0 else (x, 20)
        volume = 8 * (hi - lo) * h
        dy = values.get("move_y_mm", 0)
        expected = [
            ((49, -1, 0), (51, 1, 2), 8),
            ((pose - dy - 4, 10 + lo, 0), (pose - dy + 4, 10 + hi, h), volume),
            ((196 + dy, 20 - hi, 0), (204 + dy, 20 - lo, h), volume),
        ]
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (minimum, maximum, expected_volume) in zip(
            measured, sorted(expected), strict=True
        ):
            assert body.closed
            assert body.minimum == pytest.approx(minimum, abs=1e-5)
            assert body.maximum == pytest.approx(maximum, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(expected_volume)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, component}
        assert nodes[0]["bodies"] == ["Stock"]
        assert nodes[component]["bodies"] == [kept]
        occurrences = {row["id"]: row for row in nodes[component]["occurrences"]}
        assert set(occurrences) == {source_id, linked_id}
        assert occurrences[source_id]["transform"][3][:3] == pytest.approx(
            (pose, 10, 0)
        )
        assert occurrences[linked_id]["transform"][3][:3] == pytest.approx((200, 20, 0))
        for identity, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        component, source_id = definition.component, definition.occurrence
        (split,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.split_body"
        ]
        positive = split["body"]
        assert positive != "Stock"
        (kept,) = definition.bodies
        (linked_result,) = result.created_occurrences
        linked_id = linked_result.occurrence
        assert linked_result.component == component
        (remove,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.remove"
        ]
        (discarded,) = remove["bodies"]
        assert discarded != kept
        assert (positive == kept) is (side > 0)
        feature_ids = (
            result.created_features[-3:] if moved else result.created_features[-2:]
        )
        assert len(feature_ids) == (3 if moved else 2)
        assert len(set(feature_ids)) == len(feature_ids)
        partition = feature_ids[0]
        features = [
            (
                identity,
                native_query(backend, "timeline.inspect", {"feature": identity})[
                    "name"
                ],
            )
            for identity in feature_ids
        ]
        partition_name = dict(features)[partition]
        if moved:
            (move,) = [
                item.to_dict()["params"]
                for item in backend.last_commands
                if item.to_dict()["command"] == "solid.move"
            ]
            assert move == {"bodies": [kept], "translate": [0, "move_y_mm", 0]}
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
            {"name": "section_mm", "expression": 22},
        )
        assert any(
            error["feature"] == partition_name and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        edits = [
            ("section_mm", 13),
            ("height_mm", 9),
            ("pose_mm", 110),
            ("angle_deg", 180),
            ("section_mm", 2),
            ("height_mm", 6),
            ("angle_deg", 0),
            ("pose_mm", 100),
        ]
        if moved:
            edits.extend((("move_y_mm", -20), ("move_y_mm", 5)))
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


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-MOVE-REPLAY", id="TEST-KEEP-MOVE-REPLAY")
@pytest.mark.parametrize("side", [-1, 1])
def test_move_retained_convex_side(side, native_case, native_session, native_query):
    """Given: A Box partition and exact removal of the opposite oriented side.
    When: Move the surviving side and edit the plane, stock and move distance.
    Then: Preserve the intended retained material and all managed feature IDs.
    """
    output, command = native_case(f"split_retained_move_{side}")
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
    keep = Keep.POSITIVE if side > 0 else Keep.NEGATIVE
    retained = Shape3DIR(SplitIR(stock, plane, keep))
    distance = ParameterIR("move_y_mm", LiteralIR(15), "mm")
    model = ModelIR((witness, retained.translated(0, distance, 0).translated(3, 0, 1)))
    values = {
        "height_mm": 6,
        "section_mm": 2,
        "angle_deg": 0,
        "stock_x_mm": 1,
        "move_y_mm": 15,
    }

    def verify(backend):
        h, x, angle, dx, dy = (
            values[key]
            for key in (
                "height_mm",
                "section_mm",
                "angle_deg",
                "stock_x_mm",
                "move_y_mm",
            )
        )
        sign = 1 if angle == 0 else -1
        lo, hi = (x, dx + 10) if side * sign > 0 else (dx - 10, x)
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {kept, "Sentinel"}
        body = measured[kept]
        assert body.closed
        assert body.minimum == pytest.approx((lo + 3, dy - 4, 1), abs=1e-5)
        assert body.maximum == pytest.approx((hi + 3, dy + 4, h + 1), abs=1e-5)
        assert body.volume_mm3 == pytest.approx((hi - lo) * 8 * h)
        witness_body = measured["Sentinel"]
        assert witness_body.closed and witness_body.volume_mm3 == pytest.approx(8)
        assert witness_body.minimum == pytest.approx((49, -1, 0))
        assert witness_body.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (kept,) = set(result.created_bodies) - {"Sentinel"}
        assert (kept == "Stock") is (side > 0)
        partition, removal, first_move, second_move = result.created_features[-4:]
        feature_ids = (partition, removal, first_move, second_move)
        assert all(type(identity) is int for identity in feature_ids)
        assert len(set(feature_ids)) == 4
        wire = [item.to_dict() for item in backend.last_commands]
        (remove,) = [row for row in wire if row["command"] == "solid.remove"]
        (discarded,) = remove["params"]["bodies"]
        assert discarded != kept
        moves = [row["params"] for row in wire if row["command"] == "solid.move"]
        assert moves[-2:] == [
            {"bodies": [kept], "translate": [0, "move_y_mm", 0]},
            {"bodies": [kept], "translate": [3, 0, 1]},
        ]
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
        partition_name = dict(features)[partition]
        assert any(
            error["feature"] == partition_name and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        for key, value in (
            ("section_mm", 2),
            ("section_mm", -3),
            ("height_mm", 9),
            ("angle_deg", 180),
            ("stock_x_mm", 3),
            ("move_y_mm", -20),
            ("move_y_mm", 0),
            ("section_mm", 4),
            ("angle_deg", 0),
            ("stock_x_mm", -2),
            ("height_mm", 6),
            ("move_y_mm", 15),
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
