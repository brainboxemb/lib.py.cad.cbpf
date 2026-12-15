"""Measure derived centre pivots of anchored symmetric analytic primitives."""

import math

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir import BoxIR, CylinderIR, ModelIR, ShapeIR, SphereIR, TorusIR
from cbpf.ir.coordinates import add_xyz, negate_xyz
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.scalar import (
    FunctionIR,
    LiteralIR,
    ScalarIR,
    add_scalar,
    scalar_value,
    scale_length_by,
    scale_scalar,
)
from cbpf.ir.shape import BodyRotateIR, ScaleIR
from cbpf.shared.geometry import Anchor, Vector


@pytest.mark.parametrize("kind", ["sphere", "cylinder", "torus"])
def test_associated_centre_anchored_symmetric_primitive(
    kind, native_case, native_session, native_query
):
    """Given: A noncentral anchor and two-axis rotation before anisotropic scale.
    When: Scale about the current bounds centre, then rotate about the derived origin.
    Then: Preserve exact supports, volume and parameter dependencies after reopening.
    """
    output, command = native_case(f"associated_symmetric_{kind}")
    design = output / "model.sc"
    values = {
        "size_mm": 6,
        "minor_mm": 2,
        "rx_deg": 25,
        "rz_deg": 35,
        "first_n": 1.5,
        "second_n": 0.75,
        "last_deg": -20,
    }
    if kind == "sphere":
        del values["minor_mm"]

    def unit(name):
        return "mm" if name.endswith("_mm") else "deg" if name.endswith("_deg") else ""

    p = {key: ParameterIR(key, LiteralIR(value)) for key, value in values.items()}
    axis = Vector(1, -2, 3)
    if kind == "sphere":
        geometry = SphereIR(p["size_mm"])
    elif kind == "cylinder":
        geometry = CylinderIR(p["size_mm"], p["minor_mm"], axis)
    else:
        geometry = TorusIR(p["size_mm"], p["minor_mm"])
    original_origin = (10, 3, -2)
    fixed = (2, -1, 1)
    stock = ShapeIR(
        geometry, position=original_origin, anchor=Anchor.BACK_TOP_LEFT, name="Stock"
    )
    angles = (p["rx_deg"], 0, p["rz_deg"])
    rotated = ShapeIR(BodyRotateIR(stock, angles), name="Stock")
    scaled = ShapeIR(ScaleIR(rotated, (p["first_n"], 0.5, 2), fixed), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, scaled))
    authored = model.to_dict()

    # For symmetric analytic geometry the centre displacement is the
    # negative original anchor offset, not a separately observed point.
    delta = negate_xyz(geometry.anchor_offset(Anchor.BACK_TOP_LEFT))
    for index, angle in enumerate(angles):
        if not isinstance(angle, ScalarIR):
            continue
        i, j = (index + 1) % 3, (index + 2) % 3
        a, b = delta[i], delta[j]
        c = FunctionIR("cos", (angle,))
        s = FunctionIR("sin", (angle,))
        row = list(delta)
        row[i] = add_scalar(
            scale_length_by(a, c), scale_scalar(scale_length_by(b, s), -1)
        )
        row[j] = add_scalar(scale_length_by(a, s), scale_length_by(b, c))
        delta = tuple(row)
    delta = tuple(
        scale_length_by(q, f)
        for q, f in zip(delta, (p["first_n"], 0.5, 2), strict=True)
    )
    factors = (p["second_n"], 1.25, 0.75)
    origin = add_xyz(
        scaled.origin_coordinates(),
        tuple(
            scale_length_by(q, add_scalar(1, scale_scalar(f, -1)))
            for q, f in zip(delta, factors, strict=True)
        ),
    )
    extras = tuple((q, "mm") for q in origin if isinstance(q, ScalarIR))
    resolved = resolve_parameters(
        model.objects, extra_scalars=extras + ((p["last_deg"], "deg"),)
    )
    assert {q.name: q.unit for q in resolved} == {key: unit(key) for key in values}

    # Independent numeric support oracle: row norms of the composed
    # affine transform, plus the original axis for the cylinder.
    def expected(stage):
        size = values["size_mm"]
        minor = values.get("minor_mm", 0)
        first = values["first_n"]
        n = (1 / math.sqrt(14), -2 / math.sqrt(14), 3 / math.sqrt(14))

        def half(row):
            norm = math.hypot(*row)
            if kind == "sphere":
                return size * norm
            if kind == "torus":
                return size * math.hypot(row[0], row[1]) + minor * norm
            axial = sum(a * b for a, b in zip(row, n, strict=True))
            radial = math.sqrt(max(0, norm**2 - axial**2))
            return size * radial / 2 + minor * abs(axial) / 2

        hx, hy, hz = (half(row) for row in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        offset = (hx, -hy, -hz)
        cx, sx = (f(math.radians(values["rx_deg"])) for f in (math.cos, math.sin))
        cz, sz = (f(math.radians(values["rz_deg"])) for f in (math.cos, math.sin))
        rows = (
            (first * cz, -first * sz * cx, first * sz * sx),
            (0.5 * sz, 0.5 * cz * cx, -0.5 * cz * sx),
            (0, 2 * sx, 2 * cx),
        )

        def dot(row):
            return sum(a * b for a, b in zip(row, offset, strict=True))

        centre_delta = tuple(dot(row) for row in rows)
        origin1 = tuple(
            o + f * (a - o)
            for o, f, a in zip(fixed, (first, 0.5, 2), original_origin, strict=True)
        )
        fs = (1, 1, 1) if stage == "initial" else (values["second_n"], 1.25, 0.75)
        origin2 = tuple(
            o + (1 - f) * q for o, f, q in zip(origin1, fs, centre_delta, strict=True)
        )
        rows = tuple(tuple(f * q for q in row) for f, row in zip(fs, rows, strict=True))
        angle = math.radians(values["last_deg"]) if stage == "final" else 0
        c, s = math.cos(angle), math.sin(angle)
        x, y, z = rows
        rows = (
            tuple(c * a + s * b for a, b in zip(x, z, strict=True)),
            y,
            tuple(-s * a + c * b for a, b in zip(x, z, strict=True)),
        )
        centre = tuple(o + dot(row) for o, row in zip(origin2, rows, strict=True))
        supports = tuple(half(row) for row in rows)
        volume = {
            "sphere": 4 * math.pi * size**3 / 3,
            "cylinder": math.pi * (size / 2) ** 2 * minor,
            "torus": 2 * math.pi**2 * size * minor**2,
        }[kind]
        return (
            centre_delta,
            origin2,
            tuple(a - b for a, b in zip(centre, supports, strict=True)),
            tuple(a + b for a, b in zip(centre, supports, strict=True)),
            volume * first * math.prod(fs),
        )

    d, o, _, _, _ = expected("final")
    assert tuple(scalar_value(q) for q in delta) == pytest.approx(d, abs=1e-10)
    assert tuple(scalar_value(q) for q in origin) == pytest.approx(o, abs=1e-10)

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
                    "axis": [0, 1, 0],
                    "angle": "last_deg",
                    "origin": [native_scalar(q) for q in origin],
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
        edits = [("rx_deg", -45), ("rz_deg", 65), ("size_mm", 9)]
        if kind != "sphere":
            edits.append(("minor_mm", 3))
        edits.extend(
            [
                ("first_n", 0.6),
                ("second_n", 1),
                ("last_deg", 80),
                ("rx_deg", 0),
                ("second_n", 1.5),
                ("rz_deg", -90),
            ]
        )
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
