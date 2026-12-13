"""Verify drafted applied rows with real parameter-dependent clamp profiles."""

import math
from textwrap import indent

import pytest

_BASE = """
from cbpf import Axis, Close, Direction, Down, Left, LineTo, Parameter, Path2D
from cbpf import Plane, Right, Sketch, Start, Up, cadmath

width_mm = Parameter("width_mm", 60)
thickness_mm = Parameter("thickness_mm", 10)
wall_mm = Parameter("wall_mm", 3)
margin_mm = Parameter("margin_mm", 6)
pitch_mm = Parameter("pitch_mm", 20)
ratio = Parameter("ratio", 0.1)
outer = width_mm / 2 + 0.2 + wall_mm
inner = width_mm / 2 - margin_mm
frame_top = thickness_mm + wall_mm
center = -pitch_mm
"""

_SOCKET = """
outer = outer + 1
inner = inner - 2
bottom = thickness_mm - 0.1
top = frame_top + 1
upper_half = 2.1
lower_half = upper_half + (top - bottom) * 0.5
with Sketch("Socket", plane=Plane.YZ, offset=outer) as section:
    Path2D([
        Start(center - lower_half, bottom),
        Right(2 * lower_half, name="bottom"),
        LineTo(center + upper_half, top, name="right_flank"),
        Left(2 * upper_half, name="top"),
        Close(name="left_flank"),
    ])
body = section.extrude(outer - inner, dir=Direction.NEGATIVE, name="Tool")
model = body.draft(
    -cadmath.atan(ratio),
    faces=(body.segments["right_flank"], body.segments["left_flank"]),
    neutral_plane=Plane.YZ.move(x=outer),
    pull=-Axis.X,
)
"""

_KEY = """
land_mm = Parameter("land_mm", 0.5)
bottom = thickness_mm + 0.2
shoulder = frame_top - 1.5 * land_mm
top = frame_top + 0.5
neck = 2.1 + (1 + land_mm) * 0.5 - 0.1
foot = neck + (shoulder - bottom) * 0.5
with Sketch("Key", plane=Plane.YZ, offset=outer) as section:
    Path2D([
        Start(center - foot, bottom),
        Right(2 * foot, name="bottom"),
        LineTo(center + neck, shoulder, name="right_flank"),
        Up(top - shoulder, name="right_neck"),
        Left(2 * neck, name="top"),
        Down(top - shoulder, name="left_neck"),
        Close(name="left_flank"),
    ])
body = section.extrude(outer - inner, dir=Direction.NEGATIVE, name="Tool")
model = body.draft(
    -cadmath.atan(ratio),
    faces=(
        body.segments["right_flank"], body.segments["right_neck"],
        body.segments["left_neck"], body.segments["left_flank"],
    ),
    neutral_plane=Plane.YZ.move(x=outer),
    pull=-Axis.X,
)
"""


@pytest.mark.verifies("VER-DRAFT-REPEAT-PUBLIC", id="TEST-DRAFT-REPEAT-PUBLIC")
@pytest.mark.parametrize("kind", ["socket", "key"])
def test_public_drafted_tool_repeat(kind, native_case, forge_session, native_query):
    """Given: A named drafted clamp profile and representative receiver.
    When: Apply, repeat and (for the cut) mirror it, then edit saved parameters.
    Then: The receiver alone survives with independently predicted geometry.
    """
    output, command = native_case(f"public_drafted_tool_repeat_{kind}")
    design = output / "model.sc"
    values = dict(
        width_mm=60,
        thickness_mm=10,
        wall_mm=3,
        margin_mm=6,
        pitch_mm=20,
        ratio=0.1,
        land_mm=0.5,
        repeat_count=3,
    )
    geometry = (_SOCKET if kind == "socket" else _KEY).replace(
        "model = body.draft(", "tool = body.draft("
    )
    geometry += """
count = Parameter("repeat_count", 3)
spacing = 2 * pitch_mm / (count - 1)
"""
    if kind == "socket":
        geometry += """
stock = Box(2 * (outer - 1), 56, 6, name="Stock").move(z=frame_top - 3)
stock = stock - tool
stock = stock.linear_pattern(tool, count=count, spacing=spacing, direction=Axis.Y)
model = stock.mirror(Plane.YZ, source=[tool, stock])
"""
    else:
        geometry += """
stock = Box(wall_mm, 54, 5.2, name="Stock").move(
    x=outer-wall_mm/2, z=frame_top+2.6
)
stock = stock + tool
model = stock.linear_pattern(tool, count=count, spacing=spacing, direction=Axis.Y)
"""
    source = (
        _BASE
        + 'from cbpf import Box, Component\nwith Component("Owner") as owner:\n'
        + indent(geometry.strip() + "\n", "    ")
        + "\nmodel = owner\n"
    )
    owner_id = None

    def verify(backend):
        tree = native_query(backend, "component.list", {})
        (owner,) = [row for row in tree["components"] if row["id"] == owner_id]
        assert owner["bodies"] == ["Stock"]
        wall = values["wall_mm"]
        outer = values["width_mm"] / 2 + 0.2 + wall
        inner = values["width_mm"] / 2 - values["margin_mm"]
        frame_top = values["thickness_mm"] + wall
        pitch = values["pitch_mm"]
        count = values["repeat_count"]
        ratio = values["ratio"]
        flank = ratio * math.sqrt(1.25)
        samples = []
        if kind == "socket":
            stock_outer = outer
            outer += 1
            inner -= 2
            bottom = values["thickness_mm"] - 0.1
            top = frame_top + 1
            depth = stock_outer - inner
            height = frame_top - bottom
            mean_z = (frame_top + bottom) / 2
            mean_d = outer - (inner + stock_outer) / 2
            cut_volume = (
                2 * depth * height * (2.1 + (top - mean_z) * 0.5 + mean_d * flank)
            )
            expected = 2 * stock_outer * 56 * 6 - 2 * count * cut_volume
            minimum = [-stock_outer, -28, frame_top - 6]
            maximum = [stock_outer, 28, frame_top]
            for fraction in (0.1, 0.5, 0.9):
                x = inner + fraction * depth
                for z in (bottom + 0.2, mean_z, frame_top - 0.2):
                    half = 2.1 + (top - z) * 0.5 + (outer - x) * flank
                    for x_sign in (-1, 1):
                        samples.append((x_sign * x, z, half))
        else:
            bottom = values["thickness_mm"] + 0.2
            top = frame_top + 0.5
            shoulder = frame_top - 1.5 * values["land_mm"]
            neck = 2.1 + (1 + values["land_mm"]) * 0.5 - 0.1
            foot = neck + (shoulder - bottom) * 0.5
            length = outer - inner
            delta, c = foot - neck, flank - ratio
            key_volume = (
                2 * (top - bottom) * (neck * length + ratio * length**2 / 2)
                + (delta**2 * length + delta * c * length**2 + c**2 * length**3 / 3)
                / 0.5
            )
            overlap = neck * wall + ratio * wall**2 / 2
            expected = wall * 54 * 5.2 + count * (key_volume - overlap)
            minimum = [inner, -27, bottom]
            maximum = [outer, 27, frame_top + 5.2]
            for fraction in (0.1, 0.5, 0.9):
                d = fraction * length
                x = outer - d
                shoulder_at_x = shoulder + c * d / 0.5
                for z in (
                    bottom + 0.1,
                    shoulder_at_x - 0.05,
                    shoulder_at_x + 0.05,
                    frame_top - 0.05,
                ):
                    half = max(neck + ratio * d, foot + flank * d - 0.5 * (z - bottom))
                    samples.append((x, z, half))
        (body,) = backend.measure()
        assert body.name == "Stock" and body.closed
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx(minimum, abs=1e-5)
        assert body.maximum == pytest.approx(maximum, abs=1e-5)
        rays, points = [], []
        for i in range(count):
            center = -pitch + i * 2 * pitch / (count - 1)
            for x, z, half in samples:
                for sign in (-1, 1):
                    origin = center if kind == "socket" else center + sign * 7
                    direction = sign if kind == "socket" else -sign
                    rays.append({"origin": [x, origin, z], "dir": [0, direction, 0]})
                    points.append([x, center + sign * half, z])
        hits = native_query(
            backend, "view.pick", {"bodies": ["Stock"], "clouds": False, "rays": rays}
        )["hits"]
        assert len(hits) == len(points)
        for hit, point in zip(hits, points, strict=True):
            assert hit["point"] == pytest.approx(point, abs=1e-5)

    with forge_session(output, command, "initial-session.json") as (forge, backend):
        result = forge.execute(forge.load_model(source, filename=f"{kind}.py"))
        (owner,) = result.created_components
        assert owner.name == "Owner" and owner.bodies == ("Stock",)
        owner_id = owner.component
        verify(backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [
            ("repeat_count", 2),
            ("pitch_mm", 18),
            ("ratio", 0.08),
            ("width_mm", 64),
            ("thickness_mm", 12),
            ("wall_mm", 3.5),
        ]
        edits.extend((name, values[name]) for name, _ in list(edits))
        for name, value in edits:
            change = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert change["errors"] == [], (name, change)
            values[name] = value
            verify(backend)
            forge.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
