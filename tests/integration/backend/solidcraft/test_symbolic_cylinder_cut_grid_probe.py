"""Measure direct SolidCraft symbolic cylinder cuts before changing composition."""

import math

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives3d.cylinder import CylinderTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.shared.geometry import Anchor, Axis


@pytest.mark.parametrize("axis", [Axis.Z, -Axis.Z])
def test_symbolic_cylinder_cut_grid(axis, native_case, native_session, native_query):
    """Given: A direct cylindrical pocket with parameter-dependent position.
    When: Repeat the cut and edit count, pitch, position, depth and diameter.
    Then: Measure the original receiver and every pocket across saved reopening.
    """
    output, command = native_case(f"symbolic_cylinder_cut_grid_{axis == Axis.Z}")
    design = output / "model.sc"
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
    stock = ShapeIR(
        BoxIR(parameters["length_mm"], parameters["width_mm"], 5),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    cylinder = ShapeIR(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"], axis),
        anchor=Anchor.BOTTOM,
    )
    cx, cy, cz = cylinder.primitive_center_coordinates()
    center = (
        add_scalar(
            cx,
            add_scalar(scale_scalar(parameters["length_mm"], -0.5), parameters["inset_mm"]),
        ),
        add_scalar(cy, scale_scalar(parameters["pitch_y_mm"], -0.5)),
        add_scalar(cz, add_scalar(5, scale_scalar(parameters["depth_mm"], -1))),
    )
    seed = CylinderTranslator().translate(cylinder.geometry, center, "cut", "Plate")

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length, width = values["length_mm"], values["width_mm"]
        radius = values["diameter_mm"] / 2
        depth = values["depth_mm"]
        nx, ny = values["nx_count"], values["ny_count"]
        expected = 5 * length * width - nx * ny * math.pi * radius**2 * depth
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length / 2, -width / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx((length / 2, width / 2, 5), abs=1e-5)
        x0 = -length / 2 + values["inset_mm"]
        y0 = -values["pitch_y_mm"] / 2
        stations = [
            (i, j, x0 + i * values["pitch_x_mm"], y0 + j * values["pitch_y_mm"])
            for i in range(2)
            for j in range(2)
        ]
        points = [
            (x + offset, y, 5 - depth if i < nx and j < ny and offset == 0 else 5)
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
            assert area == pytest.approx(2 * math.pi * radius * depth, abs=1e-4)
            centroid = sum(face["area"] * face["centroid"][2] for face in matched) / area
            assert centroid == pytest.approx(5 - depth / 2, abs=1e-4)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock,)))
        for key, value in values.items():
            if key not in {"length_mm", "width_mm"}:
                native_query(
                    backend,
                    "parameters.add",
                    {"name": key, "expression": value, "unit": parameters[key].unit},
                )
        request = seed.to_dict()
        observed = native_query(backend, request["command"], request["params"])
        assert observed["bodies"] == ["Plate"]
        assert observed["changed_bodies"] == ["Plate"]
        assert observed["created_bodies"] == observed["removed_bodies"] == []
        identity = observed["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert isinstance(name, str) and name
        repeated = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": "nx_count",
                "spacing1": native_scalar(parameters["pitch_x_mm"]),
                "dir1": [1, 0, 0],
                "alignment": "right",
                "reversed": False,
                "count2": "ny_count",
                "spacing2": native_scalar(parameters["pitch_y_mm"]),
                "dir2": [0, 1, 0],
                "alignment2": "right",
                "reversed2": False,
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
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


@pytest.mark.parametrize(
    ("operation", "layout", "initial_count"),
    [("join", "overlap", 3), ("cut", "overlap", 3), ("cut", "outside", 1), ("cut", "outside", 3)],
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
    plate = ShapeIR(
        BoxIR(parameters["length_mm"], 40, 5), anchor=Anchor.BOTTOM, name="Plate"
    )
    seed = ShapeIR(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"]),
        anchor=Anchor.BOTTOM,
    )
    cx, cy, cz = seed.primitive_center_coordinates()
    seed_z = 3 if cut else 4
    center = (
        add_scalar(
            cx,
            add_scalar(scale_scalar(parameters["length_mm"], -0.5), parameters["inset_mm"]),
        ),
        add_scalar(cy, parameters["y_mm"]),
        add_scalar(cz, seed_z),
    )
    command_seed = CylinderTranslator().translate(seed.geometry, center, operation, "Plate")

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length = values["length_mm"]
        radius = values["diameter_mm"] / 2
        n, pitch, height = (
            values["tool_count"], values["pitch_mm"], values["height_mm"]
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
            if pitch < 2 * radius else 0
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
            covered = any((x - c)**2 + (yy - y)**2 < radius**2 for c in active)
            z = (seed_z if cut else seed_z + height) if covered else 5
            assert hit["point"] == pytest.approx((x, yy, z), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((plate,)))
        for key, value in initial.items():
            if key != "length_mm":
                native_query(
                    backend, "parameters.add",
                    {"name": key, "expression": value, "unit": parameters[key].unit},
                )
        wire = command_seed.to_dict()
        observed = native_query(backend, wire["command"], wire["params"])
        assert observed["bodies"] == ["Plate"]
        assert observed["created_bodies"] == observed["removed_bodies"] == []
        identity = observed["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert isinstance(name, str) and name
        repeated = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": "tool_count",
                "spacing1": native_scalar(parameters["pitch_mm"]),
                "dir1": [1, 0, 0],
                "alignment": "right",
                "reversed": False,
                "count2": 1,
                "spacing2": 20,
                "dir2": [0, 1, 0],
                "alignment2": "right",
                "reversed2": False,
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [("tool_count", 4), ("pitch_mm", 8 if outside else 1.5)]
        edits += [
            ("length_mm", 66), ("inset_mm", 5 if outside else 12),
            ("y_mm", -7), ("diameter_mm", 4.6),
            ("height_mm", initial["height_mm"] + 1),
            ("tool_count", 1), ("tool_count", 3),
            ("pitch_mm", 10 if outside else 6),
            ("inset_mm", initial["inset_mm"]),
        ]
        edits += list(initial.items())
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


@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("layout", ["center_end", "end_center"])
def test_symbolic_nondefault_grid(operation, layout, native_case, native_session, native_query):
    """Given: A symbolic cylinder seed and a mixed aligned/reversed grid.
    When: Apply and repeat the feature, then edit its saved position and grid.
    Then: Every original-inclusive odd/even station and volume matches its oracle.
    """
    output, command = native_case(f"symbolic_nondefault_{operation}_{layout}")
    design = output / "model.sc"
    cut = operation == "cut"
    initial = {
        "x_mm": -3, "y_mm": 4,
        "diameter_mm": 4, "height_mm": 5 if cut else 8,
        "pitch_x_mm": 8, "pitch_y_mm": 9,
        "nx_count": 4, "ny_count": 2,
    }
    values = initial.copy()
    parameters = {
        name: ParameterIR(
            name, LiteralIR(value), "" if name.endswith("_count") else "mm"
        )
        for name, value in initial.items()
    }
    plate = ShapeIR(BoxIR(100, 100, 5), anchor=Anchor.BOTTOM, name="Plate")
    seed = ShapeIR(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"]),
        anchor=Anchor.BOTTOM,
    )
    cx, cy, cz = seed.primitive_center_coordinates()
    seed_z = 3 if cut else 4
    center = (
        add_scalar(cx, parameters["x_mm"]),
        add_scalar(cy, parameters["y_mm"]),
        add_scalar(cz, seed_z),
    )
    seed_command = CylinderTranslator().translate(seed.geometry, center, operation, "Plate")

    def verify(backend):
        nx, ny = values["nx_count"], values["ny_count"]
        dx, dy = values["pitch_x_mm"], values["pitch_y_mm"]
        x0, y0 = values["x_mm"], values["y_mm"]
        radius, height = values["diameter_mm"] / 2, values["height_mm"]
        # These explicit offsets are independent of CBPF and the SolidCraft
        # wire-alignment conversion, including which side has the extra copy.
        centered_reverse = {1: (0,), 3: (-1, 0, 1), 4: (-2, -1, 0, 1)}
        centered = {1: (0,), 2: (0, 1), 3: (-1, 0, 1)}
        if layout == "center_end":
            x_offsets = centered_reverse[nx]
            y_offsets = tuple(range(1 - ny, 1))
        else:
            x_offsets = tuple(range(nx))
            y_offsets = centered[ny]
        centers = {
            (x0 + i * dx, y0 + j * dy) for i in x_offsets for j in y_offsets
        }
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        volume = 50000 + nx * ny * math.pi * radius**2 * (
            seed_z - 5 if cut else seed_z + height - 5
        )
        assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-50, -50, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (50, 50, 5 if cut else seed_z + height), abs=1e-5
        )
        points = [
            (x0 + i * dx, y0 + j * dy)
            for i in range(-3, 4)
            for j in range(-3, 4)
        ]
        picks = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"], "clouds": False,
                "rays": [
                    {"origin": [x, y, 30], "dir": [0, 0, -1]} for x, y in points
                ],
            },
        )
        assert picks["frame"] == "rays" and not picks.get("warnings")
        assert len(picks["hits"]) == len(points)
        for hit, (x, y) in zip(picks["hits"], points, strict=True):
            z = (seed_z if cut else seed_z + height) if (x, y) in centers else 5
            assert hit["point"] == pytest.approx((x, y, z), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((plate,)))
        for key, value in initial.items():
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": parameters[key].unit},
            )
        wire = seed_command.to_dict()
        observed = native_query(backend, wire["command"], wire["params"])
        assert observed["bodies"] == ["Plate"]
        assert observed["created_bodies"] == observed["removed_bodies"] == []
        identity = observed["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert isinstance(name, str) and name
        repeated = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": "nx_count",
                "spacing1": native_scalar(parameters["pitch_x_mm"]),
                "dir1": [1, 0, 0],
                "alignment": "center" if layout == "center_end" else "left",
                "reversed": True,
                "count2": "ny_count",
                "spacing2": native_scalar(parameters["pitch_y_mm"]),
                "dir2": [0, 1, 0],
                "alignment2": "left" if layout == "center_end" else "center",
                "reversed2": False,
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [
            ("nx_count", 3), ("ny_count", 3),
            ("x_mm", 6), ("y_mm", -7),
            ("pitch_x_mm", 10), ("pitch_y_mm", 11),
            ("diameter_mm", 5), ("height_mm", initial["height_mm"] + 1),
            ("nx_count", 1), ("ny_count", 1),
            ("nx_count", 4), ("ny_count", 2),
        ] + list(initial.items())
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


@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("plane", ["XZ", "YZ"])
def test_symbolic_vertical_grid(operation, plane, native_case, native_session, native_query):
    """Given: A symbolic cylinder crossing a vertical receiver face.
    When: Apply and repeat the material feature on XZ or YZ and edit saved parameters.
    Then: Preserve the measured station positions, half-cylinder volumes and bounds.
    """
    output, command = native_case(f"symbolic_vertical_grid_{plane}_{operation}")
    design = output / "model.sc"
    cut = operation == "cut"
    u, v, normal = (0, 2, 1) if plane == "XZ" else (1, 2, 0)
    axis = Axis.Y if plane == "XZ" else Axis.X
    if cut:
        axis = -axis
    initial = {
        "length_mm": 70, "width_mm": 50, "thickness_mm": 6,
        "inset_mm": 12, "diameter_mm": 4, "height_mm": 4,
        "pitch_u_mm": 22, "pitch_v_mm": 18,
        "nu_count": 1, "nv_count": 1,
    }
    values = initial.copy()
    parameters = {
        name: ParameterIR(
            name, LiteralIR(value), "" if name.endswith("_count") else "mm"
        )
        for name, value in initial.items()
    }

    def xyz(a, b, c):
        result = [0, 0, 0]
        result[u], result[v], result[normal] = a, b, c
        return tuple(result)

    plate = ShapeIR(
        BoxIR(*xyz(
            parameters["length_mm"], parameters["width_mm"], parameters["thickness_mm"]
        )),
        name="Plate",
    )
    center = xyz(
        add_scalar(scale_scalar(parameters["length_mm"], -0.5), parameters["inset_mm"]),
        scale_scalar(parameters["pitch_v_mm"], -0.5),
        scale_scalar(parameters["thickness_mm"], 0.5),
    )
    command_seed = CylinderTranslator().translate(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"], axis),
        center, operation, "Plate",
    )

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length, width, thickness = (
            values["length_mm"], values["width_mm"], values["thickness_mm"]
        )
        r, h = values["diameter_mm"] / 2, values["height_mm"]
        nu, nv = values["nu_count"], values["nv_count"]
        expected = length * width * thickness + (
            (-1 if cut else 1) * nu * nv * math.pi * r**2 * h / 2
        )
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx(
            xyz(-length / 2, -width / 2, -thickness / 2), abs=1e-5
        )
        assert body.maximum == pytest.approx(
            xyz(length / 2, width / 2, thickness / 2 if cut else (thickness + h) / 2),
            abs=1e-5,
        )
        a0, b0 = -length / 2 + values["inset_mm"], -values["pitch_v_mm"] / 2
        points = []
        origins = []
        for i in range(2):
            for j in range(2):
                a, b = a0 + i * values["pitch_u_mm"], b0 + j * values["pitch_v_mm"]
                for offset in (0, r + 1):
                    face = thickness / 2
                    if i < nu and j < nv and offset == 0:
                        face += -h / 2 if cut else h / 2
                    points.append(xyz(a + offset, b, face))
                    origins.append(xyz(a + offset, b, 30))
        observed = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"], "clouds": False,
                "rays": [
                    {"origin": list(origin), "dir": list(xyz(0, 0, -1))}
                    for origin in origins
                ],
            },
        )
        assert observed["frame"] == "rays" and not observed.get("warnings")
        assert len(observed["hits"]) == len(points)
        for hit, point in zip(observed["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(point, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((plate,)))
        for key, value in initial.items():
            if key not in {"length_mm", "width_mm", "thickness_mm"}:
                native_query(
                    backend, "parameters.add",
                    {"name": key, "expression": value, "unit": parameters[key].unit},
                )
        wire = command_seed.to_dict()
        observed = native_query(backend, wire["command"], wire["params"])
        assert observed["bodies"] == ["Plate"]
        assert observed["created_bodies"] == observed["removed_bodies"] == []
        identity = observed["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert isinstance(name, str) and name
        repeated = native_query(
            backend, "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": "nu_count", "spacing1": "pitch_u_mm",
                "dir1": list(xyz(1, 0, 0)), "alignment": "right", "reversed": False,
                "count2": "nv_count", "spacing2": "pitch_v_mm",
                "dir2": list(xyz(0, 1, 0)), "alignment2": "right", "reversed2": False,
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [
            ("nu_count", 2), ("nv_count", 2),
            ("length_mm", 76), ("width_mm", 54), ("thickness_mm", 8),
            ("inset_mm", 14), ("pitch_u_mm", 24), ("pitch_v_mm", 20),
            ("diameter_mm", 5), ("height_mm", 6),
            ("nu_count", 1), ("nv_count", 1),
            ("nu_count", 2), ("nv_count", 2),
        ] + list(initial.items())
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
