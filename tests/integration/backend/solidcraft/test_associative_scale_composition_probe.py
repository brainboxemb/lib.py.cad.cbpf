"""Measure associative scale within an ordered affine material history."""

import itertools
import math

import pytest

from cbpf.ir import BoxIR, ConeIR, CylinderIR, ModelIR, ShapeIR, SphereIR, TorusIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, BodyRotateIR, ScaleIR


@pytest.mark.parametrize("vertex", [False, True])
def test_associative_scale_composes_with_affine_history(
    vertex, native_case, native_session, native_query
):
    """Given: A displaced, rotated, anisotropically scaled and moved box.
    When: Scale about its persistent centre or vertex, then rotate again.
    Then: Preserve the transformed authored origin and exact saved geometry.
    """
    output, command = native_case(f"scale_about_composition_{vertex}")
    design = output / "model.sc"
    values = {
        "length_mm": 6,
        "height_mm": 6,
        "position_mm": 10,
        "angle_deg": 30,
        "first_n": 1.5,
        "move_mm": 4,
        "second_n": 0.75,
        "last_deg": -20,
    }

    def parameter(name):
        unit = "mm" if name.endswith("_mm") else "deg" if name.endswith("_deg") else ""
        return ParameterIR(name, LiteralIR(values[name]), unit)

    stock = ShapeIR(
        BoxIR(parameter("length_mm"), 4, parameter("height_mm")),
        position=(0, 3, 0),
        anchor="bottom",
        name="Stock",
    )
    shifted = ShapeIR(BodyMoveIR(stock, (parameter("position_mm"), 0, 0)), name="Stock")
    rotated = ShapeIR(
        BodyRotateIR(shifted, (0, 0, parameter("angle_deg"))), name="Stock"
    )
    scaled = ShapeIR(
        ScaleIR(rotated, (parameter("first_n"), 0.5, 2), (2, -1, 1)),
        name="Stock",
    )
    moved = ShapeIR(BodyMoveIR(scaled, (parameter("move_mm"), -2, 3)), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, moved))

    def first_transform(point):
        x, y, z = point
        angle = math.radians(values["angle_deg"])
        c, s = math.cos(angle), math.sin(angle)
        px = values["position_mm"] + c * x - s * y
        py = 3 + s * x + c * y
        return (
            2 + values["first_n"] * (px - 2) + values["move_mm"],
            -3 + 0.5 * (py + 1),
            2 + 2 * z,
        )

    def pivot():
        length, height = (values[key] for key in ("length_mm", "height_mm"))
        return first_transform(
            (length / 2, 2, height) if vertex else (0, 0, height / 2)
        )

    def second_transform(point):
        factors = (values["second_n"], 1.25, 0.75)
        return tuple(
            o + f * (p - o)
            for o, f, p in zip(pivot(), factors, first_transform(point), strict=True)
        )

    def verify(backend):
        length, height, first, second = (
            values[key] for key in ("length_mm", "height_mm", "first_n", "second_n")
        )
        ox, oy, _ = second_transform((0, 0, 0))
        c = math.cos(math.radians(values["last_deg"]))
        s = math.sin(math.radians(values["last_deg"]))
        corners = []
        for point in itertools.product((-length / 2, length / 2), (-2, 2), (0, height)):
            px, py, pz = second_transform(point)
            corners.append(
                (
                    ox + c * (px - ox) - s * (py - oy),
                    oy + s * (px - ox) + c * (py - oy),
                    pz,
                )
            )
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
        assert body.volume_mm3 == pytest.approx(
            length * 4 * height * first * second * 1.25 * 0.75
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
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"Stock", "Sentinel"}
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
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        for name, command, params in (
            (
                "AssociatedScale",
                "solid.scale",
                {
                    "about": {"vertex": list(pivot())} if vertex else "centre",
                    "factors": ["second_n", 1.25, 0.75],
                },
            ),
            (
                "RotateAfterScale",
                "solid.move",
                {
                    "axis": [0, 0, 1],
                    "angle": "last_deg",
                    "origin": (
                        [
                            "(2 mm + first_n * (position_mm - 2 mm) + move_mm + (1 - second_n) * first_n * (cos(angle_deg) * length_mm / 2 - sin(angle_deg) * 2 mm))",
                            "(-1 mm - 0.125 * (sin(angle_deg) * length_mm / 2 + cos(angle_deg) * 2 mm))",
                            "(2 mm + 0.5 * height_mm)",
                        ]
                        if vertex
                        else [
                            "(2 mm + first_n * (position_mm - 2 mm) + move_mm)",
                            -1,
                            "(2 mm + 0.25 * height_mm)",
                        ]
                    ),
                },
            ),
        ):
            response = native_query(
                backend, command, {"bodies": ["Stock"], "name": name, **params}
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
            ("length_mm", 9),
            ("height_mm", 8),
            ("position_mm", 15),
            ("first_n", 2),
            ("move_mm", 7),
            ("second_n", 1.5),
            ("last_deg", 80),
            ("angle_deg", -35),
            ("first_n", 0.75),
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


@pytest.mark.parametrize("exact", [False, True])
def test_associative_vertex_owner_at_coincident_pick(
    exact, native_case, native_session, native_query
):
    """Given: A stock corner coincident with an independent body's corner.
    When: Bind by point alone or by the exact stock's incident edge names.
    Then: Distinguish the ambiguous pick from the owner-qualified reference.
    """
    output, command = native_case(f"scale_vertex_owner_{exact}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(
        BoxIR(6, 4, height),
        position=(10, 3, 0),
        anchor="bottom",
        name="Stock",
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(14, 6, 7), name="A_Witness")
    model = ModelIR((witness, stock))
    point = (13, 5, 6)
    values = {"height_mm": 6, "factor_n": 1.5}

    def verify(backend):
        h, f = (values[key] for key in ("height_mm", "factor_n"))
        intended = (13, 5, h)
        selected = intended if exact else point

        def transform(p, origin):
            return tuple(o + f * (x - o) for o, x in zip(origin, p, strict=True))

        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "A_Witness"}
        stock = measured["Stock"]
        assert stock.closed
        assert stock.minimum == pytest.approx(transform((7, 1, 0), selected))
        assert stock.maximum == pytest.approx(transform((13, 5, h), selected))
        assert stock.volume_mm3 == pytest.approx(24 * h * f**3)
        if not exact and h != 6 and f != 1:
            # The raw pick was captured on the unrelated first body.
            # Its incorrect pivot moves the stock away from its intended corner.
            assert stock.maximum != pytest.approx(transform((13, 5, h), intended))
        sentinel = measured["A_Witness"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((13, 5, 6))
        assert sentinel.maximum == pytest.approx((15, 7, 8))
        row = native_query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Resize"
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "factor_n", "expression": 1.5, "unit": ""},
        )

        def incident(body):
            edges = native_query(backend, "model.edges", {"body": body})["edges"]
            names = [
                edge["name"]
                for edge in edges
                if any(edge[key] == pytest.approx(point) for key in ("start", "end"))
            ]
            assert len(names) == len(set(names)) == 3
            return names

        stock_edges = incident("Stock")
        witness_edges = incident("A_Witness")
        assert not set(stock_edges) & set(witness_edges)
        about = (
            {"type": "vertex", "at": list(point), "edges": stock_edges}
            if exact
            else {"vertex": list(point)}
        )
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": ["Stock"],
                "factor": "factor_n",
                "about": about,
                "name": "Resize",
            },
        )
        feature = reply["feature"]
        assert reply["changed_bodies"] == ["Stock"]
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("height_mm", 9),
            ("factor_n", 2),
            ("height_mm", 4),
            ("factor_n", 0.75),
            ("height_mm", 6),
            ("factor_n", 1.5),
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
