"""Measure associative scale in one shared component definition."""

import itertools
import math

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.coordinates import add_xyz
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import (
    FunctionIR,
    LiteralIR,
    add_scalar,
    scalar_value,
    scale_length_by,
    scale_scalar,
)
from cbpf.ir.shape import BodyRotateIR, ScaleIR


@pytest.mark.parametrize(
    ("vertex", "before_placement", "identity"),
    [
        (False, True, False),
        (True, True, False),
        (False, True, True),
        (True, True, True),
        (False, False, False),
        (True, False, False),
    ],
)
def test_associated_scale_shared_definition(
    vertex, before_placement, identity, native_case, native_session, native_query
):
    """Given: A transformed box definition with two distinct occurrence poses.
    When: Apply a receiver-relative pivot and rotate within the definition.
    Then: Preserve shared local geometry, owner identities and occurrence poses.
    """
    output, command = native_case(
        f"associated_linked_{vertex}_{before_placement}_{identity}"
    )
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
    stock = ShapeIR(
        BoxIR(length, 4, height),
        position=(10, 3, 0),
        anchor="bottom",
        name="Stock",
    )
    rotated = ShapeIR(BodyRotateIR(stock, (0, 0, angle)), name="Stock")
    scaled = ShapeIR(ScaleIR(rotated, (first, 0.5, 2), (2, -1, 1)), name="Stock")
    part = ComponentIR("Part", (scaled,))
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Stock")
    model = ModelIR(
        (
            witness,
            part,
            PlacementIR(part, "at", (pose, 10, 0), (0, 0, 90)),
            linked,
            PlacementIR(linked, "at", (200, 20, 0), (0, 0, -90)),
        )
    )
    if before_placement:
        model = ModelIR((witness, part))
    authored = model.to_dict()
    cosine = FunctionIR("cos", (angle,))
    sine = FunctionIR("sin", (angle,))
    if vertex:
        half = scale_scalar(length, 0.5)
        delta = (
            scale_length_by(
                add_scalar(
                    scale_length_by(half, cosine),
                    scale_scalar(scale_length_by(2, sine), -1),
                ),
                first,
            ),
            scale_scalar(
                add_scalar(scale_length_by(half, sine), scale_length_by(2, cosine)),
                0.5,
            ),
            scale_scalar(height, 2),
        )
    else:
        delta = (0, 0, height)
    origin = scaled.origin_coordinates()
    point = add_xyz(origin, delta)
    complement = add_scalar(1, scale_scalar(factor, -1))
    after = add_xyz(
        origin, tuple(scale_length_by(value, complement) for value in delta)
    )

    def verify(backend, *, stage="final", placed=True):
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
        if stage == "initial":
            factor = 1
        if stage != "final":
            last = 0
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
        if not placed:
            clouds = (local,)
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
        if placed:
            assert set(occurrences) == {source_id, linked_id}
            assert occurrences[source_id]["transform"][3][:3] == pytest.approx(
                (pose, 10, 0)
            )
            assert occurrences[linked_id]["transform"][3][:3] == pytest.approx(
                (200, 20, 0)
            )
        else:
            assert set(occurrences) == {source_id}
            assert occurrences[source_id]["transform"][3][:3] == pytest.approx(
                (0, 0, 0)
            )
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert model.to_dict() == authored
        (definition,) = result.created_components
        component, source_id = definition.component, definition.occurrence
        linked_id = None
        if not before_placement:
            (copy,) = result.created_occurrences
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
        verify(backend, stage="initial", placed=not before_placement)
        keys = (
            ("factor_n", "last_deg", "pose_mm")
            if before_placement
            else ("factor_n", "last_deg")
        )
        for key in keys:
            native_query(
                backend,
                "parameters.add",
                {
                    "name": key,
                    "expression": values[key],
                    "unit": (
                        "mm"
                        if key.endswith("_mm")
                        else "deg"
                        if key.endswith("_deg")
                        else ""
                    ),
                },
            )
        active = native_query(backend, "component.activate", {"component": component})
        assert active["active"] == component
        about = "centre"
        if vertex:
            coordinates = tuple(scalar_value(q) for q in point)
            edges = native_query(backend, "model.edges", {"body": receiver})["edges"]
            names = [
                edge["name"]
                for edge in edges
                if any(
                    edge[key] == pytest.approx(coordinates, abs=1e-5)
                    for key in ("start", "end")
                )
            ]
            assert len(names) == len(set(names)) == 3
            about = {"type": "vertex", "at": list(coordinates), "edges": names}
        for name, operation, params in (
            ("AssociatedScale", "solid.scale", {"about": about, "factor": "factor_n"}),
            (
                "AssociatedRotate",
                "solid.move",
                {
                    "axis": [0, 1, 0],
                    "angle": "last_deg",
                    "origin": [native_scalar(q) for q in after],
                },
            ),
        ):
            response = native_query(
                backend, operation, {"bodies": [receiver], "name": name, **params}
            )
            if identity and operation == "solid.scale":
                assert response["changed_bodies"] in ([], [receiver])
            else:
                assert response["changed_bodies"] == [receiver]
            assert not response.get("created_bodies") and not response.get(
                "removed_bodies"
            )
            features.append((response["feature"], name))
            stage = "scaled" if operation == "solid.scale" else "final"
            verify(backend, stage=stage, placed=not before_placement)
        active = native_query(backend, "component.activate", {"component": 0})
        assert active["active"] == 0
        if before_placement:
            copy = native_query(backend, "occurrence.copy", {"occurrence": source_id})
            assert copy["component"] == component
            linked_id = copy["occurrence"]
            for occurrence, matrix in (
                (
                    source_id,
                    [[0, -1, 0, "pose_mm"], [1, 0, 0, 10], [0, 0, 1, 0], [0, 0, 0, 1]],
                ),
                (
                    linked_id,
                    [[0, 1, 0, 200], [-1, 0, 0, 20], [0, 0, 1, 0], [0, 0, 0, 1]],
                ),
            ):
                moved = native_query(
                    backend,
                    "occurrence.move",
                    {
                        "occurrence": occurrence,
                        "capture": True,
                        "move_grounded": True,
                        "matrix": matrix,
                        "space": "local",
                    },
                )
                assert moved["occurrence"] == occurrence and moved["pending"] is False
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
                    error["feature"] == "AssociatedScale"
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
