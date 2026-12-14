"""Measure a later rotation about the authored origin of a centre-scaled frustum."""

import math

import pytest

from cbpf.ir import BoxIR, ConeIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyRotateIR, ScaleIR


def test_asymmetric_centre_scale_then_rotate(native_case, native_session, native_query):
    """Given: A frustum with editable unequal end radii and an affine history.
    When: Scale about its bounds centre, then rotate about its authored origin.
    Then: Preserve the support-function midpoint across changing support branches.
    """
    output, command = native_case("scale_frustum_centre_then_rotate")
    design = output / "model.sc"
    values = {
        "size_mm": 6,
        "top_mm": 2,
        "angle_deg": 35,
        "first_n": 1.5,
        "second_n": 0.75,
        "last_deg": -20,
    }

    def parameter(name):
        unit = "mm" if name.endswith("_mm") else "deg" if name.endswith("_deg") else ""
        return ParameterIR(name, LiteralIR(values[name]), unit)

    geometry = ConeIR(parameter("size_mm"), 8, parameter("top_mm"))
    stock = ShapeIR(geometry, position=(10, 3, 0), name="Stock")
    rotated = ShapeIR(BodyRotateIR(stock, (0, parameter("angle_deg"), 0)), name="Stock")
    scaled = ShapeIR(
        ScaleIR(rotated, (parameter("first_n"), 0.5, 2), (2, -1, 1)), name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, scaled))

    def verify(backend):
        d, top, angle, first, second, last = (
            values[key]
            for key in (
                "size_mm",
                "top_mm",
                "angle_deg",
                "first_n",
                "second_n",
                "last_deg",
            )
        )
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        u, v = math.cos(math.radians(last)), math.sin(math.radians(last))
        before = ((first * c, 0, first * s), (0, 0.5, 0), (-2 * s, 0, 2 * c))

        def interval(row):
            a, b, z = row
            radial = math.hypot(a, b)
            return (
                min(-4 * z - d / 2 * radial, 4 * z - top / 2 * radial),
                max(-4 * z + d / 2 * radial, 4 * z + top / 2 * radial),
            )

        midpoint = tuple(sum(interval(row)) / 2 for row in before)
        initial = (2 + 8 * first, 1, -1)
        factors = (second, 1.25, 0.75)
        origin = tuple(
            p + (1 - f) * m for p, f, m in zip(initial, factors, midpoint, strict=True)
        )
        rows = (
            (u * second * first * c, -v * 0.625, u * second * first * s),
            (v * second * first * c, u * 0.625, v * second * first * s),
            (-1.5 * s, 0, 1.5 * c),
        )
        bounds = [interval(row) for row in rows]
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(
            tuple(p + lo for p, (lo, _) in zip(origin, bounds, strict=True)), abs=1e-5
        )
        assert body.maximum == pytest.approx(
            tuple(p + hi for p, (_, hi) in zip(origin, bounds, strict=True)), abs=1e-5
        )
        volume = math.pi * 8 * (d * d + d * top + top * top) / 12
        assert body.volume_mm3 == pytest.approx(
            volume * first * math.prod(factors), rel=1e-6
        )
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
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        for key in ("second_n", "last_deg"):
            native_query(
                backend,
                "parameters.add",
                {
                    "name": key,
                    "expression": values[key],
                    "unit": "deg" if key.endswith("_deg") else "",
                },
            )

        def midpoint(axial, radial):
            base = f"(size_mm / 2 * ({radial}))"
            top = f"(top_mm / 2 * ({radial}))"
            return (
                f"((min(-({axial}) - {base}, ({axial}) - {top}) + "
                f"max(-({axial}) + {base}, ({axial}) + {top})) / 2)"
            )

        mx = midpoint(
            "4 mm * first_n * sin(angle_deg)", "first_n * abs(cos(angle_deg))"
        )
        mz = midpoint("8 mm * cos(angle_deg)", "2 * abs(sin(angle_deg))")
        origin = [
            f"(2 mm + 8 mm * first_n + (1 - second_n) * {mx})",
            1,
            f"(-1 mm + 0.25 * {mz})",
        ]
        for name, operation, params in (
            (
                "CentreScale",
                "solid.scale",
                {"about": "centre", "factors": ["second_n", 1.25, 0.75]},
            ),
            (
                "RotateAfterCentre",
                "solid.move",
                {"axis": [0, 0, 1], "angle": "last_deg", "origin": origin},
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
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("angle_deg", 65),
            ("size_mm", 8),
            ("top_mm", 10),
            ("first_n", 2),
            ("second_n", 1.5),
            ("last_deg", 80),
            ("angle_deg", -35),
            ("size_mm", 4),
            ("angle_deg", 90),
            ("second_n", 1),
            ("angle_deg", 0),
            ("top_mm", 2),
            ("second_n", 0.5),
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
