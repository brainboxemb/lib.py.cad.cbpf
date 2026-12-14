"""Research generated bounds-centre expressions for an oriented frustum."""

import math

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir import BoxIR, ConeIR, ModelIR, ShapeIR
from cbpf.ir.coordinates import add_xyz, subtract_xyz
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.scalar import (
    BinaryIR,
    FunctionIR,
    LiteralIR,
    ScalarIR,
    add_scalar,
    scalar_value,
    scale_length_by,
    scale_scalar,
)
from cbpf.ir.shape import BodyRotateIR, ScaleIR
from cbpf.shared.geometry import Vector


def test_oriented_frustum_associated_pivot(native_case, native_session, native_query):
    """Given: A diagonal frustum with a noncentral bounds anchor and affine history.
    When: Apply centre Scale then Rotate about the derived authored origin.
    Then: Generated support expressions follow dimensions and changing extrema.
    """
    output, command = native_case("oriented_frustum_associated_pivot")
    design = output / "model.sc"
    values = {
        "base_mm": 6,
        "top_mm": 2,
        "height_mm": 8,
        "angle_deg": 35,
        "first_n": 1.5,
        "second_n": 0.75,
        "last_deg": -20,
    }

    def unit(name):
        return "mm" if name.endswith("_mm") else "deg" if name.endswith("_deg") else ""

    p = {key: ParameterIR(key, LiteralIR(value)) for key, value in values.items()}
    geometry = ConeIR(p["base_mm"], p["height_mm"], p["top_mm"], Vector(1, -2, 3))
    authored_origin = (10, 3, -2)
    fixed = (2, -1, 1)
    stock = ShapeIR(
        geometry, position=authored_origin, anchor="back_top_left", name="Stock"
    )
    rotated = ShapeIR(BodyRotateIR(stock, (0, p["angle_deg"], 0)), name="Stock")
    scaled = ShapeIR(ScaleIR(rotated, (p["first_n"], 0.5, 2), fixed), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, scaled))
    authored = model.to_dict()

    # Build support expressions from a transformed base point and radial/axial
    # directions. Direction arithmetic is unitless, not a length or rigid frame.
    def scalar(value):
        return value if isinstance(value, ScalarIR) else LiteralIR(value)

    def product(a, b):
        return BinaryIR("*", scalar(a), scalar(b))

    def transform(vector, multiply):
        x, y, z = vector
        sine = FunctionIR("sin", (p["angle_deg"],))
        cosine = FunctionIR("cos", (p["angle_deg"],))
        return (
            multiply(add_scalar(multiply(x, cosine), multiply(z, sine)), p["first_n"]),
            scale_scalar(y, 0.5),
            scale_scalar(
                add_scalar(multiply(z, cosine), scale_scalar(multiply(x, sine), -1)),
                2,
            ),
        )

    frame = geometry.orientation_frame()
    radial_x = transform(frame.x, product)
    radial_y = transform(frame.y, product)
    axial = transform(frame.z, product)
    base = transform(
        subtract_xyz(
            subtract_xyz(
                stock.primitive_center_coordinates(), stock.origin_coordinates()
            ),
            geometry.bounds_midpoint(),
        ),
        scale_length_by,
    )

    def support_midpoint(i):
        radial = FunctionIR(
            "sqrt",
            (
                scalar(
                    add_scalar(
                        product(radial_x[i], radial_x[i]),
                        product(radial_y[i], radial_y[i]),
                    )
                ),
            ),
        )
        r0 = scale_length_by(scale_scalar(p["base_mm"], 0.5), radial)
        r1 = scale_length_by(scale_scalar(p["top_mm"], 0.5), radial)
        h = scale_length_by(p["height_mm"], axial[i])
        low = FunctionIR(
            "min",
            (scalar(scale_scalar(r0, -1)), scalar(add_scalar(h, scale_scalar(r1, -1)))),
        )
        high = FunctionIR("max", (scalar(r0), scalar(add_scalar(h, r1))))
        return add_scalar(base[i], scale_scalar(add_scalar(low, high), 0.5))

    midpoint = tuple(support_midpoint(i) for i in range(3))
    origin = scaled.origin_coordinates()
    factors = (p["second_n"], 1.25, 0.75)
    new_origin = add_xyz(
        origin,
        tuple(
            scale_length_by(delta, add_scalar(1, scale_scalar(factor, -1)))
            for delta, factor in zip(midpoint, factors, strict=True)
        ),
    )
    extras = tuple((q, "mm") for q in new_origin if isinstance(q, ScalarIR))
    resolved = resolve_parameters(
        model.objects, extra_scalars=extras + ((p["last_deg"], "deg"),)
    )
    assert {q.name: q.unit for q in resolved} == {key: unit(key) for key in values}

    # Independent numeric support oracle from the original unit axis and
    # row norms (not the generated radial-basis expressions above).
    def expected(stage):
        d, top, height, angle, first, second, last = (
            values[key]
            for key in (
                "base_mm",
                "top_mm",
                "height_mm",
                "angle_deg",
                "first_n",
                "second_n",
                "last_deg",
            )
        )
        n = (1 / math.sqrt(14), -2 / math.sqrt(14), 3 / math.sqrt(14))
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))

        def interval(row):
            a = sum(x * y for x, y in zip(row, n, strict=True))
            r = math.sqrt(max(0, sum(q * q for q in row) - a * a))
            return min(-d * r / 2, height * a - top * r / 2), max(
                d * r / 2, height * a + top * r / 2
            )

        original = [interval(row) for row in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        base0 = (-original[0][0], -original[1][1], -original[2][1])
        rows1 = ((first * c, 0, first * s), (0, 0.5, 0), (-2 * s, 0, 2 * c))

        def dot(row):
            return sum(a * b for a, b in zip(row, base0, strict=True))

        delta = tuple(dot(row) + sum(interval(row)) / 2 for row in rows1)
        origin1 = tuple(
            o + f * (a - o)
            for o, f, a in zip(fixed, (first, 0.5, 2), authored_origin, strict=True)
        )
        scales = (second, 1.25, 0.75) if stage != "initial" else (1, 1, 1)
        origin2 = tuple(
            o + (1 - f) * m for o, f, m in zip(origin1, scales, delta, strict=True)
        )
        rows2 = tuple(
            tuple(f * q for q in row) for f, row in zip(scales, rows1, strict=True)
        )
        a, b, z = rows2
        u, v = (
            (math.cos(math.radians(last)), math.sin(math.radians(last)))
            if stage == "final"
            else (1, 0)
        )
        rows = (
            tuple(u * x - v * y for x, y in zip(a, b, strict=True)),
            tuple(v * x + u * y for x, y in zip(a, b, strict=True)),
            z,
        )
        bounds = [interval(row) for row in rows]
        base2 = tuple(o + dot(row) for o, row in zip(origin2, rows, strict=True))
        lo = tuple(q + b[0] for q, b in zip(base2, bounds, strict=True))
        hi = tuple(q + b[1] for q, b in zip(base2, bounds, strict=True))
        volume = (
            math.pi
            * height
            * (d * d + d * top + top * top)
            / 12
            * first
            * math.prod(scales)
        )
        return delta, origin2, lo, hi, volume

    delta, o2, _, _, _ = expected("final")
    assert tuple(scalar_value(q) for q in midpoint) == pytest.approx(delta, abs=1e-10)
    assert tuple(scalar_value(q) for q in new_origin) == pytest.approx(o2, abs=1e-10)

    def verify(backend, stage="final"):
        _, _, lo, hi, volume = expected(stage)
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(lo, abs=1e-5)
        assert body.maximum == pytest.approx(hi, abs=1e-5)
        assert body.volume_mm3 == pytest.approx(volume, rel=1e-6)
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
        result = backend.execute(model)
        assert model.to_dict() == authored
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        verify(backend, "initial")
        for key in ("second_n", "last_deg"):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": unit(key)},
            )
        for name, operation, params, stage in (
            (
                "AssociatedScale",
                "solid.scale",
                {"about": "centre", "factors": ["second_n", 1.25, 0.75]},
                "scaled",
            ),
            (
                "AssociatedRotate",
                "solid.move",
                {
                    "axis": [0, 0, 1],
                    "angle": "last_deg",
                    "origin": [native_scalar(q) for q in new_origin],
                },
                "final",
            ),
        ):
            response = native_query(
                backend, operation, {"bodies": ["Stock"], "name": name, **params}
            )
            assert response["changed_bodies"] == ["Stock"]
            assert not response.get("created_bodies") and not response.get(
                "removed_bodies"
            )
            features.append((response["feature"], name))
            verify(backend, stage)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("angle_deg", 65),
            ("base_mm", 8),
            ("top_mm", 10),
            ("height_mm", 5),
            ("first_n", 0.6),
            ("second_n", 1.5),
            ("last_deg", 80),
            ("angle_deg", -35),
            ("base_mm", 4),
            ("angle_deg", 90),
            ("top_mm", 2),
            ("second_n", 0.5),
            ("angle_deg", 0),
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
