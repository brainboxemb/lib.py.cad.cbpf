"""Measure an editable plane partition and its exact material inventory."""

import math

import pytest

from cbpf.ir import (
    BoxIR,
    ContourIR,
    ContourVertexIR,
    ExtrudeIR,
    LineSegmentIR,
    ModelIR,
    Shape3DIR,
    SketchIR,
)
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import SplitIR
from cbpf.shared.geometry import Anchor, Plane


@pytest.mark.verifies("VER-SC-SHAPE-PLANE-PARTITION-REPLAY", id="TEST-SPLIT-REPLAY")
def test_partition_saved_plane_and_height(native_case, native_session, native_query):
    """Given: A box and separate witness with an editable partition plane.
    When: Change plane position and height and reopen the saved document.
    Then: Preserve the full material volume, exact bounds and managed feature.
    """
    output, command = native_case("split_replay")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(7), "mm")
    stock = Shape3DIR(
        BoxIR(20, 8, height),
        position=(10, 0, 0),
        anchor=Anchor.BOTTOM,
        name="Stock",
    )
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(40, 0, 0), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, moves=((section, 0, 0),))
    model = ModelIR((witness, Shape3DIR(SplitIR(stock, plane))))
    values = {"height_mm": 6, "section_mm": 7}

    def verify(backend):
        h, x = values["height_mm"], values["section_mm"]
        bodies = {body.name: body for body in backend.measure()}
        assert len(bodies) == 3
        sentinel = bodies.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((39, -1, -1))
        assert sentinel.maximum == pytest.approx((41, 1, 1))
        left, right = sorted(bodies.values(), key=lambda body: body.minimum[0])
        assert left.closed and right.closed
        assert left.minimum == pytest.approx((0, -4, 0))
        assert left.maximum == pytest.approx((x, 4, h))
        assert right.minimum == pytest.approx((x, -4, 0))
        assert right.maximum == pytest.approx((20, 4, h))
        assert left.volume_mm3 == pytest.approx(8 * h * x)
        assert right.volume_mm3 == pytest.approx(8 * h * (20 - x))
        assert left.volume_mm3 + right.volume_mm3 == pytest.approx(160 * h)
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == {*bodies, "Sentinel"}

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        verify(backend)
        assert len(result.created_bodies) == 3
        wire = [item.to_dict() for item in backend.last_commands]
        (split,) = [
            row["params"] for row in wire if row["command"] == "solid.split_body"
        ]
        assert split["body"] == "Stock"
        assert type(split["plane"]) is int
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name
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
            error["feature"] == feature_name and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        for key, value in (("section_mm", 13), ("height_mm", 9), ("section_mm", 7)):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": key, "expression": value},
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == feature_name
            )


@pytest.mark.verifies("VER-SC-SHAPE-PLANE-PARTITION-REPLAY", id="TEST-SPLIT-CONCAVE")
def test_partition_concave_changes_cardinality(
    native_case, native_session, native_query
):
    """Given: A single U-shaped extruded stock with an independent witness.
    When: Move the partition across the bridge, edit height and reopen.
    Then: Preserve every piece as the count changes from three to two and back.
    """
    output, command = native_case("split_concave_adapter")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(8), "mm")
    points = ((0, -6), (20, -6), (20, -2), (5, -2), (5, 2), (20, 2), (20, 6), (0, 6))
    contour = ContourIR(
        tuple(ContourVertexIR(point, f"v{i}") for i, point in enumerate(points)),
        tuple(LineSegmentIR(f"s{i}") for i in range(len(points))),
    )
    stock = Shape3DIR(
        ExtrudeIR(SketchIR("StockProfile", Plane.XY, (contour,)), height),
        name="Stock",
    )
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, moves=((section, 0, 0),))
    root = Shape3DIR(SplitIR(stock, plane))
    model = ModelIR((witness, root))
    values = {"height_mm": 6, "section_mm": 8}

    def verify(backend):
        h, x = values["height_mm"], values["section_mm"]
        measured = {body.name: body for body in backend.measure()}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        left, *right = sorted(measured.values(), key=lambda item: item.maximum[0])
        assert left.closed
        assert left.minimum == pytest.approx((0, -6, 0))
        assert left.maximum == pytest.approx((x, 6, h))
        assert left.volume_mm3 == pytest.approx((12 * x if x < 5 else 8 * x + 20) * h)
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
        return set(measured) | {"Sentinel"}

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert set(result.created_bodies) == verify(backend)
        assert len(result.created_bodies) == 4
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("section_mm", 3),
            ("height_mm", 9),
            ("section_mm", 12),
            ("section_mm", 2),
            ("height_mm", 6),
            ("section_mm", 8),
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
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == feature_name
            )


@pytest.mark.verifies("VER-SC-SHAPE-PLANE-PARTITION-REPLAY", id="TEST-SPLIT-LINKED")
def test_partition_linked_definition_before_placement(
    native_case, native_session, native_query
):
    """Given: A shared stock definition and two differently rotated placements.
    When: Partition locally and edit the plane, height and source placement.
    Then: Both occurrences share the partition and retain their distinct poses.
    """
    output, command = native_case("split_linked_adapter")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(7), "mm")
    offset = ParameterIR("offset_mm", LiteralIR(100), "mm")
    stock = Shape3DIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    plane = ConstructionPlaneIR(Plane.YZ, moves=((section, 0, 0),))
    root = Shape3DIR(SplitIR(stock, plane))
    part = ComponentIR("Part", (root,))
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR(
        (
            witness,
            part,
            PlacementIR(part, "at", (offset, 10, 0), (0, 0, 90)),
            linked,
            PlacementIR(linked, "at", (200, 20, 0), (0, 0, -90)),
        )
    )
    values = {"height_mm": 6, "section_mm": 7, "offset_mm": 100}

    def verify(backend):
        h, x, ox = (values[key] for key in ("height_mm", "section_mm", "offset_mm"))
        expected = [((49, -1, 0), (51, 1, 2), 8)]
        for lo, hi in ((0, x), (x, 20)):
            volume = 8 * (hi - lo) * h
            expected.append(((ox - 4, 10 + lo, 0), (ox + 4, 10 + hi, h), volume))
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
        assert set(definition["bodies"]) == local_bodies
        occurrences = {item["id"]: item for item in definition["occurrences"]}
        assert set(occurrences) == {source_id, linked_id}
        assert occurrences[source_id]["transform"][3][:3] == pytest.approx((ox, 10, 0))
        assert occurrences[linked_id]["transform"][3][:3] == pytest.approx((200, 20, 0))

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (copy,) = result.created_occurrences
        component, source_id = definition.component, definition.occurrence
        linked_id = copy.occurrence
        assert copy.component == component
        local_bodies = set(definition.bodies)
        assert len(local_bodies) == 2
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("section_mm", 13),
            ("height_mm", 9),
            ("offset_mm", 110),
            ("section_mm", 2),
            ("height_mm", 6),
            ("offset_mm", 100),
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
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == feature_name
            )


@pytest.mark.verifies("VER-SC-SHAPE-PLANE-PARTITION-REPLAY", id="TEST-SPLIT-OBLIQUE")
def test_partition_editable_angle(native_case, native_session, native_query):
    """Given: A rectangular stock and an editable angled plane.
    When: Change angle, origin and height in the saved document.
    Then: Measure both exact half-space volumes and bounds after reopening.
    """
    output, command = native_case("split_angled_adapter")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(30), "deg")
    stock = Shape3DIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(
        Plane.YZ, moves=((section, 0, 0),), rotations=((0, 0, angle),)
    )
    model = ModelIR((witness, Shape3DIR(SplitIR(stock, plane))))
    values = {"height_mm": 6, "section_mm": 2, "angle_deg": 30}

    def expected(side):
        theta = math.radians(values["angle_deg"])
        nx, ny = math.cos(theta), math.sin(theta)
        x, h = values["section_mm"], values["height_mm"]
        corners = [(-10, -4), (10, -4), (10, 4), (-10, 4)]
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
        assert len(measured) == 2
        # Match measured geometry without assuming which engine identity is a side.
        for lo, hi, volume in (expected(-1), expected(1)):
            matches = [
                body
                for body in measured.values()
                if body.minimum == pytest.approx(lo, abs=1e-5)
                and body.maximum == pytest.approx(hi, abs=1e-5)
                and body.volume_mm3 == pytest.approx(volume)
            ]
            (body,) = matches
            assert body.closed
        assert sum(body.volume_mm3 for body in measured.values()) == pytest.approx(
            160 * values["height_mm"]
        )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert len(result.created_bodies) == 3
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("angle_deg", 60),
            ("section_mm", -1),
            ("height_mm", 9),
            ("angle_deg", -45),
            ("angle_deg", 90),
            ("angle_deg", 135),
            ("section_mm", 2),
            ("height_mm", 6),
            ("angle_deg", 30),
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
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == feature_name
            )
