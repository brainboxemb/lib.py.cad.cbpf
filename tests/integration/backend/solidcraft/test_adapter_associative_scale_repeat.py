"""Measure repeated associative scales through the neutral adapter."""

import itertools
import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR, scalar_value
from cbpf.ir.shape import BodyMoveIR, BodyRotateIR, ScaleIR
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.scale_pivot import ScalePivot


@pytest.mark.parametrize("first_vertex", [False, True])
@pytest.mark.parametrize("explicit_units", [False, True])
@pytest.mark.verifies(
    "VER-SC-SHAPE-ASSOCIATIVE-SCALE-REPLAY", id="TEST-ASSOCIATIVE-SCALE-REPEAT"
)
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
    stock = Shape3DIR(
        BoxIR(p["length_mm"], p["width_mm"], p["height_mm"]),
        position=(0, 3, -2),
        anchor="front_bottom_left",
        name="Stock",
    )
    shifted = Shape3DIR(BodyMoveIR(stock, (p["position_mm"], 0, 0)), name="Stock")
    angles = (p["rx_deg"], p["ry_deg"], p["rz_deg"])
    rotated = Shape3DIR(BodyRotateIR(shifted, angles), name="Stock")
    fixed = (2, -1, 1)
    first = (p["first_n"], 0.5, 2)
    scaled = Shape3DIR(ScaleIR(rotated, first, fixed), name="Stock")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    center = ScalePivot.center()
    vertex = ScalePivot.vertex(Anchor.FRONT_TOP_RIGHT)
    first_pivot, second_pivot = (vertex, center) if first_vertex else (center, vertex)
    associated_a = Shape3DIR(ScaleIR(scaled, p["second_n"], first_pivot), name="Stock")
    middle = Shape3DIR(
        BodyRotateIR(associated_a, (0, p["middle_deg"], 0)), name="Stock"
    )
    associated_b = Shape3DIR(
        ScaleIR(middle, (0.8, p["third_n"], 1.25), second_pivot), name="Stock"
    )
    root = Shape3DIR(BodyRotateIR(associated_b, (p["last_deg"], 0, 0)), name="Stock")
    model = ModelIR((witness, root))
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

    pa, oa, pb, ob, _ = numeric_stages()
    for expr, expected in zip(
        (
            associated_a.geometry.pivot_coordinates(),
            associated_a.origin_coordinates(),
            associated_b.geometry.pivot_coordinates(),
            associated_b.origin_coordinates(),
        ),
        (pa, oa, pb, ob),
        strict=True,
    ):
        assert tuple(scalar_value(q) for q in expr) == pytest.approx(
            expected, abs=1e-10
        )
    assert {q.name: q.unit for q in model.parameters} == {
        key: unit(key) for key in values
    }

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
        scale_commands = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.scale"
        ]
        assert len(scale_commands) == 3
        for selected, is_vertex, expected_point in zip(
            scale_commands[1:], (first_vertex, not first_vertex), (pa, pb), strict=True
        ):
            assert selected["bodies"] == ["Stock"]
            assert "origin" not in selected
            if is_vertex:
                assert selected["about"]["type"] == "vertex"
                assert selected["about"]["at"] == pytest.approx(expected_point)
                assert len(set(selected["about"]["edges"])) == 3
            else:
                assert selected["about"] == "centre"
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value, reopen in (
            ("rx_deg", -45, False),
            ("ry_deg", 65, False),
            ("rz_deg", 0, True),
            ("length_mm", 9, False),
            ("width_mm", 7, False),
            ("height_mm", 5, False),
            ("position_mm", 15, True),
            ("first_n", 0.6, False),
            ("second_n", 1, True),
            ("middle_deg", -70, False),
            ("third_n", 0.5, False),
            ("last_deg", 80, True),
            ("second_n", 1.5, False),
            ("rz_deg", -90, True),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            if reopen:
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)
