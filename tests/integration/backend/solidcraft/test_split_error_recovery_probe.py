"""Research recovery after an edited split plane misses its body."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("outside", [-2, 22])
def test_split_reports_miss_and_recovers_saved_feature(
    outside, native_case, native_session, native_query
):
    """Given: A saved partition of 20 by 8 by 6 mm stock.
    When: An edit misses the stock and a subsequent edit intersects it.
    Then: Report the invalid split and recover the same managed feature.
    """
    output, command = native_case(f"split_error_recovery_{outside}")
    design = output / "model.sc"
    stock = ShapeIR(BoxIR(20, 8, 6), position=(10, 0, 0), anchor="bottom", name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    feature = None

    def verify(backend, x):
        measured = {body.name: body for body in backend.measure()}
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        left, right = sorted(measured.values(), key=lambda item: item.minimum)
        for body, lo, hi, volume in (
            (left, (0, -4, 0), (x, 4, 6), 48 * x),
            (right, (x, -4, 0), (20, 4, 6), 48 * (20 - x)),
        ):
            assert body.closed
            assert body.minimum == pytest.approx(lo)
            assert body.maximum == pytest.approx(hi)
            assert body.volume_mm3 == pytest.approx(volume)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Partition"
        )
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == {*measured, "Sentinel"}

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 7, "unit": "mm"},
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [1, 0, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        verify(backend, 7)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 7)
        failed = native_query(
            backend,
            "parameters.change",
            {"name": "split_mm", "expression": outside},
        )
        assert any(
            error["feature"] == "Partition" and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        # The invalid model is not a successful one-member split. Restore
        # a valid parameter on the original feature, without rebuilding.
        restored = native_query(
            backend,
            "parameters.change",
            {"name": "split_mm", "expression": 12},
        )
        assert restored["errors"] == [], restored
        verify(backend, 12)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 12)


def test_oblique_split_changes_partition_geometry(
    native_case, native_session, native_query
):
    """Given: A closed asymmetric box and a separate witness.
    When: Split with x+y=t and edit t and the stock height.
    Then: Preserve the analytic triangle/trapezoid partition and ownership.
    """
    output, command = native_case("split_oblique_partition")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    values = {"split_mm": 2, "height_mm": 6}
    feature = None

    def verify(backend):
        t, h = values["split_mm"], values["height_mm"]
        measured = {body.name: body for body in backend.measure()}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        left, right = sorted(measured.values(), key=lambda item: item.maximum[0])
        # Integrate max(0, t-y) over the stock's Y range.
        # For t < 4 the left piece is triangular; otherwise trapezoidal.
        area = (t + 4) ** 2 / 2 if t < 4 else 8 * t
        for body, lo, hi, volume in (
            (left, (0, -4, 0), (t + 4, min(t, 4), h), area * h),
            (right, (max(0, t - 4), -4, 0), (20, 4, h), (160 - area) * h),
        ):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume)
        assert left.volume_mm3 + right.volume_mm3 == pytest.approx(160 * h)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Partition"
        )
        return set(measured) | {"Sentinel"}

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 2, "unit": "mm"},
        )
        direction = 1 / math.sqrt(2)
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [direction, direction, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        before = {"Stock", "Sentinel"}
        after = verify(backend)
        assert set(reply.get("created_bodies", [])) == after - before
        assert set(reply.get("removed_bodies", [])) == before - after
        assert "Sentinel" not in reply.get("changed_bodies", [])
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("split_mm", 7),
            ("height_mm", 9),
            ("split_mm", 3),
            ("height_mm", 6),
            ("split_mm", 2),
        ):
            reply = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert reply["errors"] == [], reply
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("normal_sign", [-1, 1])
@pytest.mark.parametrize("side_sign", [-1, 1])
def test_split_piece_downstream_binding(
    normal_sign, side_sign, native_case, native_session, native_query
):
    """Given: A split with an oriented plane and a cut on one observed piece.
    When: Edit the plane position and source height, then reopen.
    Then: The cut remains on the intended half-space with exact material effects.
    """
    output, command = native_case(f"split_binding_{normal_sign}_{side_sign}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    values = {"split_mm": 7, "height_mm": 6}
    select_left = normal_sign * side_sign < 0
    cut_x = 1 if select_left else 17
    partition = cut = None
    selected_name = None

    def pieces(backend):
        measured = {body.name: body for body in backend.measure()}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        left, right = sorted(measured.values(), key=lambda item: item.maximum[0])
        return left, right

    def verify(backend):
        x, h = values["split_mm"], values["height_mm"]
        left, right = pieces(backend)
        selected = left if select_left else right
        assert selected.name == selected_name
        for body, lo, hi, area in (
            (left, (0, -4, 0), (x, 4, h), 8 * x),
            (right, (x, -4, 0), (20, 4, h), 8 * (20 - x)),
        ):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            removed_area = 2 if body.name == selected_name else 0
            assert body.volume_mm3 == pytest.approx((area - removed_area) * h)
        assert left.volume_mm3 + right.volume_mm3 == pytest.approx(158 * h)
        for feature, name in ((partition, "Partition"), (cut, "PieceCut")):
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == name
            )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 7, "unit": "mm"},
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [normal_sign, 0, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        partition = reply["feature"]
        assert type(partition) is int
        left, right = pieces(backend)
        assert left.volume_mm3 == pytest.approx(7 * 48)
        assert right.volume_mm3 == pytest.approx(13 * 48)
        # The pinned split evaluator retains the original name on the
        # positive half-space. Validate this with independent geometry and
        # exact creation effects, not response-list order or a name suffix.
        (created,) = reply["created_bodies"]
        assert created not in {"Stock", "Sentinel"}
        assert not reply.get("removed_bodies")
        positive, negative = (right, left) if normal_sign > 0 else (left, right)
        assert positive.name == "Stock"
        assert negative.name == created
        selected_name = "Stock" if side_sign > 0 else created
        reply = native_query(
            backend,
            "solid.box",
            {
                "length": 1,
                "width": 2,
                "height": 12,
                "corner": [cut_x, -1, -1],
                "operation": "cut",
                "targets": [selected_name],
                "name": "PieceCut",
            },
        )
        cut = reply["feature"]
        assert type(cut) is int and partition != cut
        assert reply["changed_bodies"] == [selected_name]
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("split_mm", 12),
            ("height_mm", 9),
            ("split_mm", 5),
            ("split_mm", 15),
            ("height_mm", 6),
            ("split_mm", 7),
        ):
            reply = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert reply["errors"] == [], reply
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


def test_split_concave_stock_changes_result_count(
    native_case, native_session, native_query
):
    """Given: U-shaped stock with an independent witness.
    When: Move the split plane across the bridge and back.
    Then: Preserve the full material partition as its body count changes.
    """
    output, command = native_case("split_concave_count")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(
        BoxIR(20, 12, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    values = {"split_mm": 8, "height_mm": 6}
    feature = None
    negative_name = None

    def verify(backend):
        x, h = values["split_mm"], values["height_mm"]
        measured = {body.name: body for body in backend.measure()}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        left, *right = sorted(measured.values(), key=lambda item: item.maximum[0])
        assert left.name != "Stock"
        if negative_name is not None:
            assert left.name == negative_name
        assert "Stock" in {body.name for body in right}
        expected_left = (12 * x if x < 5 else 8 * x + 20) * h
        assert left.closed
        assert left.minimum == pytest.approx((0, -6, 0))
        assert left.maximum == pytest.approx((x, 6, h))
        assert left.volume_mm3 == pytest.approx(expected_left)
        if x < 5:
            (whole,) = right
            assert whole.closed
            assert whole.minimum == pytest.approx((x, -6, 0))
            assert whole.maximum == pytest.approx((20, 6, h))
            assert whole.volume_mm3 == pytest.approx((180 - 12 * x) * h)
        else:
            lower, upper = sorted(right, key=lambda item: item.minimum[1])
            for body, ymin, ymax in ((lower, -6, -2), (upper, 2, 6)):
                assert body.closed
                assert body.minimum == pytest.approx((x, ymin, 0))
                assert body.maximum == pytest.approx((20, ymax, h))
                assert body.volume_mm3 == pytest.approx(4 * (20 - x) * h)
        assert sum(body.volume_mm3 for body in measured.values()) == pytest.approx(
            180 * h
        )
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Partition"
        )
        return left.name, set(measured)

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "solid.box",
            {
                "length": 16,
                "width": 4,
                "height": 12,
                "corner": [5, -2, -1],
                "operation": "cut",
                "targets": ["Stock"],
                "name": "Slot",
            },
        )
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 8, "unit": "mm"},
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [1, 0, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        negative_name, members = verify(backend)
        assert len(members) == 3
        assert set(reply["created_bodies"]) == members - {"Stock"}
        assert not reply.get("removed_bodies")
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("split_mm", 3),
            ("height_mm", 9),
            ("split_mm", 12),
            ("split_mm", 2),
            ("height_mm", 6),
            ("split_mm", 8),
        ):
            reply = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert reply["errors"] == [], reply
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("rotated_source", [False, True])
def test_split_linked_component_in_local_frame(
    rotated_source, native_case, native_session, native_query
):
    """Given: A stock definition with two differently placed occurrences.
    When: Submit a world plane describing an editable owner-local partition.
    Then: Both occurrences share the exact partition without changing placement.
    """
    output, command = native_case(f"split_component_local_{rotated_source}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    offset = ParameterIR("offset_mm", LiteralIR(100), "mm")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    part = ComponentIR("Part", (stock,))
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    first = (
        (PlacementIR(part, "at", (offset, 10, 0), (0, 0, 90)),)
        if rotated_source
        else ()
    )
    model = ModelIR(
        (
            witness,
            part,
            *first,
            linked,
            PlacementIR(linked, "at", (200, 20, 0), (0, 0, -90)),
        )
    )
    values = {"split_mm": 7, "height_mm": 6, "offset_mm": 100}
    component = source_id = linked_id = feature = None
    local_bodies = set()

    def verify(backend):
        x, h, offset_x = (values[key] for key in ("split_mm", "height_mm", "offset_mm"))
        expected = [((49, -1, 0), (51, 1, 2), 8)]
        for lo, hi in ((0, x), (x, 20)):
            volume = 8 * (hi - lo) * h
            if rotated_source:
                expected.append(
                    ((offset_x - 4, 10 + lo, 0), (offset_x + 4, 10 + hi, h), volume)
                )
            else:
                expected.append(((lo, -4, 0), (hi, 4, h), volume))
            expected.append(((196, 20 - hi, 0), (204, 20 - lo, h), volume))
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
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
        assert set(nodes) == {0, component}
        assert nodes[0]["bodies"] == ["Sentinel"]
        definition = nodes[component]
        assert definition["parent"] == 0
        assert set(definition["bodies"]) == local_bodies
        occurrences = {item["id"]: item for item in definition["occurrences"]}
        assert set(occurrences) == {source_id, linked_id}
        assert {item["id"] for item in nodes[0]["children"]} == set(occurrences)
        expected_source = (offset_x, 10, 0) if rotated_source else (0, 0, 0)
        assert occurrences[source_id]["transform"][3][:3] == pytest.approx(
            expected_source
        )
        assert occurrences[linked_id]["transform"][3][:3] == pytest.approx((200, 20, 0))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Partition"
        )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (copy,) = result.created_occurrences
        component, source_id = definition.component, definition.occurrence
        linked_id = copy.occurrence
        assert copy.component == component
        (body_name,) = definition.bodies
        native_query(backend, "component.activate", {"component": component})
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 7, "unit": "mm"},
        )
        # Explicit planes are world-space at the command boundary. The
        # first placement is +90 degrees about Z and translated (100,10,0).
        # Use the initial translation, not offset_mm, so the saved plane
        # remains local when the placement is edited later.
        plane = (
            {
                "normal": [0, 1, 0],
                "origin": [100, "split_mm + 10 mm", 0],
            }
            if rotated_source
            else {
                "normal": [1, 0, 0],
                "origin": {"x": "split_mm", "y": 0, "z": 0},
            }
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": body_name,
                "plane": plane,
                "name": "Partition",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        (created,) = reply["created_bodies"]
        assert created not in {body_name, "Sentinel"}
        assert not reply.get("removed_bodies")
        local_bodies = {body_name, created}
        native_query(backend, "component.activate", {"component": 0})
        verify(backend)
        backend.save(design)
    edits = [("split_mm", 13), ("height_mm", 9)]
    if rotated_source:
        edits.append(("offset_mm", 110))
    edits += [("split_mm", 2), ("height_mm", 6), ("split_mm", 7)]
    if rotated_source:
        edits.append(("offset_mm", 100))
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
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


def test_split_follows_shared_angled_plane(native_case, native_session, native_query):
    """Given: A rectangular stock and a construction plane with editable angle.
    When: Split with the observed plane identity and edit angle, offset and height.
    Then: Preserve oriented sides, analytic geometry and feature identities.
    """
    output, command = native_case("split_shared_angled_plane")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    values = {"height_mm": 6, "angle_deg": 30, "offset_mm": 2}
    rotated = plane = split = negative = None

    def expected(side):
        # Independent planar half-space clipping of the stock rectangle.
        # Extrusion through h gives the exact volume and world bounds.
        angle = math.radians(values["angle_deg"])
        nx, ny = math.cos(angle), math.sin(angle)
        d = values["offset_mm"]
        h = values["height_mm"]
        corners = [(-10, -4), (10, -4), (10, 4), (-10, 4)]
        polygon = []
        for a, b in zip(corners, corners[1:] + corners[:1], strict=True):
            da = side * (nx * a[0] + ny * a[1] - d)
            db = side * (nx * b[0] + ny * b[1] - d)
            if da >= 0:
                polygon.append(a)
            if (da < 0 < db) or (db < 0 < da):
                fraction = da / (da - db)
                polygon.append(
                    tuple(x + fraction * (y - x) for x, y in zip(a, b, strict=True))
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
        assert set(measured) == {"Stock", negative, "Sentinel"}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        witness_body = measured.pop("Sentinel")
        assert witness_body.closed and witness_body.volume_mm3 == pytest.approx(8)
        assert witness_body.minimum == pytest.approx((49, -1, 0))
        assert witness_body.maximum == pytest.approx((51, 1, 2))
        for name, side in (("Stock", 1), (negative, -1)):
            body = measured[name]
            lo, hi, volume = expected(side)
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume)
        assert sum(body.volume_mm3 for body in measured.values()) == pytest.approx(
            160 * values["height_mm"]
        )
        for identity, name in (
            (rotated, "AnglePlane"),
            (plane, "OffsetPlane"),
            (split, "Partition"),
        ):
            observed = native_query(backend, "timeline.inspect", {"feature": identity})
            assert observed["id"] == identity and observed["name"] == name

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        for key, unit in (("angle_deg", "deg"), ("offset_mm", "mm")):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": unit},
            )
        rotated = native_query(
            backend,
            "construct.plane.at_angle",
            {
                "name": "AnglePlane",
                "base": {
                    "origin": [0, 0, 0],
                    "x_dir": [0, 1, 0],
                    "y_dir": [0, 0, 1],
                },
                "axis": {"origin": [0, 0, 0], "dir": [0, 0, 1]},
                "angle": "angle_deg",
            },
        )["feature"]
        plane = native_query(
            backend,
            "construct.plane.offset",
            {"base": rotated, "offset": "offset_mm", "name": "OffsetPlane"},
        )["feature"]
        reply = native_query(
            backend,
            "solid.split_body",
            {"body": "Stock", "plane": plane, "name": "Partition"},
        )
        split = reply["feature"]
        assert all(type(identity) is int for identity in (rotated, plane, split))
        assert len({rotated, plane, split}) == 3
        (negative,) = reply["created_bodies"]
        assert negative not in {"Stock", "Sentinel"}
        assert not reply.get("removed_bodies")
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("angle_deg", 60),
            ("offset_mm", -1),
            ("height_mm", 9),
            ("angle_deg", -45),
            ("angle_deg", 90),
            ("angle_deg", 135),
            ("offset_mm", 2),
            ("height_mm", 6),
            ("angle_deg", 30),
        ):
            reply = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert reply["errors"] == [], reply
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("normal_sign", [-1, 1])
@pytest.mark.parametrize("keep_sign", [-1, 1])
def test_split_keep_one_convex_half_space(
    normal_sign, keep_sign, native_case, native_session, native_query
):
    """Given: A convex box with an oriented editable partition and a witness.
    When: Remove the opposite observed piece once and edit the saved plane.
    Then: Keep exactly the intended half-space without rebuilding the features.
    """
    output, command = native_case(f"split_keep_{normal_sign}_{keep_sign}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    values = {"split_mm": 7, "height_mm": 6}
    keep_left = normal_sign * keep_sign < 0

    def verify(backend):
        x, h = values["split_mm"], values["height_mm"]
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {kept, "Sentinel"}
        body = measured[kept]
        assert body.closed
        lo, hi = (0, x) if keep_left else (x, 20)
        assert body.minimum == pytest.approx((lo, -4, 0))
        assert body.maximum == pytest.approx((hi, 4, h))
        assert body.volume_mm3 == pytest.approx(8 * h * (hi - lo))
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        for identity, name in ((partition, "Partition"), (removal, removal_name)):
            observed = native_query(backend, "timeline.inspect", {"feature": identity})
            assert observed["id"] == identity and observed["name"] == name

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock, witness)))
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 7, "unit": "mm"},
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [normal_sign, 0, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        partition = reply["feature"]
        (created,) = reply["created_bodies"]
        assert created not in {"Stock", "Sentinel"}
        kept, discarded = (
            ("Stock", created) if keep_sign > 0 else (created, "Stock")
        )
        reply = native_query(
            backend,
            "solid.remove",
            {"bodies": [discarded], "name": "RetainHalfSpace"},
        )
        removal = reply["feature"]
        assert type(removal) is int and removal != partition
        assert reply["removed_bodies"] == [discarded]
        assert not reply["created_bodies"]
        removal_name = native_query(
            backend, "timeline.inspect", {"feature": removal}
        )["name"]
        assert removal_name
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("split_mm", 12),
            ("height_mm", 9),
            ("split_mm", 3),
            ("split_mm", 17),
            ("height_mm", 6),
            ("split_mm", 7),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
