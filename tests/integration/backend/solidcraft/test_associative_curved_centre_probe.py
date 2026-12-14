"""Measure associative centre selection on curved affine bodies."""

import math

import pytest

from cbpf.ir import BoxIR, ConeIR, CylinderIR, ModelIR, ShapeIR, SphereIR, TorusIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyRotateIR


@pytest.mark.parametrize("kind", ["cylinder", "sphere", "frustum", "torus"])
def test_associative_centre_of_curved_affine_body(
    kind, native_case, native_session, native_query
):
    """Given: A curved primitive with an oblique rotation and fixed XYZ scale.
    When: Apply editable scale about its current bounding-box centre.
    Then: Preserve the independently derived bounds centre and affine volume.
    """
    output, command = native_case(f"scale_curved_centre_{kind}")
    design = output / "model.sc"
    values = {"size_mm": 6, "angle_deg": 35, "first_n": 1.5, "second_n": 0.75}
    size = ParameterIR("size_mm", LiteralIR(6), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(35), "deg")
    geometry = {
        "cylinder": CylinderIR(size, 8),
        "sphere": SphereIR(size),
        "frustum": ConeIR(size, 8, 2),
        "torus": TorusIR(size, 1.5),
    }[kind]
    stock = ShapeIR(geometry, position=(10, 3, 0), name="Stock")
    rotated = ShapeIR(BodyRotateIR(stock, (0, angle, 0)), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, rotated))

    def verify(backend):
        d, degrees, first, second = (
            values[key] for key in ("size_mm", "angle_deg", "first_n", "second_n")
        )
        c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
        rows = ((first * c, 0, first * s), (0, 0.5, 0), (-2 * s, 0, 2 * c))
        authored = (2 + 8 * first, 1, -1)

        def interval(row):
            a, b, z = row
            radial = math.hypot(a, b)
            norm = math.hypot(a, b, z)
            if kind == "cylinder":
                half = 4 * abs(z) + d / 2 * radial
            elif kind == "sphere":
                half = d * norm
            elif kind == "frustum":
                return (
                    min(-4 * z - d / 2 * radial, 4 * z - radial),
                    max(-4 * z + d / 2 * radial, 4 * z + radial),
                )
            else:
                half = d * radial + 1.5 * norm
            return -half, half

        bounds = [interval(row) for row in rows]
        centre = tuple(
            p + (lo + hi) / 2 for p, (lo, hi) in zip(authored, bounds, strict=True)
        )
        half = tuple((hi - lo) / 2 for lo, hi in bounds)
        factors = (second, 1.25, 0.75)
        volume = {
            "cylinder": math.pi * (d / 2) ** 2 * 8,
            "sphere": 4 * math.pi * d**3 / 3,
            "frustum": math.pi * 8 * ((d / 2) ** 2 + d / 2 + 1) / 3,
            "torus": 2 * math.pi**2 * d * 1.5**2,
        }[kind]
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(
            tuple(p - h * f for p, h, f in zip(centre, half, factors, strict=True)),
            abs=1e-5,
        )
        assert body.maximum == pytest.approx(
            tuple(p + h * f for p, h, f in zip(centre, half, factors, strict=True)),
            abs=1e-5,
        )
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
        for key in ("first_n", "second_n"):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": ""},
            )
        for name, params in (
            ("FirstScale", {"origin": [2, -1, 1], "factors": ["first_n", 0.5, 2]}),
            ("CentreScale", {"about": "centre", "factors": ["second_n", 1.25, 0.75]}),
        ):
            reply = native_query(
                backend, "solid.scale", {"bodies": ["Stock"], "name": name, **params}
            )
            assert reply["changed_bodies"] == ["Stock"]
            assert not reply.get("created_bodies") and not reply.get("removed_bodies")
            features.append((reply["feature"], name))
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
            ("first_n", 2),
            ("second_n", 1.5),
            ("angle_deg", -35),
            ("size_mm", 4),
            ("second_n", 1),
            ("second_n", 0.5),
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
