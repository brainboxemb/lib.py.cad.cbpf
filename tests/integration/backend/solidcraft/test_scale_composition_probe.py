"""Measure ordered scale and rigid transformations on one material receiver."""

import itertools
import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR


@pytest.mark.parametrize("uniform", [True, False])
@pytest.mark.parametrize("repeat_scale", [False, True])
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
    stock = ShapeIR(
        BoxIR(6, 4, height),
        position=(0, 3, 0),
        anchor="bottom",
        name="Stock",
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    moved = ShapeIR(BodyMoveIR(stock, (position, 0, 0)), name="Stock")
    model = ModelIR((witness, moved))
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
        backend.execute(model)
        for name, value in values.items():
            if name in {"height_mm", "position_mm"}:
                continue
            unit = (
                "mm" if name.endswith("_mm") else "deg" if name.endswith("_deg") else ""
            )
            native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )

        features = []

        def transform(command_name, params, name):
            response = native_query(
                backend, command_name, {"bodies": ["Stock"], **params, "name": name}
            )
            assert response["created_bodies"] == []
            assert response["removed_bodies"] == []
            assert response["changed_bodies"] == ["Stock"]
            assert set(response["bodies"]) == {"Stock", "Sentinel"}
            features.append((response["feature"], name))

        scale_args = (
            {"factor": "fx_n"} if uniform else {"factors": ["fx_n", "fy_n", "fz_n"]}
        )
        transform("solid.scale", {**scale_args, "origin": list(pivot)}, "Resize")
        transform("solid.move", {"translate": ["move_mm", -2, 3]}, "Translate")
        if repeat_scale:
            transform(
                "solid.scale",
                {"factor": "repeat_n", "origin": list(second_pivot)},
                "ResizeAgain",
            )
        # Independent analytic expression for the transformed authored origin.
        sy, sz = ("fx_n", "fx_n") if uniform else ("fy_n", "fz_n")
        origin = [
            "(2 mm + fx_n * (position_mm - 2 mm) + move_mm)",
            f"(-1 mm + {sy} * 4 mm - 2 mm)",
            f"(1 mm - {sz} * 1 mm + 3 mm)",
        ]
        if repeat_scale:
            origin = [
                f"(-3 mm + repeat_n * ({origin[0]} + 3 mm))",
                f"(2 mm + repeat_n * ({origin[1]} - 2 mm))",
                f"(repeat_n * {origin[2]})",
            ]
        transform(
            "solid.move",
            {"axis": [0, 0, 1], "angle": "angle_deg", "origin": origin},
            "Rotate",
        )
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
def test_rotate_before_scale_preserves_affine_geometry(
    uniform, native_case, native_session, native_query
):
    """Given: A box rotated away from the owner axes.
    When: Scale around an offset point and rotate again; edit and reopen.
    Then: Preserve the full affine solid rather than a rigid frame approximation.
    """
    output, command = native_case(f"rotate_before_scale_{uniform}")
    design = output / "model.sc"
    stock = ShapeIR(BoxIR(6, 4, 8), position=(10, 3, 0), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    values = {"first_deg": 30, "last_deg": -20, "factor_n": 1.5}
    pivot = (2, -1, 1)
    origin = (10, 3, 0)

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
        backend.execute(ModelIR((stock, witness)))
        for key, value in values.items():
            native_query(
                backend,
                "parameters.add",
                {
                    "name": key,
                    "expression": value,
                    "unit": "deg" if key.endswith("_deg") else "",
                },
            )
        features = []

        def transform(command_name, params, name):
            response = native_query(
                backend, command_name, {"bodies": ["Stock"], **params, "name": name}
            )
            assert response["created_bodies"] == []
            assert response["removed_bodies"] == []
            assert response["changed_bodies"] == ["Stock"]
            assert set(response["bodies"]) == {"Stock", "Sentinel"}
            features.append((response["feature"], name))

        transform(
            "solid.move",
            {"axis": [0, 0, 1], "angle": "first_deg", "origin": list(origin)},
            "RotateFirst",
        )
        args = {"factor": "factor_n"} if uniform else {"factors": ["factor_n", 0.5, 2]}
        transform("solid.scale", {**args, "origin": list(pivot)}, "Resize")
        sy, sz = ("factor_n", "factor_n") if uniform else ("0.5", "2")
        transform(
            "solid.move",
            {
                "axis": [0, 0, 1],
                "angle": "last_deg",
                "origin": [
                    "(2 mm + factor_n * 8 mm)",
                    f"(-1 mm + {sy} * 4 mm)",
                    f"(1 mm - {sz} * 1 mm)",
                ],
            },
            "RotateLast",
        )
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
