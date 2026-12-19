"""Measure neutral Scale of stable curved primitive solids."""

import math

import pytest

from cbpf.ir import BoxIR, ConeIR, CylinderIR, ModelIR, Shape3DIR, SphereIR, TorusIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, BodyRotateIR, ScaleIR
from cbpf.shared.geometry import Axis, Vector


@pytest.mark.parametrize("kind", ["cylinder", "sphere", "frustum", "torus"])
@pytest.mark.parametrize("uniform", [True, False])
@pytest.mark.verifies(
    "VER-SC-SHAPE-PRIMITIVE-SCALE-REPLAY", id="TEST-PRIMITIVE-SCALE-REPLAY"
)
def test_curved_scale_saved_replay(
    kind, uniform, native_case, native_session, native_query
):
    """Given: A displaced curved primitive and unrelated material.
    When: Apply scale and edit size, position and factor in the saved model.
    Then: Preserve independent affine bounds, determinant volume and identity.
    """
    output, command = native_case(f"curved_scale_{kind}_{uniform}")
    design = output / "model.sc"
    size = ParameterIR("size_mm", LiteralIR(6), "mm")
    position = ParameterIR("position_mm", LiteralIR(10), "mm")
    geometry = {
        "cylinder": CylinderIR(size, 8),
        "sphere": SphereIR(size),
        "frustum": ConeIR(size, 8, 2),
        "torus": TorusIR(size, 1.5),
    }[kind]
    stock = Shape3DIR(geometry, position=(0, 3, 0), name="Stock")
    moved = Shape3DIR(BodyMoveIR(stock, (position, 0, 0)), name="Stock")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    values = {"size_mm": 6, "position_mm": 10, "factor_n": 1.5}
    pivot = (2, -1, 1)
    factor = ParameterIR("factor_n", LiteralIR(1.5), "")
    scaled = Shape3DIR(
        ScaleIR(moved, factor if uniform else (factor, 0.5, 2), pivot), name="Stock"
    )
    model = ModelIR((witness, scaled))

    def verify(backend):
        size, x, f = (values[key] for key in ("size_mm", "position_mm", "factor_n"))
        if kind == "cylinder":
            half = (size / 2, size / 2, 4)
            volume = math.pi * (size / 2) ** 2 * 8
        elif kind == "sphere":
            half = (size, size, size)
            volume = 4 * math.pi * size**3 / 3
        elif kind == "frustum":
            half = (size / 2, size / 2, 4)
            volume = math.pi * 8 * ((size / 2) ** 2 + size / 2 + 1) / 3
        else:
            half = (size + 1.5, size + 1.5, 1.5)
            volume = 2 * math.pi**2 * size * 1.5**2
        factors = (f, f, f) if uniform else (f, 0.5, 2)
        center = (x, 3, 0)
        expected_min = tuple(
            o + scale * (p - extent - o)
            for o, scale, p, extent in zip(pivot, factors, center, half, strict=True)
        )
        expected_max = tuple(
            o + scale * (p + extent - o)
            for o, scale, p, extent in zip(pivot, factors, center, half, strict=True)
        )
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(expected_min, abs=1e-5)
        assert body.maximum == pytest.approx(expected_max, abs=1e-5)
        assert body.volume_mm3 == pytest.approx(volume * math.prod(factors), rel=1e-6)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((69, -1, 0))
        assert sentinel.maximum == pytest.approx((71, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        row = native_query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == feature_name

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"Stock", "Sentinel"}
        wire = [item.to_dict() for item in backend.last_commands]
        (args,) = [row["params"] for row in wire if row["command"] == "solid.scale"]
        expected = (
            {"factor": "factor_n"} if uniform else {"factors": ["factor_n", 0.5, 2]}
        )
        assert args == {"bodies": ["Stock"], "origin": list(pivot), **expected}
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value, reopen in (
            ("factor_n", 2, False),
            ("size_mm", 8, False),
            ("position_mm", 15, True),
            ("factor_n", 0.75, False),
            ("size_mm", 4, True),
            ("factor_n", 1, False),
            ("size_mm", 6, True),
            ("position_mm", 10, False),
            ("factor_n", 1.5, True),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            if reopen:
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)


@pytest.mark.parametrize("kind", ["cylinder", "sphere", "frustum", "torus"])
@pytest.mark.parametrize("uniform", [True, False])
@pytest.mark.verifies(
    "VER-SC-SHAPE-PRIMITIVE-SCALE-REPLAY", id="TEST-PRIMITIVE-SCALE-ROTATED"
)
def test_curved_scale_with_oblique_rotations(
    kind, uniform, native_case, native_session, native_query
):
    """Given: A curved primitive rotated away from the owner axes.
    When: Scale and rotate again about the transformed authored origin.
    Then: Measure the actual affine solid using independent support functions.
    """
    output, command = native_case(f"curved_oblique_{kind}_{uniform}")
    design = output / "model.sc"
    size = ParameterIR("size_mm", LiteralIR(6), "mm")
    position = ParameterIR("position_mm", LiteralIR(10), "mm")
    geometry = {
        "cylinder": CylinderIR(size, 8),
        "sphere": SphereIR(size),
        "frustum": ConeIR(size, 8, 2),
        "torus": TorusIR(size, 1.5),
    }[kind]
    stock = Shape3DIR(geometry, position=(0, 3, 0), name="Stock")
    moved = Shape3DIR(BodyMoveIR(stock, (position, 0, 0)), name="Stock")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    values = {
        "size_mm": 6,
        "position_mm": 10,
        "first_deg": 35,
        "last_deg": -20,
        "factor_n": 1.5,
    }
    pivot = (2, -1, 1)
    first = ParameterIR("first_deg", LiteralIR(35), "deg")
    last = ParameterIR("last_deg", LiteralIR(-20), "deg")
    factor = ParameterIR("factor_n", LiteralIR(1.5), "")
    rotated = Shape3DIR(BodyRotateIR(moved, (0, first, 0)), name="Stock")
    scaled = Shape3DIR(
        ScaleIR(rotated, factor if uniform else (factor, 0.5, 2), pivot), name="Stock"
    )
    root = Shape3DIR(BodyRotateIR(scaled, (0, 0, last)), name="Stock")
    model = ModelIR((witness, root))

    def verify(backend):
        size, x, f, first, last = (
            values[key]
            for key in ("size_mm", "position_mm", "factor_n", "first_deg", "last_deg")
        )
        sx, sy, sz = (f, f, f) if uniform else (f, 0.5, 2)
        c, s = math.cos(math.radians(first)), math.sin(math.radians(first))
        u, v = math.cos(math.radians(last)), math.sin(math.radians(last))
        # Rows of Rz(last) @ diag(sx, sy, sz) @ Ry(first). These map
        # original local coordinates to the final owner's coordinates.
        rows = (
            (u * sx * c, -v * sy, u * sx * s),
            (v * sx * c, u * sy, v * sx * s),
            (-sz * s, 0, sz * c),
        )
        center = (2 + sx * (x - 2), -1 + sy * 4, 1 - sz)

        def interval(row):
            a, b, z = row
            radial = math.hypot(a, b)
            norm = math.hypot(a, b, z)
            if kind == "cylinder":
                half = 4 * abs(z) + size / 2 * radial
                return -half, half
            if kind == "sphere":
                return -size * norm, size * norm
            if kind == "frustum":
                return (
                    min(-4 * z - size / 2 * radial, 4 * z - radial),
                    max(-4 * z + size / 2 * radial, 4 * z + radial),
                )
            half = size * radial + 1.5 * norm
            return -half, half

        volume = {
            "cylinder": math.pi * (size / 2) ** 2 * 8,
            "sphere": 4 * math.pi * size**3 / 3,
            "frustum": math.pi * 8 * ((size / 2) ** 2 + size / 2 + 1) / 3,
            "torus": 2 * math.pi**2 * size * 1.5**2,
        }[kind]
        bounds = [interval(row) for row in rows]
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(
            tuple(p + limits[0] for p, limits in zip(center, bounds, strict=True)),
            abs=1e-5,
        )
        assert body.maximum == pytest.approx(
            tuple(p + limits[1] for p, limits in zip(center, bounds, strict=True)),
            abs=1e-5,
        )
        assert body.volume_mm3 == pytest.approx(volume * sx * sy * sz, rel=1e-6)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((69, -1, 0))
        assert sentinel.maximum == pytest.approx((71, 1, 2))
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)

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
            "solid.move",
            "solid.scale",
            "solid.move",
        ]
        assert all(row["params"]["bodies"] == ["Stock"] for row in transforms)
        assert transforms[1]["params"]["angle"] == "first_deg"
        assert transforms[-1]["params"]["angle"] == "last_deg"
        assert "factor_n" in transforms[-1]["params"]["origin"][0]
        assert "position_mm" in transforms[-1]["params"]["origin"][0]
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
        for key, value, reopen in (
            ("first_deg", 65, False),
            ("size_mm", 8, True),
            ("factor_n", 2, False),
            ("last_deg", 80, False),
            ("position_mm", 15, True),
            ("first_deg", -35, False),
            ("factor_n", 0.75, True),
            ("size_mm", 4, False),
            ("last_deg", -20, True),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            if reopen:
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)


@pytest.mark.parametrize("kind", ["cylinder", "cone", "frustum"])
@pytest.mark.parametrize("diagonal", [False, True])
@pytest.mark.parametrize("uniform", [True, False])
@pytest.mark.verifies(
    "VER-SC-SHAPE-PRIMITIVE-SCALE-REPLAY", id="TEST-PRIMITIVE-SCALE-ANCHOR"
)
def test_oriented_primitive_scale_preserves_bounds_anchor(
    kind, diagonal, uniform, native_case, native_session, native_query
):
    """Given: A directly oriented, non-centre anchored axial primitive.
    When: Apply scale and edit source dimensions, displacement and factor.
    Then: Preserve the exact authored bounds anchor before the affine scale.
    """
    output, command = native_case(f"primitive_scale_anchor_{kind}_{diagonal}_{uniform}")
    design = output / "model.sc"
    size = ParameterIR("size_mm", LiteralIR(6), "mm")
    height = ParameterIR("height_mm", LiteralIR(8), "mm")
    position = ParameterIR("position_mm", LiteralIR(10), "mm")
    factor = ParameterIR("factor_n", LiteralIR(1.5), "")
    axis = Vector(1, -2, 3) if diagonal else Axis.X
    geometry = (
        CylinderIR(size, height, axis)
        if kind == "cylinder"
        else ConeIR(size, height, 0 if kind == "cone" else 2, axis)
    )
    source = Shape3DIR(
        geometry, position=(0, 3, 0), anchor="back_top_left", name="Stock"
    )
    moved = Shape3DIR(BodyMoveIR(source, (position, 0, 0)), name="Stock")
    pivot = (2, -1, 1)
    result_shape = Shape3DIR(
        ScaleIR(moved, factor if uniform else (factor, 0.5, 2), pivot), name="Stock"
    )
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, result_shape))
    values = {"size_mm": 6, "height_mm": 8, "position_mm": 10, "factor_n": 1.5}
    unit = (
        (1 / math.sqrt(14), -2 / math.sqrt(14), 3 / math.sqrt(14))
        if diagonal
        else (1, 0, 0)
    )

    def verify(backend):
        d, h, x, f = (
            values[key] for key in ("size_mm", "height_mm", "position_mm", "factor_n")
        )
        r0 = d / 2
        r1 = r0 if kind == "cylinder" else 0 if kind == "cone" else 1
        half = []
        for n in unit:
            radial = math.sqrt(max(0, 1 - n * n))
            low = min(-r0 * radial, h * n - r1 * radial)
            high = max(r0 * radial, h * n + r1 * radial)
            half.append((high - low) / 2)
        center = (x + half[0], 3 - half[1], -half[2])
        factors = (f, f, f) if uniform else (f, 0.5, 2)

        def bound(sign):
            return tuple(
                o + k * (p + sign * extent - o)
                for o, k, p, extent in zip(pivot, factors, center, half, strict=True)
            )

        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(bound(-1), abs=1e-5)
        assert body.maximum == pytest.approx(bound(1), abs=1e-5)
        expected = math.pi * h * (r0 * r0 + r0 * r1 + r1 * r1) / 3
        assert body.volume_mm3 == pytest.approx(expected * math.prod(factors), rel=1e-6)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((69, -1, 0))
        assert sentinel.maximum == pytest.approx((71, 1, 2))
        row = native_query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == feature_name
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"Stock", "Sentinel"}
        wire = [item.to_dict() for item in backend.last_commands]
        (args,) = [row["params"] for row in wire if row["command"] == "solid.scale"]
        expected = (
            {"factor": "factor_n"} if uniform else {"factors": ["factor_n", 0.5, 2]}
        )
        assert args == {"bodies": ["Stock"], "origin": list(pivot), **expected}
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value, reopen in (
            ("size_mm", 8, False),
            ("height_mm", 10, False),
            ("position_mm", 15, False),
            ("factor_n", 2, True),
            ("size_mm", 4, False),
            ("factor_n", 0.75, True),
            ("height_mm", 8, False),
            ("size_mm", 6, True),
            ("position_mm", 10, False),
            ("factor_n", 1.5, True),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            if reopen:
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)
