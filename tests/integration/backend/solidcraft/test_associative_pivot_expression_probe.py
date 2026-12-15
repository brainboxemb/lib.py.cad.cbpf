"""Research symbolic relative points through repeated associative scales."""

import itertools
import math

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.coordinates import add_xyz, subtract_xyz
from cbpf.ir.parameter import ParameterIR, parameter_references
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
from cbpf.ir.shape import BodyMoveIR, BodyRotateIR, ScaleIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize("first_vertex", [False, True])
@pytest.mark.parametrize("explicit_units", [False, True])
def test_repeated_associated_pivots(
    first_vertex, explicit_units, native_case, native_session, native_query
):
    """Given: A corner-anchored box with editable three-axis rotation and scale.
    When: Apply two different associative pivots, with intervening rotations.
    Then: Generated neutral expressions preserve all geometry and dependencies.
    """
    output, command = native_case(f"repeated_pivot_{first_vertex}_{explicit_units}")
    design = output / "model.sc"
    values = {
        "length_mm": 6,
        "width_mm": 4,
        "height_mm": 8,
        "position_mm": 10,
        "rx_deg": 20,
        "ry_deg": -35,
        "rz_deg": 30,
        "first_n": 1.5,
        "second_n": 0.75,
        "middle_deg": 25,
        "third_n": 1.2,
        "last_deg": -40,
    }

    def unit(name):
        return "mm" if name.endswith("_mm") else "deg" if name.endswith("_deg") else ""

    parameters = {
        key: ParameterIR(key, LiteralIR(value), unit(key) if explicit_units else None)
        for key, value in values.items()
    }
    p = parameters
    stock = ShapeIR(
        BoxIR(p["length_mm"], p["width_mm"], p["height_mm"]),
        position=(0, 3, -2),
        anchor="front_bottom_left",
        name="Stock",
    )
    shifted = ShapeIR(BodyMoveIR(stock, (p["position_mm"], 0, 0)), name="Stock")
    angles = (p["rx_deg"], p["ry_deg"], p["rz_deg"])
    rotated = ShapeIR(BodyRotateIR(shifted, angles), name="Stock")
    fixed = (2, -1, 1)
    first = (p["first_n"], 0.5, 2)
    scaled = ShapeIR(ScaleIR(rotated, first, fixed), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, scaled))
    authored = model.to_dict()

    # Independent numeric oracle: transform the entire vertex cloud plus the
    # authored origin, and obtain bounds centres from actual extrema.
    def numeric_stages():
        length, width, height, x = (
            values[key] for key in ("length_mm", "width_mm", "height_mm", "position_mm")
        )
        points = [
            (x + a, 3 + b, -2 + c)
            for a, b, c in itertools.product((0, length), (0, width), (0, height))
        ]
        points.append((x, 3, -2))

        def rotate_cloud(cloud, axis, degrees):
            o = cloud[-1]
            i, j = (axis + 1) % 3, (axis + 2) % 3
            c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
            result = []
            for point in cloud:
                q = list(point)
                a, b = point[i] - o[i], point[j] - o[j]
                q[i], q[j] = o[i] + c * a - s * b, o[j] + s * a + c * b
                result.append(tuple(q))
            return result

        def scale_cloud(cloud, pivot, factors):
            return [
                tuple(
                    o + f * (a - o)
                    for a, o, f in zip(point, pivot, factors, strict=True)
                )
                for point in cloud
            ]

        def choose(cloud, vertex):
            if vertex:
                return cloud[5]
            return tuple(
                (min(q[i] for q in cloud[:-1]) + max(q[i] for q in cloud[:-1])) / 2
                for i in range(3)
            )

        for axis, key in enumerate(("rx_deg", "ry_deg", "rz_deg")):
            points = rotate_cloud(points, axis, values[key])
        points = scale_cloud(points, fixed, (values["first_n"], 0.5, 2))
        pivot_a = choose(points, first_vertex)
        points = scale_cloud(points, pivot_a, (values["second_n"],) * 3)
        origin_a = points[-1]
        points = rotate_cloud(points, 1, values["middle_deg"])
        pivot_b = choose(points, not first_vertex)
        points = scale_cloud(points, pivot_b, (0.8, values["third_n"], 1.25))
        origin_b = points[-1]
        points = rotate_cloud(points, 0, values["last_deg"])
        return pivot_a, origin_a, pivot_b, origin_b, points[:-1]

    # Research-only symbolic construction. No new product IR or API is used.
    def rotate_relative(point, rotation):
        result = point
        for axis, angle in enumerate(rotation):
            if angle == 0:
                continue
            operand = angle if isinstance(angle, ScalarIR) else LiteralIR(angle)
            cosine = FunctionIR("cos", (operand,))
            sine = FunctionIR("sin", (operand,))
            i, j = (axis + 1) % 3, (axis + 2) % 3
            a, b = result[i], result[j]
            coordinates = list(result)
            coordinates[i] = add_scalar(
                scale_length_by(a, cosine), scale_scalar(scale_length_by(b, sine), -1)
            )
            coordinates[j] = add_scalar(
                scale_length_by(a, sine), scale_length_by(b, cosine)
            )
            result = tuple(coordinates)
        return result

    def scale_relative(point, factors):
        return tuple(scale_length_by(a, f) for a, f in zip(point, factors, strict=True))

    def shifted_origin(origin, delta, factors):
        return add_xyz(
            origin,
            scale_relative(
                delta, tuple(add_scalar(1, scale_scalar(f, -1)) for f in factors)
            ),
        )

    def evaluated(point):
        return tuple(scalar_value(q) for q in point)

    center = stock.primitive_center_coordinates()
    half = stock.geometry.half_extents()
    corner = add_xyz(center, (half[0], scale_scalar(half[1], -1), half[2]))
    relative = {
        False: subtract_xyz(center, stock.origin_coordinates()),
        True: subtract_xyz(corner, stock.origin_coordinates()),
    }
    relative = {
        key: scale_relative(rotate_relative(delta, angles), first)
        for key, delta in relative.items()
    }
    origin = scaled.origin_coordinates()
    second = (p["second_n"],) * 3
    pivot_a_expr = add_xyz(origin, relative[first_vertex])
    origin_a_expr = shifted_origin(origin, relative[first_vertex], second)
    relative = {
        key: rotate_relative(scale_relative(delta, second), (0, p["middle_deg"], 0))
        for key, delta in relative.items()
    }
    third = (0.8, p["third_n"], 1.25)
    pivot_b_expr = add_xyz(origin_a_expr, relative[not first_vertex])
    origin_b_expr = shifted_origin(origin_a_expr, relative[not first_vertex], third)
    pa, oa, pb, ob, _ = numeric_stages()
    for expr, expected in zip(
        (pivot_a_expr, origin_a_expr, pivot_b_expr, origin_b_expr),
        (pa, oa, pb, ob),
        strict=True,
    ):
        assert evaluated(expr) == pytest.approx(expected, abs=1e-10)

    extras = tuple(
        (value, "mm")
        for value in (*pivot_a_expr, *origin_a_expr, *pivot_b_expr, *origin_b_expr)
        if isinstance(value, ScalarIR)
    ) + ((p["last_deg"], "deg"),)
    resolved = resolve_parameters(model.objects, extra_scalars=extras)
    assert {q.name: q.unit for q in resolved} == {key: unit(key) for key in values}
    dependencies = {id(ref) for expr, _ in extras for ref in parameter_references(expr)}
    assert dependencies == {id(q) for q in p.values()}

    def verify(backend):
        _, _, _, _, points = numeric_stages()
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(
            tuple(min(q[i] for q in points) for i in range(3)), abs=1e-5
        )
        assert body.maximum == pytest.approx(
            tuple(max(q[i] for q in points) for i in range(3)), abs=1e-5
        )
        volume = (
            values["length_mm"]
            * values["width_mm"]
            * values["height_mm"]
            * values["first_n"]
            * values["second_n"] ** 3
            * values["third_n"]
        )
        assert body.volume_mm3 == pytest.approx(volume, rel=1e-6)
        # Bounds and volume alone do not prove the actual material corner
        # correspondence after a sequence of noncommuting transformations.
        # Compare the complete twelve-edge graph against the independent cloud.
        observed = native_query(backend, "model.edges", {"body": "Stock"})["edges"]
        assert len(observed) == 12
        assert len({edge["name"] for edge in observed}) == 12
        actual = set()
        for edge in observed:
            endpoints = []
            for key in ("start", "end"):
                matches = [
                    i
                    for i, point in enumerate(points)
                    if edge[key] == pytest.approx(point, abs=1e-5)
                ]
                assert len(matches) == 1, (key, edge, points)
                endpoints.append(matches[0])
            actual.add(tuple(sorted(endpoints)))
        expected = {
            (i, j)
            for i, j in itertools.combinations(range(8), 2)
            if (i ^ j) in (1, 2, 4)
        }
        assert actual == expected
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
        assert set(result.created_bodies) == {"Stock", "Sentinel"}
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        for key in ("second_n", "middle_deg", "third_n", "last_deg"):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": unit(key)},
            )

        def select(vertex, expr):
            if not vertex:
                return "centre"
            point = evaluated(expr)
            edges = native_query(backend, "model.edges", {"body": "Stock"})["edges"]
            names = [
                edge["name"]
                for edge in edges
                if any(
                    edge[key] == pytest.approx(point, abs=1e-5)
                    for key in ("start", "end")
                )
            ]
            assert len(names) == len(set(names)) == 3
            return {"type": "vertex", "at": list(point), "edges": names}

        def execute(name, operation, params):
            response = native_query(
                backend, operation, {"bodies": ["Stock"], "name": name, **params}
            )
            assert response["changed_bodies"] == ["Stock"]
            assert not response.get("created_bodies") and not response.get(
                "removed_bodies"
            )
            features.append((response["feature"], name))

        execute(
            "FirstPivot",
            "solid.scale",
            {"about": select(first_vertex, pivot_a_expr), "factor": "second_n"},
        )
        execute(
            "MiddleRotate",
            "solid.move",
            {
                "axis": [0, 1, 0],
                "angle": "middle_deg",
                "origin": [native_scalar(q) for q in origin_a_expr],
            },
        )
        execute(
            "SecondPivot",
            "solid.scale",
            {
                "about": select(not first_vertex, pivot_b_expr),
                "factors": [0.8, "third_n", 1.25],
            },
        )
        execute(
            "LastRotate",
            "solid.move",
            {
                "axis": [1, 0, 0],
                "angle": "last_deg",
                "origin": [native_scalar(q) for q in origin_b_expr],
            },
        )
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("rx_deg", -45),
            ("ry_deg", 65),
            ("rz_deg", 0),
            ("length_mm", 9),
            ("width_mm", 7),
            ("height_mm", 5),
            ("position_mm", 15),
            ("first_n", 0.6),
            ("second_n", 1),
            ("middle_deg", -70),
            ("third_n", 0.5),
            ("last_deg", 80),
            ("second_n", 1.5),
            ("rz_deg", -90),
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


def test_long_generated_point_expression_limit(
    native_case, native_session, native_query
):
    """Given: A Box corner propagated through repeated editable XYZ rotations.
    When: Send its generated point expression beyond the command schema limit.
    Then: Reject the overlong input without changing material or feature history.
    """
    output, command = native_case("long_generated_point")
    length = ParameterIR("length_mm", LiteralIR(6), "mm")
    width = ParameterIR("width_mm", LiteralIR(4), "mm")
    height = ParameterIR("height_mm", LiteralIR(8), "mm")
    angles = tuple(
        ParameterIR(name, LiteralIR(value), "deg")
        for name, value in (("ax_deg", 20), ("ay_deg", -35), ("az_deg", 30))
    )
    root = ShapeIR(
        BoxIR(length, width, height),
        anchor="front_bottom_left",
        name="Stock",
    )
    delta = (length, width, height)
    lengths = []
    for _ in range(5):
        root = ShapeIR(BodyRotateIR(root, angles), name="Stock")
        for axis, angle in enumerate(angles):
            i, j = (axis + 1) % 3, (axis + 2) % 3
            a, b = delta[i], delta[j]
            cosine = FunctionIR("cos", (angle,))
            sine = FunctionIR("sin", (angle,))
            row = list(delta)
            row[i] = add_scalar(
                scale_length_by(a, cosine), scale_scalar(scale_length_by(b, sine), -1)
            )
            row[j] = add_scalar(scale_length_by(a, sine), scale_length_by(b, cosine))
            delta = tuple(row)
        origin = [native_scalar(q) for q in delta]
        lengths.append(max(len(str(q)) for q in origin))
        if lengths[-1] > 4096:
            break
    assert lengths[0] < 4096 < lengths[-1], lengths
    assert all(a < b for a, b in zip(lengths, lengths[1:]))
    model = ModelIR((root,))
    resolve_parameters(model.objects, extra_scalars=tuple((q, "mm") for q in delta))
    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        before = backend.measure()
        owner = native_query(backend, "component.list", {})
        timeline = native_query(
            backend,
            "document.inspect",
            {
                "timeline": "summary",
                "bodies": False,
                "measure": False,
                "sketch_counts": False,
            },
        )["timeline"]
        with pytest.raises(ForgeError) as caught:
            native_query(
                backend,
                "solid.move",
                {
                    "bodies": ["Stock"],
                    "name": "TooLongPivot",
                    "axis": [0, 0, 1],
                    "angle": 10,
                    "origin": origin,
                },
            )
        assert caught.value.code == "BACKEND_COMMAND_FAILED", caught.value
        assert backend.measure() == before
        assert native_query(backend, "component.list", {}) == owner
        after_timeline = native_query(
            backend,
            "document.inspect",
            {
                "timeline": "summary",
                "bodies": False,
                "measure": False,
                "sketch_counts": False,
            },
        )["timeline"]
        assert after_timeline == timeline
