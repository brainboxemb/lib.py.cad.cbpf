"""Measure the neutral ordered Scale, Move and Rotate chain."""

import itertools
import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, BodyRotateIR, ScaleIR


@pytest.mark.parametrize("uniform", [True, False])
@pytest.mark.parametrize("repeat_scale", [False, True])
@pytest.mark.verifies(
    "VER-SC-SHAPE-SCALE-COMPOSITION-REPLAY", id="TEST-SCALE-COMPOSITION-REPLAY"
)
def test_scale_then_move_rotate_replay(
    uniform, repeat_scale, native_case, native_session, native_query
):
    """Given: A displaced bottom-anchored box and independent witness.
    When: Scale, translate, optionally scale again, and rotate about its
    transformed authored origin; change all inputs and reopen.
    Then: Preserve ordered affine geometry and exact material identity.
    """
    output, command = native_case(f"scale_compose_{uniform}_{repeat_scale}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    position = ParameterIR("position_mm", LiteralIR(10), "mm")
    stock = Shape3DIR(
        BoxIR(6, 4, height),
        position=(0, 3, 0),
        anchor="bottom",
        name="Stock",
    )
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    moved = Shape3DIR(BodyMoveIR(stock, (position, 0, 0)), name="Stock")
    values = {
        "height_mm": 6,
        "position_mm": 10,
        "fx_n": 1.5,
        "move_mm": 4,
        "angle_deg": 30,
    }
    if not uniform:
        values.update(fy_n=0.5, fz_n=2)
    if repeat_scale:
        values["repeat_n"] = 0.75
    pivot = (2, -1, 1)
    second_pivot = (-3, 2, 0)

    def parameter(name):
        # Inferred unit roles exercise the derived pivot expression contract.
        return ParameterIR(name, LiteralIR(values[name]))

    fx = parameter("fx_n")
    factors = fx if uniform else (fx, parameter("fy_n"), parameter("fz_n"))
    scaled = Shape3DIR(ScaleIR(moved, factors, pivot), name="Stock")
    translated = Shape3DIR(
        BodyMoveIR(scaled, (parameter("move_mm"), -2, 3)), name="Stock"
    )
    if repeat_scale:
        translated = Shape3DIR(
            ScaleIR(translated, parameter("repeat_n"), second_pivot), name="Stock"
        )
    root = Shape3DIR(
        BodyRotateIR(translated, (0, 0, parameter("angle_deg"))), name="Stock"
    )
    model = ModelIR((witness, root))

    def verify(backend):
        h, x, f, dx, angle = (
            values[key]
            for key in ("height_mm", "position_mm", "fx_n", "move_mm", "angle_deg")
        )
        factors = (f, f, f) if uniform else (f, values["fy_n"], values["fz_n"])
        repeat = values.get("repeat_n", 1)

        def pre_rotate(point):
            scaled = tuple(
                o + s * (p - o) for o, s, p in zip(pivot, factors, point, strict=True)
            )
            moved = (scaled[0] + dx, scaled[1] - 2, scaled[2] + 3)
            return tuple(
                o + repeat * (p - o) for o, p in zip(second_pivot, moved, strict=True)
            )

        authored_origin = pre_rotate((x, 3, 0))
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        corners = []
        for point in itertools.product((x - 3, x + 3), (1, 5), (0, h)):
            px, py, pz = pre_rotate(point)
            ox, oy, _ = authored_origin
            corners.append(
                (
                    ox + c * (px - ox) - s * (py - oy),
                    oy + s * (px - ox) + c * (py - oy),
                    pz,
                )
            )
        expected_min = tuple(min(p[i] for p in corners) for i in range(3))
        expected_max = tuple(max(p[i] for p in corners) for i in range(3))
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(expected_min, abs=1e-5)
        assert body.maximum == pytest.approx(expected_max, abs=1e-5)
        assert body.volume_mm3 == pytest.approx(24 * h * math.prod(factors) * repeat**3)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((69, -1, 0))
        assert sentinel.maximum == pytest.approx((71, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"Stock", "Sentinel"}
        wire = [item.to_dict() for item in backend.last_commands]
        transforms = [
            row for row in wire if row["command"] in ("solid.scale", "solid.move")
        ]
        expected = ["solid.move", "solid.scale", "solid.move"]
        if repeat_scale:
            expected.append("solid.scale")
        expected.append("solid.move")
        assert [row["command"] for row in transforms] == expected
        assert all(row["params"]["bodies"] == ["Stock"] for row in transforms)
        assert transforms[-1]["params"]["angle"] == "angle_deg"
        assert "position_mm" in transforms[-1]["params"]["origin"][0]
        assert "fx_n" in transforms[-1]["params"]["origin"][0]
        assert "move_mm" in transforms[-1]["params"]["origin"][0]
        if repeat_scale:
            assert "repeat_n" in transforms[-1]["params"]["origin"][0]
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        assert len(features) >= (3 if repeat_scale else 2)
        assert len({feature for feature, _ in features}) == len(features)
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [
            ("fx_n", 2),
            ("position_mm", 15),
            ("height_mm", 9),
            ("move_mm", 7),
            ("angle_deg", -45),
        ]
        if not uniform:
            edits.extend((("fy_n", 1.25), ("fz_n", 0.5)))
        if repeat_scale:
            edits.extend((("repeat_n", 1.5), ("repeat_n", 1)))
        edits.extend((("fx_n", 1), ("angle_deg", 90), ("position_mm", 8)))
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


@pytest.mark.parametrize("uniform", [True, False])
@pytest.mark.verifies(
    "VER-SC-SHAPE-SCALE-COMPOSITION-REPLAY", id="TEST-SCALE-ROTATE-FIRST"
)
def test_rotate_before_scale_preserves_affine_geometry(
    uniform, native_case, native_session, native_query
):
    """Given: A box rotated away from the owner axes.
    When: Scale around an offset point and rotate again; edit and reopen.
    Then: Preserve the full affine solid rather than a rigid frame approximation.
    """
    output, command = native_case(f"rotate_before_scale_{uniform}")
    design = output / "model.sc"
    stock = Shape3DIR(BoxIR(6, 4, 8), position=(10, 3, 0), name="Stock")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    values = {"first_deg": 30, "last_deg": -20, "factor_n": 1.5}
    pivot = (2, -1, 1)
    origin = (10, 3, 0)
    first = ParameterIR("first_deg", LiteralIR(30), "deg")
    last = ParameterIR("last_deg", LiteralIR(-20), "deg")
    factor = ParameterIR("factor_n", LiteralIR(1.5), "")
    rotated = Shape3DIR(BodyRotateIR(stock, (0, 0, first)), name="Stock")
    scaled = Shape3DIR(
        ScaleIR(rotated, factor if uniform else (factor, 0.5, 2), pivot), name="Stock"
    )
    root = Shape3DIR(BodyRotateIR(scaled, (0, 0, last)), name="Stock")
    model = ModelIR((root, witness))

    def rotate(point, about, angle):
        x, y, z = point
        ox, oy, _ = about
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        return (
            ox + c * (x - ox) - s * (y - oy),
            oy + s * (x - ox) + c * (y - oy),
            z,
        )

    def verify(backend):
        first, last, factor = (
            values[key] for key in ("first_deg", "last_deg", "factor_n")
        )
        factors = (factor,) * 3 if uniform else (factor, 0.5, 2)

        def scale(point):
            return tuple(
                o + s * (p - o) for o, s, p in zip(pivot, factors, point, strict=True)
            )

        center = scale(origin)
        corners = [
            rotate(scale(rotate(point, origin, first)), center, last)
            for point in itertools.product((7, 13), (1, 5), (-4, 4))
        ]
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(
            tuple(min(p[i] for p in corners) for i in range(3)), abs=1e-5
        )
        assert body.maximum == pytest.approx(
            tuple(max(p[i] for p in corners) for i in range(3)), abs=1e-5
        )
        assert body.volume_mm3 == pytest.approx(192 * math.prod(factors))
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((69, -1, 0))
        assert sentinel.maximum == pytest.approx((71, 1, 2))
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"Stock", "Sentinel"}
        wire = [item.to_dict() for item in backend.last_commands]
        transforms = [
            row for row in wire if row["command"] in ("solid.scale", "solid.move")
        ]
        assert [row["command"] for row in transforms] == [
            "solid.move",
            "solid.scale",
            "solid.move",
        ]
        assert all(row["params"]["bodies"] == ["Stock"] for row in transforms)
        assert transforms[0]["params"]["angle"] == "first_deg"
        assert transforms[-1]["params"]["angle"] == "last_deg"
        assert "factor_n" in transforms[-1]["params"]["origin"][0]
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        assert len(features) >= 3
        assert len({feature for feature, _ in features}) == len(features)
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("first_deg", 65),
            ("factor_n", 2),
            ("last_deg", 80),
            ("first_deg", -35),
            ("factor_n", 0.75),
            ("last_deg", -20),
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


@pytest.mark.verifies(
    "VER-SC-SHAPE-SCALE-COMPOSITION-REPLAY", id="TEST-SCALE-COMPOSITION-LINKED"
)
def test_scale_transform_chain_shared_definition(
    native_case, native_session, native_query
):
    """Given: A shared definition containing a scale/move/rotate chain.
    When: Edit local factors, angle and one occurrence's placement.
    Then: Preserve the affine local geometry and both independent rigid poses.
    """
    output, command = native_case("scale_chain_linked")
    design = output / "model.sc"
    x = ParameterIR("position_mm", LiteralIR(10), "mm")
    factor = ParameterIR("factor_n", LiteralIR(1.5), "")
    angle = ParameterIR("angle_deg", LiteralIR(30), "deg")
    pose = ParameterIR("pose_mm", LiteralIR(100), "mm")
    stock = Shape3DIR(BoxIR(6, 4, 8), position=(0, 3, 0), name="Stock")
    moved = Shape3DIR(BodyMoveIR(stock, (x, 0, 0)), name="Stock")
    scaled = Shape3DIR(ScaleIR(moved, (factor, 0.5, 2), (2, -1, 0)), name="Stock")
    translated = Shape3DIR(BodyMoveIR(scaled, (4, -2, 0)), name="Stock")
    root = Shape3DIR(BodyRotateIR(translated, (0, 0, angle)), name="Stock")
    part = ComponentIR("Part", (root,))
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR(
        (
            witness,
            part,
            PlacementIR(part, "at", (pose, 10, 0), (0, 0, 90)),
            linked,
            PlacementIR(linked, "at", (200, 20, 0), (0, 0, -90)),
        )
    )
    values = {"position_mm": 10, "factor_n": 1.5, "angle_deg": 30, "pose_mm": 100}

    def verify(backend):
        x, factor, angle, pose = (
            values[key] for key in ("position_mm", "factor_n", "angle_deg", "pose_mm")
        )
        center = (6 + factor * (x - 2), -1, 0)
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        local = []
        for px, py, pz in itertools.product((x - 3, x + 3), (1, 5), (-4, 4)):
            sx, sy, sz = 6 + factor * (px - 2), -3 + 0.5 * (py + 1), 2 * pz
            dx, dy = sx - center[0], sy - center[1]
            local.append((center[0] + c * dx - s * dy, center[1] + s * dx + c * dy, sz))
        world = [
            [(pose - py, 10 + px, pz) for px, py, pz in local],
            [(200 + py, 20 - px, pz) for px, py, pz in local],
        ]
        expected = [((69, -1, 0), (71, 1, 2), 8)]
        for corners in world:
            expected.append(
                (
                    tuple(min(p[i] for p in corners) for i in range(3)),
                    tuple(max(p[i] for p in corners) for i in range(3)),
                    192 * factor,
                )
            )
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
        occurrences = {row["id"]: row for row in definition["occurrences"]}
        assert set(occurrences) == {source_id, linked_id}
        assert occurrences[source_id]["transform"][3][:3] == pytest.approx(
            (pose, 10, 0)
        )
        assert occurrences[linked_id]["transform"][3][:3] == pytest.approx((200, 20, 0))
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (copy,) = result.created_occurrences
        component, source_id = definition.component, definition.occurrence
        linked_id = copy.occurrence
        assert copy.component == component
        local_bodies = set(definition.bodies)
        assert len(local_bodies) == 1
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        assert len(features) >= 2
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("factor_n", 2),
            ("position_mm", 15),
            ("angle_deg", -45),
            ("pose_mm", 110),
            ("factor_n", 1),
            ("position_mm", 10),
            ("angle_deg", 30),
            ("pose_mm", 100),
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
