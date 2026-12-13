"""Research ordinary moved-cylinder pattern operands on S160 without product edits."""

import math

import pytest

from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.shape import BodyMoveIR, BodyPatternIR, BooleanIR, ShapeIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize("operation", ["join", "cut"])
def test_ordinary_symbolic_pattern_tool_baseline(operation, native_case, forge_session):
    """Given: A parametrically moved cylinder with an independent rectangular grid.
    When: Combine the ordinary patterned tool with a plate through the public API.
    Then: Record the S160 planning boundary and intact authored identities.
    """
    output, command = native_case(f"ordinary_symbolic_pattern_tool_{operation}")
    operator = "+" if operation == "join" else "-"
    source = f"""
from cbpf import Anchor, Box, Cylinder

length_mm = 64
inset_mm = 8
pitch_y_mm = 12
plate = Box(length_mm, 30, 5, anchor=Anchor.BOTTOM, name="Plate")
seed = Cylinder(d=6, h=4, anchor=Anchor.BOTTOM).move(
    x=-length_mm / 2 + inset_mm, y=-pitch_y_mm / 2, z=3,
)
tools = seed.rectangular_pattern(count=(2, 2), spacing=(length_mm - 16, pitch_y_mm))
model = plate {operator} tools
"""
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="ordinary_symbolic_grid.py")
        authored = model.to_dict()
        (root,) = model.objects
        assert isinstance(root, ShapeIR)
        boolean = root.geometry
        assert isinstance(boolean, BooleanIR) and boolean.operation == operation
        pattern = boolean.right.geometry
        assert isinstance(pattern, BodyPatternIR) and not pattern.has_feature_source
        assert isinstance(pattern.source.geometry, BodyMoveIR)
        with pytest.raises(ForgeError) as caught:
            ShapeTranslator().translate(model)
        assert caught.value.code == "INVALID_BODY_COPY"
        assert "Body pattern results are terminal outside the supported material tools" in str(caught.value)
        assert caught.value.phase == "backend_translation"
        assert model.to_dict() == authored
        assert not backend.last_commands


@pytest.mark.parametrize("kind", ["terminal", "applied_cut"])
def test_symbolic_grid_existing_routes(kind, native_case, forge_session, native_query):
    """Given: The moved cylinder as an independent grid or exact applied cut.
    When: Generate and change the initial one-member grid after saving.
    Then: Measure each independent body or pocket without ordinary Boolean lowering.
    """
    output, command = native_case(f"symbolic_grid_existing_{kind}")
    design = output / "model.sc"
    source = """
from cbpf import Anchor, Box, Cylinder, Parameter

length_mm = 64
inset_mm = 8
pitch_x_mm = 48
pitch_y_mm = 12
diameter_mm = 6
height_mm = 4
nx = Parameter("nx_count", 1)
ny = Parameter("ny_count", 1)
seed = Cylinder(d=diameter_mm, h=height_mm, anchor=Anchor.BOTTOM).move(
    x=-length_mm / 2 + inset_mm, y=-pitch_y_mm / 2, z=3,
)
"""
    if kind == "terminal":
        source += """
model = seed.rectangular_pattern(count=(nx, ny), spacing=(pitch_x_mm, pitch_y_mm))
"""
    else:
        source += """
plate = Box(length_mm, 30, 5, anchor=Anchor.BOTTOM, name="Plate") - seed
model = plate.rectangular_pattern(seed, count=(nx, ny), spacing=(pitch_x_mm, pitch_y_mm))
"""
    values = {
        "length_mm": 64,
        "inset_mm": 8,
        "pitch_x_mm": 48,
        "pitch_y_mm": 12,
        "diameter_mm": 6,
        "height_mm": 4,
        "nx_count": 1,
        "ny_count": 1,
    }

    def verify(backend):
        length, inset = values["length_mm"], values["inset_mm"]
        dx, dy = values["pitch_x_mm"], values["pitch_y_mm"]
        radius, height = values["diameter_mm"] / 2, values["height_mm"]
        nx, ny = values["nx_count"], values["ny_count"]
        x0, y0 = -length / 2 + inset, -dy / 2
        expected = sorted(
            (x0 + i * dx, y0 + j * dy) for i in range(nx) for j in range(ny)
        )
        bodies = backend.measure()
        if kind == "terminal":
            assert len(bodies) == nx * ny
            stations = []
            for body in bodies:
                assert body.closed
                assert body.volume_mm3 == pytest.approx(math.pi * radius**2 * height)
                x, y = (
                    (body.minimum[i] + body.maximum[i]) / 2 for i in range(2)
                )
                assert body.minimum == pytest.approx((x - radius, y - radius, 3))
                assert body.maximum == pytest.approx((x + radius, y + radius, 3 + height))
                stations.append((x, y))
            for actual, center in zip(sorted(stations), expected, strict=True):
                assert actual == pytest.approx(center, abs=1e-5)
        else:
            (body,) = bodies
            assert body.name == "Plate" and body.closed
            volume = 5 * length * 30 - nx * ny * math.pi * radius**2 * 2
            assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
            assert body.minimum == pytest.approx((-length / 2, -15, 0), abs=1e-5)
            assert body.maximum == pytest.approx((length / 2, 15, 5), abs=1e-5)
            points = [
                (x0 + i * dx + offset, y0 + j * dy, 3 if i < nx and j < ny and offset == 0 else 5)
                for i in range(2)
                for j in range(2)
                for offset in (0, 4)
            ]
            picks = native_query(
                backend,
                "view.pick",
                {
                    "bodies": ["Plate"], "clouds": False,
                    "rays": [
                        {"origin": [x, y, 20], "dir": [0, 0, -1]}
                        for x, y, _ in points
                    ],
                },
            )
            assert picks["frame"] == "rays" and not picks.get("warnings")
            assert len(picks["hits"]) == len(points)
            for hit, expected_point in zip(picks["hits"], points, strict=True):
                assert hit["point"] == pytest.approx(expected_point, abs=1e-5)

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="existing_symbolic_grid.py")
        authored = model.to_dict()
        forge.execute(model)
        assert model.to_dict() == authored
        commands = [item.to_dict() for item in backend.last_commands]
        (pattern,) = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        if kind == "terminal":
            assert "bodies" in pattern["params"] and "features" not in pattern["params"]
        else:
            assert len(pattern["params"]["features"]) == 1
            assert "bodies" not in pattern["params"]
            (combine,) = [row for row in commands if row["command"] == "solid.combine"]
            assert combine["params"]["operation"] == "cut"
        verify(backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("nx_count", 2),
            ("ny_count", 2),
            ("length_mm", 68),
            ("inset_mm", 9),
            ("pitch_x_mm", 50),
            ("pitch_y_mm", 14),
            ("diameter_mm", 7),
            ("height_mm", 5),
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
            forge.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize(
    ("axis", "anchor"),
    [("Axis.X", "CENTER"), ("-Axis.X", "TOP"), ("Axis.Y", "TOP"), ("-Axis.Y", "CENTER")],
)
def test_symbolic_applied_horizontal_anchors(axis, anchor, native_case, forge_session, native_query):
    """Given: A horizontal moved cylinder whose center lies on the stock top.
    When: Apply and repeat it along the XY grid, then edit saved dimensions.
    Then: Measure the half-cylinder volumes, profile heights and signed axis.
    """
    label = axis.replace("-", "negative_").replace(".", "_")
    output, command = native_case(f"symbolic_horizontal_{label}_{anchor}")
    design = output / "model.sc"
    anchor_z = "plate_height_mm + diameter_mm / 2" if anchor == "TOP" else "plate_height_mm"
    source = f"""
from cbpf import Anchor, Axis, Box, Cylinder, Parameter

length_mm = 60
width_mm = 40
plate_height_mm = 5
diameter_mm = 4
height_mm = 6
inset_mm = 10
pitch_x_mm = 24
pitch_y_mm = 16
nx = Parameter("nx_count", 1)
ny = Parameter("ny_count", 1)
plate = Box(length_mm, width_mm, plate_height_mm, anchor=Anchor.BOTTOM, name="Plate")
seed = Cylinder(d=diameter_mm, h=height_mm, axis={axis}, anchor=Anchor.{anchor}).move(
    x=-length_mm / 2 + inset_mm, y=-pitch_y_mm / 2, z={anchor_z},
)
plate = plate + seed
model = plate.rectangular_pattern(seed, count=(nx, ny), spacing=(pitch_x_mm, pitch_y_mm))
"""
    along_x = axis.endswith("X")
    values = {
        "length_mm": 60,
        "width_mm": 40,
        "plate_height_mm": 5,
        "diameter_mm": 4,
        "height_mm": 6,
        "inset_mm": 10,
        "pitch_x_mm": 24,
        "pitch_y_mm": 16,
        "nx_count": 1,
        "ny_count": 1,
    }

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length, width, thickness = (
            values["length_mm"], values["width_mm"], values["plate_height_mm"]
        )
        radius, height = values["diameter_mm"] / 2, values["height_mm"]
        nx, ny = values["nx_count"], values["ny_count"]
        expected = length * width * thickness + nx * ny * math.pi * radius**2 * height / 2
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length / 2, -width / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (length / 2, width / 2, thickness + radius), abs=1e-5
        )
        x0 = -length / 2 + values["inset_mm"]
        y0 = -values["pitch_y_mm"] / 2
        points = []
        for i in range(2):
            for j in range(2):
                cx, cy = x0 + i * values["pitch_x_mm"], y0 + j * values["pitch_y_mm"]
                for offset, rise in ((0, radius), (0.6 * radius, 0.8 * radius), (radius + 1, 0)):
                    x, y = (cx, cy + offset) if along_x else (cx + offset, cy)
                    points.append((x, y, thickness + rise if i < nx and j < ny else thickness))
        observed = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"], "clouds": False,
                "rays": [
                    {"origin": [x, y, 20], "dir": [0, 0, -1]} for x, y, _ in points
                ],
            },
        )
        assert observed["frame"] == "rays" and not observed.get("warnings")
        assert len(observed["hits"]) == len(points)
        for hit, expected_point in zip(observed["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(expected_point, abs=1e-5)

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="horizontal_symbolic_repeat.py")
        authored = model.to_dict()
        forge.execute(model)
        assert model.to_dict() == authored
        commands = [item.to_dict() for item in backend.last_commands]
        (seed,) = [row for row in commands if row["command"] == "solid.cylinder"]
        assert seed["params"]["operation"] == "join"
        assert seed["params"]["targets"] == ["Plate"]
        expected_axis = [-1, 0, 0] if along_x else [0, -1, 0]
        if not axis.startswith("-"):
            expected_axis = axis[-1]
        assert seed["params"]["axis"] == expected_axis
        assert "plate_height_mm" in seed["params"]["base"][2]
        (pattern,) = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        assert len(pattern["params"]["features"]) == 1
        assert "bodies" not in pattern["params"]
        assert not any(
            row["command"] in {"solid.combine", "solid.move"} for row in commands
        )
        verify(backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("nx_count", 2),
            ("ny_count", 2),
            ("length_mm", 66),
            ("width_mm", 44),
            ("inset_mm", 12),
            ("pitch_x_mm", 26),
            ("pitch_y_mm", 18),
            ("plate_height_mm", 6),
            ("diameter_mm", 5),
            ("height_mm", 8),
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
            forge.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
