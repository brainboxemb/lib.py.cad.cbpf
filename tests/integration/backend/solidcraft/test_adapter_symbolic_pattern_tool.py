"""Measure ordinary symbolically moved cylinder tools through neutral IR."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.ir.shape import BodyPatternIR, BooleanIR, Move3DIR
from cbpf.shared.geometry import Anchor, Axis


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-PATTERN-GEOMETRY", id="TEST-SHAPE-SYMBOLIC-PATTERN-GRID"
)
@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("axis", [Axis.Z, -Axis.Z])
def test_symbolic_cylinder_grid(
    operation, axis, native_case, native_session, native_query
):
    """Given: An ordinary cylinder grid with parameter-dependent position.
    When: Join or cut the grid and edit count, pitch, position, depth and diameter.
    Then: Measure the original receiver and every station across saved reopening.
    """
    output, command = native_case(
        f"ordinary_symbolic_grid_{operation}_{axis == Axis.Z}"
    )
    design = output / "model.sc"
    cut = operation == "cut"
    values = {
        "length_mm": 64,
        "width_mm": 30,
        "inset_mm": 8,
        "height_mm": 4,
        "diameter_mm": 6,
        "depth_mm": 2,
        "pitch_x_mm": 48,
        "pitch_y_mm": 12,
        "nx_count": 1,
        "ny_count": 1,
    }
    parameters = {
        name: ParameterIR(
            name, LiteralIR(value), "" if name.endswith("_count") else "mm"
        )
        for name, value in values.items()
    }
    stock = Shape3DIR(
        BoxIR(parameters["length_mm"], parameters["width_mm"], 5),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    cylinder = Shape3DIR(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"], axis),
        anchor=Anchor.BOTTOM,
    )
    moved = Shape3DIR(
        Move3DIR(
            cylinder,
            (
                add_scalar(
                    scale_scalar(parameters["length_mm"], -0.5),
                    parameters["inset_mm"],
                ),
                scale_scalar(parameters["pitch_y_mm"], -0.5),
                add_scalar(5, scale_scalar(parameters["depth_mm"], -1)),
            ),
        )
    )
    model = _model(
        stock,
        moved,
        operation,
        (parameters["nx_count"], parameters["ny_count"]),
        (parameters["pitch_x_mm"], parameters["pitch_y_mm"]),
    )

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length, width = values["length_mm"], values["width_mm"]
        radius = values["diameter_mm"] / 2
        depth = values["depth_mm"]
        nx, ny = values["nx_count"], values["ny_count"]
        extent = depth if cut else values["height_mm"] - depth
        surface = 5 - extent if cut else 5 + extent
        expected = 5 * length * width + nx * ny * math.pi * radius**2 * (
            -extent if cut else extent
        )
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length / 2, -width / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (length / 2, width / 2, 5 if cut else surface), abs=1e-5
        )
        x0 = -length / 2 + values["inset_mm"]
        y0 = -values["pitch_y_mm"] / 2
        stations = [
            (i, j, x0 + i * values["pitch_x_mm"], y0 + j * values["pitch_y_mm"])
            for i in range(2)
            for j in range(2)
        ]
        points = [
            (x + offset, y, surface if i < nx and j < ny and offset == 0 else 5)
            for i, j, x, y in stations
            for offset in (0, 4)
        ]
        picks = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 20], "dir": [0, 0, -1]} for x, y, _ in points
                ],
            },
        )
        assert picks["frame"] == "rays" and not picks.get("warnings")
        assert len(picks["hits"]) == len(points)
        for hit, expected_point in zip(picks["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(expected_point, abs=1e-5)
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        walls = [face for face in faces if face.get("cylinder")]
        assert len(walls) >= nx * ny
        for i, j, x, y in stations:
            matched = [
                face
                for face in walls
                if face["cylinder"]["origin"][:2] == pytest.approx((x, y), abs=1e-5)
                and face["cylinder"]["radius"] == pytest.approx(radius, abs=1e-5)
            ]
            if i >= nx or j >= ny:
                assert not matched
                continue
            assert matched
            area = sum(face["area"] for face in matched)
            assert area == pytest.approx(2 * math.pi * radius * extent, abs=1e-4)
            centroid = (
                sum(face["area"] * face["centroid"][2] for face in matched) / area
            )
            assert centroid == pytest.approx(
                5 - extent / 2 if cut else 5 + extent / 2, abs=1e-4
            )

    with native_session(output, command, role="build") as backend:
        _execute_grid(backend, model, operation, native_query)
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = (
            ("nx_count", 2),
            ("ny_count", 2),
            ("length_mm", 68),
            ("width_mm", 34),
            ("inset_mm", 9),
            ("pitch_x_mm", 50),
            ("pitch_y_mm", 14),
            ("depth_mm", 3),
            ("height_mm", 5),
            ("diameter_mm", 7),
            ("nx_count", 1),
            ("ny_count", 1),
            ("nx_count", 2),
            ("ny_count", 2),
        )
        for index, (key, value) in enumerate(edits):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            # Save the grown grid, fully edited grid, reduced grid and
            # regrown grid. Measure every individual parameter change.
            if (
                index == 1
                or key == "diameter_mm"
                or key == "ny_count" and value == 1
                or index == len(edits) - 1
            ):
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-PATTERN-GEOMETRY", id="TEST-SHAPE-SYMBOLIC-PATTERN-OVERLAP"
)
@pytest.mark.parametrize(
    ("operation", "layout", "initial_count"),
    [
        ("join", "overlap", 3),
        ("cut", "overlap", 3),
        ("cut", "outside", 1),
        ("cut", "outside", 3),
    ],
)
def test_symbolic_cylinder_overlap_outside(
    operation, layout, initial_count, native_case, native_session, native_query
):
    """Given: A moved symbolic cylinder with overlapping or initially external stations.
    When: Apply its exact SolidCraft feature and change position, pitch and count.
    Then: Preserve the independently calculated union area and material stations.
    """
    output, command = native_case(f"symbolic_{operation}_{layout}_{initial_count}")
    design = output / "model.sc"
    cut = operation == "cut"
    outside = layout == "outside"
    initial = {
        "length_mm": 60,
        "inset_mm": -5 if outside else 10,
        "y_mm": -5,
        "diameter_mm": 4,
        "height_mm": 5 if cut else 8,
        "pitch_mm": 10 if outside else 3,
        "tool_count": initial_count,
    }
    values = initial.copy()
    parameters = {
        name: ParameterIR(
            name, LiteralIR(value), "" if name.endswith("_count") else "mm"
        )
        for name, value in initial.items()
    }
    plate = Shape3DIR(
        BoxIR(parameters["length_mm"], 40, 5), anchor=Anchor.BOTTOM, name="Plate"
    )
    seed = Shape3DIR(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"]),
        anchor=Anchor.BOTTOM,
    )
    seed_z = 3 if cut else 4
    moved = Shape3DIR(
        Move3DIR(
            seed,
            (
                add_scalar(
                    scale_scalar(parameters["length_mm"], -0.5),
                    parameters["inset_mm"],
                ),
                parameters["y_mm"],
                seed_z,
            ),
        )
    )
    model = _model(
        plate,
        moved,
        operation,
        (parameters["tool_count"], 1),
        (parameters["pitch_mm"], 20),
    )

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length = values["length_mm"]
        radius = values["diameter_mm"] / 2
        n, pitch, height = (
            values["tool_count"],
            values["pitch_mm"],
            values["height_mm"],
        )
        y = values["y_mm"]
        x0 = -length / 2 + values["inset_mm"]
        centers = [x0 + i * pitch for i in range(n)]
        # Every station is either fully inside or fully outside; no partial
        # clipping is assumed by this independent oracle.
        assert all(
            abs(x) <= length / 2 - radius or abs(x) >= length / 2 + radius
            for x in centers
        )
        assert abs(y) + radius < 20
        active = [x for x in centers if abs(x) <= length / 2 - radius]
        overlap = (
            2 * radius**2 * math.acos(pitch / (2 * radius))
            - pitch / 2 * math.sqrt(4 * radius**2 - pitch**2)
            if pitch < 2 * radius
            else 0
        )
        area = len(active) * math.pi * radius**2 - max(0, len(active) - 1) * overlap
        expected = 200 * length + area * (seed_z - 5 if cut else seed_z + height - 5)
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length / 2, -20, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (length / 2, 20, 5 if cut else seed_z + height), abs=1e-5
        )
        xs = active + [(a + b) / 2 for a, b in zip(active, active[1:])]
        points = [(0, 15)] + [
            (x, y + offset) for x in xs for offset in (0, radius + 0.3)
        ]
        picks = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, yy, 30], "dir": [0, 0, -1]} for x, yy in points
                ],
            },
        )
        assert picks["frame"] == "rays" and not picks.get("warnings")
        assert len(picks["hits"]) == len(points)
        for hit, (x, yy) in zip(picks["hits"], points, strict=True):
            covered = any((x - c) ** 2 + (yy - y) ** 2 < radius**2 for c in active)
            z = (seed_z if cut else seed_z + height) if covered else 5
            assert hit["point"] == pytest.approx((x, yy, z), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        _execute_grid(backend, model, operation, native_query)
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [("tool_count", 4), ("pitch_mm", 8 if outside else 1.5)]
        edits += [
            ("length_mm", 66),
            ("inset_mm", 5 if outside else 12),
            ("y_mm", -7),
            ("diameter_mm", 4.6),
            ("height_mm", initial["height_mm"] + 1),
            ("tool_count", 1),
            ("tool_count", 3),
            ("pitch_mm", 10 if outside else 6),
            ("inset_mm", initial["inset_mm"]),
        ]
        edits += list(initial.items())
        for index, (key, value) in enumerate(edits):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            if (
                index == 0
                or key == "height_mm" and value == initial["height_mm"] + 1
                or key == "tool_count" and value == 1
                or index == len(edits) - 1
            ):
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)


def _model(plate, moved, operation, counts, spacing):
    tool = Shape3DIR(
        BodyPatternIR(
            moved,
            "rectangular",
            counts,
            spacing,
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    return ModelIR((Shape3DIR(BooleanIR(plate, tool, operation)),))


def _execute_grid(backend, model, operation, native_query):
    authored = model.to_dict()
    result = backend.execute(model)
    assert result.created_bodies == ("Plate",)
    assert model.to_dict() == authored
    commands = [item.to_dict() for item in backend.last_commands]
    (seed,) = [row for row in commands if row["command"] == "solid.cylinder"]
    assert seed["params"]["operation"] == operation
    assert seed["params"]["targets"] == ["Plate"]
    assert "length_mm" in seed["params"]["base"][0]
    assert "inset_mm" in seed["params"]["base"][0]
    assert seed["params"]["diameter"] == "diameter_mm"
    assert seed["params"]["height"] == "height_mm"
    (pattern,) = [
        row for row in commands if row["command"] == "solid.pattern.rectangular"
    ]
    assert pattern["params"]["features"] == [_observed_seed(backend, native_query)]
    assert "bodies" not in pattern["params"]
    assert not any(
        row["command"] in {"solid.combine", "solid.move"} for row in commands
    )


def _observed_seed(backend, native_query):
    (request,) = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == "solid.cylinder"
    ]
    (response,) = [
        row["response"]
        for row in backend.trace
        if row.get("response", {}).get("id") == request["id"]
    ]
    identity = backend._payload(response["result"])["feature"]
    assert type(identity) is int and identity >= 0
    return native_query(backend, "timeline.inspect", {"feature": identity})["name"]
