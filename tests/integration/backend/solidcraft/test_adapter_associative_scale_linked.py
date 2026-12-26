"""Measure associative scale in one shared component definition."""

import itertools
import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyRotateIR, ScaleIR
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.scale_pivot import ScalePivot


@pytest.mark.parametrize("vertex", [False, True])
@pytest.mark.parametrize("identity", [False, True])
@pytest.mark.verifies(
    "VER-SC-SHAPE-ASSOCIATIVE-SCALE-REPLAY", id="TEST-ASSOCIATIVE-SCALE-LINKED"
)
def test_associated_scale_shared_definition(
    vertex, identity, native_case, native_session, native_query
):
    """Given: A transformed box definition with two distinct occurrence poses.
    When: Apply a receiver-relative pivot and rotate within the definition.
    Then: Preserve shared local geometry, owner identities and occurrence poses.
    """
    output, command = native_case(f"associated_linked_{vertex}_{identity}")
    design = output / "model.sc"
    values = {
        "length_mm": 6,
        "height_mm": 8,
        "angle_deg": 35,
        "first_n": 1.5,
        "factor_n": 1 if identity else 0.75,
        "last_deg": -20,
        "pose_mm": 100,
    }

    def parameter(name):
        unit = "mm" if name.endswith("_mm") else "deg" if name.endswith("_deg") else ""
        return ParameterIR(name, LiteralIR(values[name]), unit)

    length, height = parameter("length_mm"), parameter("height_mm")
    angle, first = parameter("angle_deg"), parameter("first_n")
    factor, pose = parameter("factor_n"), parameter("pose_mm")
    stock = Shape3DIR(
        BoxIR(length, 4, height),
        position=(10, 3, 0),
        anchor="bottom",
        name="Stock",
    )
    rotated = Shape3DIR(BodyRotateIR(stock, (0, 0, angle)), name="Stock")
    scaled = Shape3DIR(ScaleIR(rotated, (first, 0.5, 2), (2, -1, 1)), name="Stock")
    pivot = ScalePivot.vertex(Anchor.BACK_TOP_RIGHT) if vertex else ScalePivot.center()
    associated = Shape3DIR(ScaleIR(scaled, factor, pivot), name="Stock")
    root = Shape3DIR(
        BodyRotateIR(associated, (0, parameter("last_deg"), 0)), name="Stock"
    )
    part = ComponentIR("Part", (root,))
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Stock")
    model = ModelIR(
        (
            witness,
            part,
            PlacementIR(part, "at", (pose, 10, 0), (0, 0, 90)),
            linked,
            PlacementIR(linked, "at", (200, 20, 0), (0, 0, -90)),
        )
    )
    authored = model.to_dict()

    def verify(backend):
        length, height, first, factor, pose, angle, last = (
            values[key]
            for key in (
                "length_mm",
                "height_mm",
                "first_n",
                "factor_n",
                "pose_mm",
                "angle_deg",
                "last_deg",
            )
        )
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))

        def initial(p):
            x, y, z = p
            return (
                2 + first * (8 + c * x - s * y),
                -1 + 0.5 * (4 + s * x + c * y),
                -1 + 2 * z,
            )

        pivot = initial((length / 2, 2, height) if vertex else (0, 0, height / 2))

        def apply(p):
            return tuple(
                o + factor * (x - o) for o, x in zip(pivot, initial(p), strict=True)
            )

        ox, oy, oz = apply((0, 0, 0))
        c2, s2 = math.cos(math.radians(last)), math.sin(math.radians(last))
        local = []
        for p in itertools.product((-length / 2, length / 2), (-2, 2), (0, height)):
            x, y, z = apply(p)
            local.append(
                (
                    ox + c2 * (x - ox) + s2 * (z - oz),
                    y,
                    oz - s2 * (x - ox) + c2 * (z - oz),
                )
            )
        clouds = (
            [(pose - y, 10 + x, z) for x, y, z in local],
            [(200 + y, 20 - x, z) for x, y, z in local],
        )
        expected = [((49, -1, 0), (51, 1, 2), 8)]
        for cloud in clouds:
            expected.append(
                (
                    tuple(min(q[i] for q in cloud) for i in range(3)),
                    tuple(max(q[i] for q in cloud) for i in range(3)),
                    length * 4 * height * first * factor**3,
                )
            )
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume, rel=1e-6)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, component}
        assert set(nodes[0]["bodies"]) == {"Stock"}
        assert set(nodes[component]["bodies"]) == {receiver}
        occurrences = {row["id"]: row for row in nodes[component]["occurrences"]}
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
        assert model.to_dict() == authored
        (definition,) = result.created_components
        (copy,) = result.created_occurrences
        component, source_id = definition.component, definition.occurrence
        linked_id = copy.occurrence
        assert copy.component == component
        (receiver,) = definition.bodies
        assert receiver != "Stock"
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        scales = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.scale"
        ]
        assert len(scales) == 2
        assert scales[1]["bodies"] == [receiver]
        assert scales[1]["factor"] == "factor_n"
        if vertex:
            assert scales[1]["about"]["type"] == "vertex"
            assert len(set(scales[1]["about"]["edges"])) == 3
        else:
            assert scales[1]["about"] == "centre"
        associated_feature_name = features[-2][1]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        if identity:
            for invalid in (0, -1):
                failed = native_query(
                    backend,
                    "parameters.change",
                    {"name": "factor_n", "expression": invalid},
                )
                assert any(
                    error["feature"] == associated_feature_name
                    and "scale factors must be positive" in error["error"]
                    for error in failed["errors"]
                ), failed
                recovered = native_query(
                    backend,
                    "parameters.change",
                    {"name": "factor_n", "expression": values["factor_n"]},
                )
                assert recovered["errors"] == [], recovered
                verify(backend)
        for key, value in (
            ("angle_deg", 65),
            ("length_mm", 9),
            ("height_mm", 5),
            ("first_n", 0.6),
            ("factor_n", 1),
            ("pose_mm", 110),
            ("last_deg", 80),
            ("factor_n", 1.5),
            ("angle_deg", -35),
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
