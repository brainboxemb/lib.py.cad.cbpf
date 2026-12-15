"""Research oriented convex retention after editable plane rotation."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, SplitIR
from cbpf.shared.geometry import Plane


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
    stock = ShapeIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    if moved:
        shift = ParameterIR("stock_x_mm", LiteralIR(1), "mm")
        stock = ShapeIR(BodyMoveIR(stock, (shift, 0, 0)), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    model = ModelIR((witness, ShapeIR(SplitIR(stock, plane))))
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
        assert len(result.created_bodies) == 3
        (created,) = set(result.created_bodies) - {"Stock", "Sentinel"}
        kept, discarded = ("Stock", created) if side > 0 else (created, "Stock")
        partition = result.created_features[-1]
        partition_name = native_query(
            backend, "timeline.inspect", {"feature": partition}
        )["name"]
        response = native_query(
            backend, "solid.remove", {"bodies": [discarded], "name": "RetainSide"}
        )
        removal = response["feature"]
        assert type(removal) is int and removal != partition
        assert response["removed_bodies"] == [discarded]
        assert not response["created_bodies"]
        assert not response["changed_bodies"]
        removal_name = native_query(backend, "timeline.inspect", {"feature": removal})[
            "name"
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


@pytest.mark.parametrize("side", [-1, 1])
@pytest.mark.parametrize("moved", [False, True])
def test_retain_convex_side_in_shared_definition(
    side, moved, native_case, native_session, native_query
):
    """Given: A partitioned component and a root with the same authored label.
    When: Retain and optionally move a side before linking and placing occurrences.
    Then: Preserve the shared material, occurrence poses and unrelated root.
    """
    output, command = native_case(f"split_linked_keep_{side}_{moved}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(7), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    part = ComponentIR("Part", (ShapeIR(SplitIR(stock, plane)),))
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Stock")
    model = ModelIR((witness, part))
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
        assert positive != "Stock" and positive in definition.bodies
        (negative,) = set(definition.bodies) - {positive}
        kept, discarded = (positive, negative) if side > 0 else (negative, positive)
        partition = result.created_features[-1]
        partition_name = native_query(
            backend, "timeline.inspect", {"feature": partition}
        )["name"]
        active = native_query(backend, "component.activate", {"component": component})
        assert active["active"] == component
        response = native_query(
            backend, "solid.remove", {"bodies": [discarded], "name": "RetainSide"}
        )
        removal = response["feature"]
        assert type(removal) is int and removal != partition
        assert response["removed_bodies"] == [discarded]
        assert not response["created_bodies"]
        assert not response["changed_bodies"]
        removal_name = native_query(backend, "timeline.inspect", {"feature": removal})[
            "name"
        ]
        features = [(partition, partition_name), (removal, removal_name)]
        if moved:
            native_query(
                backend,
                "parameters.add",
                {"name": "move_y_mm", "expression": 15, "unit": "mm"},
            )
            reply = native_query(
                backend,
                "solid.move",
                {"bodies": [kept], "translate": [0, "move_y_mm", 0]},
            )
            assert reply["changed_bodies"] == [kept]
            assert not reply["created_bodies"] and not reply["removed_bodies"]
            identity = reply["feature"]
            assert type(identity) is int and identity not in {partition, removal}
            name = native_query(backend, "timeline.inspect", {"feature": identity})[
                "name"
            ]
            features.append((identity, name))
        active = native_query(backend, "component.activate", {"component": 0})
        assert active["active"] == 0
        native_query(
            backend,
            "parameters.add",
            {"name": "pose_mm", "expression": values["pose_mm"], "unit": "mm"},
        )
        copy = native_query(backend, "occurrence.copy", {"occurrence": source_id})
        assert copy["component"] == component
        linked_id = copy["occurrence"]
        for occurrence, matrix in (
            (
                source_id,
                [[0, -1, 0, "pose_mm"], [1, 0, 0, 10], [0, 0, 1, 0], [0, 0, 0, 1]],
            ),
            (
                linked_id,
                [[0, 1, 0, 200], [-1, 0, 0, 20], [0, 0, 1, 0], [0, 0, 0, 1]],
            ),
        ):
            placement = native_query(
                backend,
                "occurrence.move",
                {
                    "occurrence": occurrence,
                    "capture": True,
                    "move_grounded": True,
                    "matrix": matrix,
                    "space": "local",
                },
            )
            assert (
                placement["occurrence"] == occurrence and placement["pending"] is False
            )
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        if moved:
            assert len(features) == 3
        else:
            assert len(features) == 2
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


@pytest.mark.parametrize("both", [False, True])
def test_move_exact_oriented_convex_sides(
    both, native_case, native_session, native_query
):
    """Given: A convex partition with two stable oriented sides.
    When: Move the positive side and optionally its independent sibling.
    Then: Preserve the distinct side bindings across plane reversal and reopening.
    """
    output, command = native_case(f"split_oriented_move_{both}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    stock = ShapeIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    model = ModelIR((witness, ShapeIR(SplitIR(stock, plane))))
    values = {"height_mm": 6, "section_mm": 2, "angle_deg": 0, "positive_y_mm": 15}
    if both:
        values["negative_y_mm"] = -20

    def verify(backend):
        h, x, angle = (values[key] for key in ("height_mm", "section_mm", "angle_deg"))
        positive, negative = ((x, 10), (-10, x)) if angle == 0 else ((-10, x), (x, 10))
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", created, "Sentinel"}
        for identity, bounds, dy in (
            ("Stock", positive, values["positive_y_mm"]),
            (created, negative, values.get("negative_y_mm", 0)),
        ):
            lo, hi = bounds
            body = measured[identity]
            assert body.closed
            assert body.minimum == pytest.approx((lo, dy - 4, 0), abs=1e-5)
            assert body.maximum == pytest.approx((hi, dy + 4, h), abs=1e-5)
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
        (created,) = set(result.created_bodies) - {"Stock", "Sentinel"}
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        for identity, key in (("Stock", "positive_y_mm"), (created, "negative_y_mm")):
            if key not in values:
                continue
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": "mm"},
            )
            response = native_query(
                backend,
                "solid.move",
                {"bodies": [identity], "translate": [0, key, 0]},
            )
            feature = response["feature"]
            assert type(feature) is int and feature not in {
                item[0] for item in features
            }
            assert response["changed_bodies"] == [identity]
            assert not response["created_bodies"] and not response["removed_bodies"]
            name = native_query(backend, "timeline.inspect", {"feature": feature})[
                "name"
            ]
            features.append((feature, name))
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [
            ("section_mm", -3),
            ("height_mm", 9),
            ("angle_deg", 180),
            ("positive_y_mm", 25),
            ("section_mm", 4),
            ("angle_deg", 0),
        ]
        if both:
            edits.extend((("negative_y_mm", -12), ("negative_y_mm", -30)))
        for key, value in edits:
            reply = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert reply["errors"] == [], reply
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("side", [-1, 1])
@pytest.mark.parametrize("initial", [0, 15])
def test_move_retained_convex_side(
    side, initial, native_case, native_session, native_query
):
    """Given: A Box partition and exact removal of the opposite oriented side.
    When: Move the surviving side and edit the plane, stock and move distance.
    Then: Preserve the intended retained material and all managed feature IDs.
    """
    output, command = native_case(f"split_retained_move_{side}_{initial}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    shift = ParameterIR("stock_x_mm", LiteralIR(1), "mm")
    stock = ShapeIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    stock = ShapeIR(BodyMoveIR(stock, (shift, 0, 0)), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    model = ModelIR((witness, ShapeIR(SplitIR(stock, plane))))
    values = {
        "height_mm": 6,
        "section_mm": 2,
        "angle_deg": 0,
        "stock_x_mm": 1,
        "move_y_mm": initial,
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
        assert body.minimum == pytest.approx((lo, dy - 4, 0), abs=1e-5)
        assert body.maximum == pytest.approx((hi, dy + 4, h), abs=1e-5)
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
        (created,) = set(result.created_bodies) - {"Stock", "Sentinel"}
        kept, discarded = ("Stock", created) if side > 0 else (created, "Stock")
        partition = result.created_features[-1]
        remove = native_query(backend, "solid.remove", {"bodies": [discarded]})
        assert remove["removed_bodies"] == [discarded]
        assert not remove["created_bodies"] and not remove["changed_bodies"]
        native_query(
            backend,
            "parameters.add",
            {"name": "move_y_mm", "expression": initial, "unit": "mm"},
        )
        move = native_query(
            backend,
            "solid.move",
            {"bodies": [kept], "translate": [0, "move_y_mm", 0]},
        )
        assert move["changed_bodies"] == [kept]
        assert not move["created_bodies"] and not move["removed_bodies"]
        feature_ids = (partition, remove["feature"], move["feature"])
        assert all(type(identity) is int for identity in feature_ids)
        assert len(set(feature_ids)) == 3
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


@pytest.mark.parametrize("side", [-1, 1])
def test_cut_exact_oriented_convex_side(
    side, native_case, native_session, native_query
):
    """Given: A complete Box partition and an independent cutting tool.
    When: Cut one exact oriented side and edit stock, plane and cutter.
    Then: Preserve the sibling, consumed tool, exact material and feature history.
    """
    output, command = native_case(f"split_oriented_cut_{side}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    tool_x = ParameterIR("tool_x_mm", LiteralIR(6 * side), "mm")
    stock = ShapeIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    tool = ShapeIR(BoxIR(4, 2, 12), anchor="bottom", name="Cutter")
    tool = ShapeIR(BodyMoveIR(tool, (tool_x, 0, 0)), name="Cutter")
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    model = ModelIR((witness, ShapeIR(SplitIR(stock, plane)), tool))
    values = {"height_mm": 6, "section_mm": 2, "angle_deg": 0, "tool_x_mm": 6 * side}

    def verify(backend):
        h, x, angle, tx = (
            values[key] for key in ("height_mm", "section_mm", "angle_deg", "tool_x_mm")
        )
        positive, negative = ((x, 10), (-10, x)) if angle == 0 else ((-10, x), (x, 10))
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", created, "Sentinel"}
        for identity, bounds in (("Stock", positive), (created, negative)):
            lo, hi = bounds
            removed = 0
            if identity == selected:
                overlap = max(0, min(hi, tx + 2) - max(lo, tx - 2))
                removed = 2 * h * overlap
            body = measured[identity]
            assert body.closed
            assert body.minimum == pytest.approx((lo, -4, 0), abs=1e-5)
            assert body.maximum == pytest.approx((hi, 4, h), abs=1e-5)
            assert body.volume_mm3 == pytest.approx((hi - lo) * 8 * h - removed)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (created,) = set(result.created_bodies) - {"Stock", "Cutter", "Sentinel"}
        selected = "Stock" if side > 0 else created
        reply = native_query(
            backend,
            "solid.combine",
            {
                "operation": "cut",
                "target": selected,
                "tools": ["Cutter"],
                "keep_tools": False,
            },
        )
        assert reply["removed_bodies"] == ["Cutter"]
        assert reply["changed_bodies"] == [selected]
        assert not reply["created_bodies"]
        cut = reply["feature"]
        assert type(cut) is int and cut not in result.created_features
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in (*result.created_features, cut)
        ]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("section_mm", -3),
            ("height_mm", 9),
            ("angle_deg", 180),
            ("tool_x_mm", -6 * side),
            ("section_mm", 4),
            ("angle_deg", 0),
            ("tool_x_mm", 6 * side),
            ("height_mm", 6),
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


@pytest.mark.parametrize("side", [-1, 1])
def test_scale_exact_oriented_convex_side(
    side, native_case, native_session, native_query
):
    """Given: A complete Box partition and an unrelated witness.
    When: Scale just one oriented side about a fixed owner-local point.
    Then: Preserve the sibling, exact affine material and managed history.
    """
    output, command = native_case(f"split_oriented_scale_{side}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    stock = ShapeIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    model = ModelIR((witness, ShapeIR(SplitIR(stock, plane))))
    values = {"height_mm": 6, "section_mm": 2, "angle_deg": 0, "factor_n": 1.5}
    pivot_x = 1

    def verify(backend):
        h, x, angle, factor = (
            values[key] for key in ("height_mm", "section_mm", "angle_deg", "factor_n")
        )
        positive, negative = ((x, 10), (-10, x)) if angle == 0 else ((-10, x), (x, 10))
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", created, "Sentinel"}
        for identity, (lo, hi) in (("Stock", positive), (created, negative)):
            stretch = factor if identity == selected else 1
            xmin = pivot_x + stretch * (lo - pivot_x)
            xmax = pivot_x + stretch * (hi - pivot_x)
            body = measured[identity]
            assert body.closed
            assert body.minimum == pytest.approx((xmin, -4, 0), abs=1e-5)
            assert body.maximum == pytest.approx((xmax, 4, h), abs=1e-5)
            assert body.volume_mm3 == pytest.approx((hi - lo) * 8 * h * stretch)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        for identity, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (created,) = set(result.created_bodies) - {"Stock", "Sentinel"}
        selected = "Stock" if side > 0 else created
        native_query(
            backend,
            "parameters.add",
            {"name": "factor_n", "expression": 1.5, "unit": ""},
        )
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": [selected],
                "origin": [pivot_x, 0, 0],
                "factors": ["factor_n", 1, 1],
            },
        )
        assert reply["changed_bodies"] == [selected]
        assert not reply["created_bodies"] and not reply["removed_bodies"]
        scale = reply["feature"]
        assert type(scale) is int and scale not in result.created_features
        features = [
            (
                identity,
                native_query(backend, "timeline.inspect", {"feature": identity})[
                    "name"
                ],
            )
            for identity in (*result.created_features, scale)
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
            {"name": "factor_n", "expression": 0},
        )
        assert any(
            error["feature"] == dict(features)[scale]
            and "scale factors must be positive" in error["error"]
            for error in failed["errors"]
        ), failed
        for key, value in (
            ("factor_n", 1.5),
            ("section_mm", -3),
            ("height_mm", 9),
            ("angle_deg", 180),
            ("factor_n", 0.75),
            ("section_mm", 4),
            ("factor_n", 1),
            ("angle_deg", 0),
            ("factor_n", 2),
            ("height_mm", 6),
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


@pytest.mark.parametrize("reverse", [False, True])
def test_move_both_sides_in_shared_definition(
    reverse, native_case, native_session, native_query
):
    """Given: A two-sided partition in a reusable component definition.
    When: Move both sides in either order, link and place two occurrences.
    Then: Preserve the distinct roles and shared geometry through saved edits.
    """
    output, command = native_case(f"split_linked_both_{reverse}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(7), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    part = ComponentIR("Part", (ShapeIR(SplitIR(stock, plane)),))
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Stock")
    model = ModelIR((witness, part))
    values = {
        "height_mm": 6,
        "section_mm": 7,
        "angle_deg": 0,
        "pose_mm": 100,
        "positive_y_mm": 15,
        "negative_y_mm": -20,
    }

    def verify(backend):
        h, x, angle, pose = (
            values[key] for key in ("height_mm", "section_mm", "angle_deg", "pose_mm")
        )
        positive, negative = ((x, 20), (0, x)) if angle == 0 else ((0, x), (x, 20))
        expected = [((49, -1, 0), (51, 1, 2), 8)]
        for (lo, hi), key in (
            (positive, "positive_y_mm"),
            (negative, "negative_y_mm"),
        ):
            dy = values[key]
            volume = 8 * (hi - lo) * h
            expected.extend(
                (
                    ((pose - dy - 4, 10 + lo, 0), (pose - dy + 4, 10 + hi, h), volume),
                    ((196 + dy, 20 - hi, 0), (204 + dy, 20 - lo, h), volume),
                )
            )
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (minimum, maximum, volume) in zip(
            measured, sorted(expected), strict=True
        ):
            assert body.closed
            assert body.minimum == pytest.approx(minimum, abs=1e-5)
            assert body.maximum == pytest.approx(maximum, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, component}
        assert nodes[0]["bodies"] == ["Stock"]
        assert set(nodes[component]["bodies"]) == {positive_body, negative_body}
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
        positive_body = split["body"]
        assert positive_body != "Stock" and positive_body in definition.bodies
        (negative_body,) = set(definition.bodies) - {positive_body}
        partition = result.created_features[-1]
        features = [
            (
                partition,
                native_query(backend, "timeline.inspect", {"feature": partition})[
                    "name"
                ],
            )
        ]
        assert (
            native_query(backend, "component.activate", {"component": component})[
                "active"
            ]
            == component
        )
        moves = [
            (positive_body, "positive_y_mm"),
            (negative_body, "negative_y_mm"),
        ]
        if reverse:
            moves.reverse()
        for body, key in moves:
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": "mm"},
            )
            reply = native_query(
                backend, "solid.move", {"bodies": [body], "translate": [0, key, 0]}
            )
            assert reply["changed_bodies"] == [body]
            assert not reply["created_bodies"] and not reply["removed_bodies"]
            feature = reply["feature"]
            assert type(feature) is int and feature not in dict(features)
            features.append(
                (
                    feature,
                    native_query(backend, "timeline.inspect", {"feature": feature})[
                        "name"
                    ],
                )
            )
        assert (
            native_query(backend, "component.activate", {"component": 0})["active"] == 0
        )
        native_query(
            backend,
            "parameters.add",
            {"name": "pose_mm", "expression": values["pose_mm"], "unit": "mm"},
        )
        copy = native_query(backend, "occurrence.copy", {"occurrence": source_id})
        assert copy["component"] == component
        linked_id = copy["occurrence"]
        for occurrence, matrix in (
            (
                source_id,
                [[0, -1, 0, "pose_mm"], [1, 0, 0, 10], [0, 0, 1, 0], [0, 0, 0, 1]],
            ),
            (
                linked_id,
                [[0, 1, 0, 200], [-1, 0, 0, 20], [0, 0, 1, 0], [0, 0, 0, 1]],
            ),
        ):
            reply = native_query(
                backend,
                "occurrence.move",
                {
                    "occurrence": occurrence,
                    "capture": True,
                    "move_grounded": True,
                    "matrix": matrix,
                    "space": "local",
                },
            )
            assert reply["occurrence"] == occurrence and reply["pending"] is False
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
            error["feature"] == dict(features)[partition]
            and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        for key, value in (
            ("section_mm", 7),
            ("section_mm", 13),
            ("height_mm", 9),
            ("angle_deg", 180),
            ("positive_y_mm", 25),
            ("negative_y_mm", -12),
            ("pose_mm", 110),
            ("section_mm", 2),
            ("angle_deg", 0),
            ("height_mm", 6),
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


@pytest.mark.parametrize("reverse", [False, True])
def test_scale_and_move_both_sides_in_shared_definition(
    reverse, native_case, native_session, native_query
):
    """Given: A two-sided partition in a reusable component definition.
    When: Scale then move both sides, link and place two occurrences.
    Then: Preserve the distinct roles and shared geometry through saved edits.
    """
    output, command = native_case(f"split_linked_scale_both_{reverse}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(7), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    part = ComponentIR("Part", (ShapeIR(SplitIR(stock, plane)),))
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Stock")
    model = ModelIR((witness, part))
    values = {
        "height_mm": 6,
        "section_mm": 7,
        "angle_deg": 0,
        "pose_mm": 100,
        "positive_y_mm": 15,
        "negative_y_mm": -20,
        "positive_factor": 1,
        "negative_factor": 0.75,
    }

    def verify(backend):
        h, x, angle, pose = (
            values[key] for key in ("height_mm", "section_mm", "angle_deg", "pose_mm")
        )
        positive, negative = ((x, 20), (0, x)) if angle == 0 else ((0, x), (x, 20))
        expected = [((49, -1, 0), (51, 1, 2), 8)]
        for (lo, hi), key in (
            (positive, "positive_y_mm"),
            (negative, "negative_y_mm"),
        ):
            dy = values[key]
            factor = values[key.replace("_y_mm", "_factor")]
            lo, hi = 1 + factor * (lo - 1), 1 + factor * (hi - 1)
            volume = 8 * (hi - lo) * h
            expected.extend(
                (
                    ((pose - dy - 4, 10 + lo, 0), (pose - dy + 4, 10 + hi, h), volume),
                    ((196 + dy, 20 - hi, 0), (204 + dy, 20 - lo, h), volume),
                )
            )
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (minimum, maximum, volume) in zip(
            measured, sorted(expected), strict=True
        ):
            assert body.closed
            assert body.minimum == pytest.approx(minimum, abs=1e-5)
            assert body.maximum == pytest.approx(maximum, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, component}
        assert nodes[0]["bodies"] == ["Stock"]
        assert set(nodes[component]["bodies"]) == {positive_body, negative_body}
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
        positive_body = split["body"]
        assert positive_body != "Stock" and positive_body in definition.bodies
        (negative_body,) = set(definition.bodies) - {positive_body}
        partition = result.created_features[-1]
        features = [
            (
                partition,
                native_query(backend, "timeline.inspect", {"feature": partition})[
                    "name"
                ],
            )
        ]
        assert (
            native_query(backend, "component.activate", {"component": component})[
                "active"
            ]
            == component
        )
        moves = [
            (positive_body, "positive_y_mm"),
            (negative_body, "negative_y_mm"),
        ]
        if reverse:
            moves.reverse()
        for body, key in moves:
            factor_key = key.replace("_y_mm", "_factor")
            native_query(
                backend,
                "parameters.add",
                {"name": factor_key, "expression": values[factor_key], "unit": ""},
            )
            scaled = native_query(
                backend,
                "solid.scale",
                {
                    "bodies": [body],
                    "origin": [1, 0, 0],
                    "factors": [factor_key, 1, 1],
                },
            )
            assert scaled["changed_bodies"] == [body] or (
                values[factor_key] == 1 and not scaled["changed_bodies"]
            )
            assert not scaled["created_bodies"] and not scaled["removed_bodies"]
            feature = scaled["feature"]
            assert type(feature) is int and feature not in dict(features)
            features.append(
                (
                    feature,
                    native_query(backend, "timeline.inspect", {"feature": feature})[
                        "name"
                    ],
                )
            )
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": "mm"},
            )
            reply = native_query(
                backend, "solid.move", {"bodies": [body], "translate": [0, key, 0]}
            )
            assert reply["changed_bodies"] == [body]
            assert not reply["created_bodies"] and not reply["removed_bodies"]
            feature = reply["feature"]
            assert type(feature) is int and feature not in dict(features)
            features.append(
                (
                    feature,
                    native_query(backend, "timeline.inspect", {"feature": feature})[
                        "name"
                    ],
                )
            )
        assert (
            native_query(backend, "component.activate", {"component": 0})["active"] == 0
        )
        native_query(
            backend,
            "parameters.add",
            {"name": "pose_mm", "expression": values["pose_mm"], "unit": "mm"},
        )
        copy = native_query(backend, "occurrence.copy", {"occurrence": source_id})
        assert copy["component"] == component
        linked_id = copy["occurrence"]
        for occurrence, matrix in (
            (
                source_id,
                [[0, -1, 0, "pose_mm"], [1, 0, 0, 10], [0, 0, 1, 0], [0, 0, 0, 1]],
            ),
            (
                linked_id,
                [[0, 1, 0, 200], [-1, 0, 0, 20], [0, 0, 1, 0], [0, 0, 0, 1]],
            ),
        ):
            reply = native_query(
                backend,
                "occurrence.move",
                {
                    "occurrence": occurrence,
                    "capture": True,
                    "move_grounded": True,
                    "matrix": matrix,
                    "space": "local",
                },
            )
            assert reply["occurrence"] == occurrence and reply["pending"] is False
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
            error["feature"] == dict(features)[partition]
            and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        for key, value in (
            ("section_mm", 7),
            ("section_mm", 13),
            ("height_mm", 9),
            ("angle_deg", 180),
            ("positive_factor", 1.5),
            ("negative_factor", 2),
            ("positive_y_mm", 25),
            ("negative_y_mm", -12),
            ("pose_mm", 110),
            ("section_mm", 2),
            ("angle_deg", 0),
            ("positive_factor", 0.5),
            ("negative_factor", 1),
            ("height_mm", 6),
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


@pytest.mark.parametrize("before", [-1, 1])
def test_ordered_noncommuting_side_transforms(
    before, native_case, native_session, native_query
):
    """Given: Two oriented sides with independent scale and move expressions.
    When: Apply opposite orders of noncommuting transforms to the sides.
    Then: Preserve the affine operation order, both roles and editable history.
    """
    output, command = native_case(f"split_side_transform_order_{before}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(0), "deg")
    stock = ShapeIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    model = ModelIR((witness, ShapeIR(SplitIR(stock, plane))))
    values = {
        "height_mm": 6,
        "section_mm": 2,
        "angle_deg": 0,
        "positive_factor": 1.5,
        "negative_factor": 0.75,
        "positive_x_mm": 5,
        "negative_x_mm": -7,
    }
    names = {1: "positive", -1: "negative"}

    def verify(backend):
        h, x, angle_value = (
            values[key] for key in ("height_mm", "section_mm", "angle_deg")
        )
        sign = 1 if angle_value == 0 else -1
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Sentinel", *role_bodies.values()}
        for side, identity in role_bodies.items():
            lo, hi = (x, 10) if side * sign > 0 else (-10, x)
            factor = values[f"{names[side]}_factor"]
            dx = values[f"{names[side]}_x_mm"]
            delta = factor * dx if side == before else dx
            xmin = 1 + factor * (lo - 1) + delta
            xmax = 1 + factor * (hi - 1) + delta
            body = measured[identity]
            assert body.closed
            assert body.minimum == pytest.approx((xmin, -4, 0), abs=1e-5)
            assert body.maximum == pytest.approx((xmax, 4, h), abs=1e-5)
            assert body.volume_mm3 == pytest.approx(8 * h * (hi - lo) * factor)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        for identity, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (negative,) = set(result.created_bodies) - {"Stock", "Sentinel"}
        role_bodies = {1: "Stock", -1: negative}
        features = [
            (
                identity,
                native_query(backend, "timeline.inspect", {"feature": identity})[
                    "name"
                ],
            )
            for identity in result.created_features
        ]
        for side in (before, -before):
            body = role_bodies[side]
            factor = f"{names[side]}_factor"
            distance = f"{names[side]}_x_mm"
            for key, unit in ((factor, ""), (distance, "mm")):
                native_query(
                    backend,
                    "parameters.add",
                    {"name": key, "expression": values[key], "unit": unit},
                )
            move = ("solid.move", {"bodies": [body], "translate": [distance, 0, 0]})
            scale = (
                "solid.scale",
                {"bodies": [body], "origin": [1, 0, 0], "factors": [factor, 1, 1]},
            )
            for name, params in ((move, scale) if side == before else (scale, move)):
                reply = native_query(backend, name, params)
                assert reply["changed_bodies"] == [body]
                assert not reply["created_bodies"] and not reply["removed_bodies"]
                feature = reply["feature"]
                assert type(feature) is int and feature not in dict(features)
                features.append(
                    (
                        feature,
                        native_query(backend, "timeline.inspect", {"feature": feature})[
                            "name"
                        ],
                    )
                )
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("positive_factor", 0.5),
            ("negative_x_mm", -12),
            ("section_mm", -3),
            ("height_mm", 9),
            ("angle_deg", 180),
            ("negative_factor", 2),
            ("positive_x_mm", 0),
            ("positive_factor", 1),
            ("angle_deg", 0),
            ("height_mm", 6),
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
