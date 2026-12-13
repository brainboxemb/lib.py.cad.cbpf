"""Research the actual parameter-dependent Path2D profile used by the clamp."""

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


@pytest.mark.parametrize("kind", ["socket", "key"])
@pytest.mark.parametrize("owned", [False, True])
def test_clamp_parametric_path_draft(owned, kind, native_case, forge_session, native_query):
    """Given: The clamp's named straight Path2D profile and dimension expressions.
    When: Draft its actual sides and independently edit dimensions after reopen.
    Then: The closed volume, section coordinates and fixed planes match each state.
    """
    output, command = native_case(f"draft_parametric_path_{kind}_{owned}")
    design = output / "model.sc"
    values = dict(width_mm=60, thickness_mm=10, wall_mm=3, margin_mm=6,
                  pitch_mm=20, ratio=0.1, land_mm=0.5)

    owner_id = None

    def verify(backend):
        if owner_id is not None:
            tree = native_query(backend, "component.list", {})
            (owner,) = [row for row in tree["components"] if row["id"] == owner_id]
            assert owner["bodies"] == ["Tool"]
        outer = values["width_mm"] / 2 + 0.2 + values["wall_mm"]
        inner = values["width_mm"] / 2 - values["margin_mm"]
        frame_top = values["thickness_mm"] + values["wall_mm"]
        center = -values["pitch_mm"]
        ratio = values["ratio"]
        flank = ratio * math.sqrt(1.25)
        if kind == "socket":
            outer += 1
            inner -= 2
            bottom = values["thickness_mm"] - 0.1
            top = frame_top + 1
            length = outer - inner
            upper = 2.1
            lower = upper + (top - bottom) * 0.5
            expected = length * (top - bottom) * (lower + upper)
            expected += (top - bottom) * length**2 * flank
        else:
            bottom = values["thickness_mm"] + 0.2
            top = frame_top + 0.5
            shoulder = frame_top - 1.5 * values["land_mm"]
            neck = 2.1 + (1 + values["land_mm"]) * 0.5 - 0.1
            foot = neck + (shoulder - bottom) * 0.5
            length = outer - inner
            delta, c = foot - neck, flank - ratio
            expected = (
                2 * (top - bottom) * (neck * length + ratio * length**2 / 2)
                + (delta**2 * length + delta * c * length**2 + c**2 * length**3 / 3)
                / 0.5
            )
        (body,) = backend.measure()
        assert body.name == "Tool" and body.closed
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum[0] == pytest.approx(inner, abs=1e-5)
        assert body.maximum[0] == pytest.approx(outer, abs=1e-5)
        assert body.minimum[2] == pytest.approx(bottom, abs=1e-5)
        assert body.maximum[2] == pytest.approx(top, abs=1e-5)
        samples = []
        for fraction in (0.1, 0.5, 0.9):
            d = fraction * length
            x = outer - d
            if kind == "socket":
                heights = [bottom + 0.2, (top + bottom) / 2, top - 0.2]
            else:
                shoulder_at_x = shoulder + (flank - ratio) * d / 0.5
                heights = [bottom + 0.1, shoulder_at_x - 0.05,
                           shoulder_at_x + 0.05, top - 0.1]
            for z in heights:
                if kind == "socket":
                    half = upper + (top - z) * 0.5 + d * flank
                else:
                    half = max(neck + ratio * d, foot + flank * d - 0.5 * (z - bottom))
                for sign in (-1, 1):
                    samples.append((x, z, sign, half))
        hits = native_query(
            backend,
            "view.pick",
            {"bodies": ["Tool"], "clouds": False,
             "rays": [
                 {"origin": [x, center + sign * 20, z], "dir": [0, -sign, 0]}
                 for x, z, sign, _ in samples
             ]},
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, z, sign, half) in zip(hits, samples, strict=True):
            assert hit["point"] == pytest.approx([x, center + sign * half, z], abs=1e-5)

    with forge_session(output, command, "initial-session.json") as (forge, backend):
        geometry = _SOCKET if kind == "socket" else _KEY
        if owned:
            geometry = (
                "from cbpf import Component\nwith Component(\"Owner\") as owner:\n"
                + indent(geometry.strip() + "\n", "    ")
                + "\nmodel = owner\n"
            )
        model = forge.load_model(_BASE + geometry, filename=f"{kind}.py")
        result = forge.execute(model)
        if owned:
            (owner,) = result.created_components
            assert owner.name == "Owner" and owner.bodies == ("Tool",)
            owner_id = owner.component
        commands = [item.to_dict() for item in backend.last_commands]
        (draft,) = [row for row in commands if row["command"] == "solid.draft"]
        assert draft["params"]["body"] == "Tool"
        assert len(set(draft["params"]["faces"])) == (2 if kind == "socket" else 4)
        verify(backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [("width_mm", 64), ("thickness_mm", 12), ("wall_mm", 3.5),
                 ("pitch_mm", 18), ("ratio", 0.08), ("margin_mm", 7)]
        if kind == "key":
            edits.append(("land_mm", 0.6))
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
