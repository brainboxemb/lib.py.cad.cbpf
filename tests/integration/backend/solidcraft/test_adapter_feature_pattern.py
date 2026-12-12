"""Repeat exact applied edge modifiers through the SolidCraft adapter."""

import math

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d.hole import Depth, HoleIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, EdgeModifierIR, FeatureMirrorIR
from cbpf.shared.geometry import Anchor, Edges, Plane


@pytest.mark.parametrize("modifier", ["chamfer", "fillet"])
@pytest.mark.verifies("VER-SOLPAT-MODIFIER-EDIT", id="TEST-SOLPAT-MODIFIER-EDIT")
def test_adapter_modifier_pattern_saved_edits(
    modifier, native_case, native_session, native_query
):
    """Given: A plate with a four-hole grid and one modified top rim.
    When: Repeat only the exact modifier, save, reopen and edit dimensions.
    Then: All four top rims regenerate; the original sharp bottom rims remain.
    """
    _exercise_modifier_pattern(
        modifier, False, native_case, native_session, native_query
    )


@pytest.mark.parametrize("modifier", ["chamfer", "fillet"])
@pytest.mark.verifies(
    "VER-SOLPAT-GROUP-RECTANGULAR", id="TEST-SOLPAT-GROUP-RECTANGULAR"
)
def test_adapter_grouped_pattern_saved_edits(
    modifier, native_case, native_session, native_query
):
    """Given: A through hole with a modified top rim.
    When: Repeat both operations together and edit saved parameters.
    Then: One closed plate has the four exact modified bores.
    """
    _exercise_modifier_pattern(
        modifier, True, native_case, native_session, native_query
    )


@pytest.mark.parametrize("modifier", ["chamfer", "fillet"])
@pytest.mark.verifies("VER-FMIRROR-GEOMETRY", id="TEST-FMIRROR-GEOMETRY")
def test_adapter_direct_feature_mirror(
    modifier, native_case, native_session, native_query
):
    """Given: A through hole with an upper rim modification.
    When: Mirror both operations in the owner YZ plane and edit the saved model.
    Then: Retain one plate, two exact modified upper rims and sharp lower rims.
    """
    output, command = native_case(f"adapter_{modifier}_feature_mirror")
    values = {
        "thickness_mm": 8,
        "diameter_mm": 6,
        "modifier_mm": 0.5,
        "pitch_x_mm": 40,
        "pitch_y_mm": 30,
    }
    parameters = {
        name: ParameterIR(name, LiteralIR(values[name]), "mm")
        for name in ("thickness_mm", "diameter_mm", "modifier_mm")
    }
    thickness = parameters["thickness_mm"]
    diameter = parameters["diameter_mm"]
    base = ShapeIR(BoxIR(80, 60, thickness), anchor=Anchor.BOTTOM, name="Plate")
    bore = ShapeIR(
        HoleIR(base, diameter, Depth.THROUGH_ALL, (-20, -15, thickness), (0, 0, -1))
    )
    seed = ShapeIR(
        EdgeModifierIR(
            bore,
            parameters["modifier_mm"],
            Edges("points", points=((-17, -15, 8),)),
            kind=modifier,
        ),
        operation_name="BoreModifier",
    )
    model = ModelIR((ShapeIR(FeatureMirrorIR(seed, Plane.YZ, (1, 0))),))
    design = output / "model.sc"
    stations = {(-20, -15), (20, -15)}
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        assert executed.created_bodies == ("Plate",)
        commands = [c.to_dict() for c in backend.last_commands]
        (mirror,) = [c for c in commands if c["command"] == "solid.mirror"]
        (edge,) = [c for c in commands if c["command"] == f"solid.{modifier}"]
        assert mirror["params"] == {
            "features": [
                _observed_feature(backend, native_query, "solid.hole"),
                edge["params"]["name"],
            ],
            "plane": "YZ",
        }
        assert not any(c["command"] == "solid.remove" for c in commands)
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        _verify(
            backend,
            native_query,
            values,
            modifier,
            holes=2,
            modified=2,
            stations=stations,
        )
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify(
            backend,
            native_query,
            values,
            modifier,
            holes=2,
            modified=2,
            stations=stations,
        )
        for name, value in (
            ("diameter_mm", 7),
            ("thickness_mm", 10),
            ("modifier_mm", 0.7),
            ("modifier_mm", 0.5),
            ("thickness_mm", 8),
            ("diameter_mm", 6),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify(
                backend,
                native_query,
                values,
                modifier,
                holes=2,
                modified=2,
                stations=stations,
            )


def _exercise_modifier_pattern(
    modifier, combined, native_case, native_session, native_query
):
    mode = "group" if combined else "single"
    output, command = native_case(f"adapter_{modifier}_{mode}_pattern")
    values = {
        "thickness_mm": 8,
        "diameter_mm": 6,
        "modifier_mm": 0.5,
        "pitch_x_mm": 40,
        "pitch_y_mm": 30,
    }
    parameters = {
        name: ParameterIR(name, LiteralIR(value), "mm")
        for name, value in values.items()
    }
    thickness = parameters["thickness_mm"]
    diameter = parameters["diameter_mm"]
    size = parameters["modifier_mm"]
    spacing = (parameters["pitch_x_mm"], parameters["pitch_y_mm"])
    base = ShapeIR(BoxIR(80, 60, thickness), anchor=Anchor.BOTTOM, name="Plate")
    bore = ShapeIR(
        HoleIR(base, diameter, Depth.THROUGH_ALL, (-20, -15, thickness), (0, 0, -1))
    )
    grid = bore if combined else _grid(bore, spacing, source_step=0)
    seed = ShapeIR(
        EdgeModifierIR(
            grid, size, Edges("points", points=((-17, -15, 8),)), kind=modifier
        ),
        operation_name="BoreModifier",
    )
    selectors = {"operation_refs": (0, 1)} if combined else {"operation_ref": 0}
    model = ModelIR((_grid(seed, spacing, **selectors),))
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        assert executed.created_bodies == ("Plate",)
        commands = [c.to_dict() for c in backend.last_commands]
        (operation,) = [c for c in commands if c["command"] == f"solid.{modifier}"]
        grids = [
            c["params"] for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        assert all("bodies" not in grid for grid in grids)
        if combined:
            (group,) = grids
            assert group["features"] == [
                _observed_feature(backend, native_query, "solid.hole"),
                operation["params"]["name"],
            ]
        else:
            hole_grid, modifier_grid = grids
            assert modifier_grid["features"] == [operation["params"]["name"]]
            assert hole_grid["features"] != modifier_grid["features"]
        _verify(backend, native_query, values, modifier)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify(backend, native_query, values, modifier)
        for name, value in (
            ("pitch_x_mm", 36),
            ("pitch_y_mm", 27),
            ("diameter_mm", 7),
            ("thickness_mm", 10),
            ("modifier_mm", 0.7),
            ("modifier_mm", 0.5),
            ("thickness_mm", 8),
            ("diameter_mm", 6),
            ("pitch_y_mm", 30),
            ("pitch_x_mm", 40),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify(backend, native_query, values, modifier)
        backend.save(output / "restored.sc")
        native_query(backend, "doc.open", {"path": str(output / "restored.sc")})
        _verify(backend, native_query, values, modifier)


def _grid(source, spacing, **selectors):
    return ShapeIR(
        BodyPatternIR(
            source,
            "rectangular",
            (2, 2),
            spacing,
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            **selectors,
        )
    )


def _observed_feature(backend, query, command):
    (request,) = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == command
    ]
    (response,) = [
        row["response"]
        for row in backend.trace
        if row.get("response", {}).get("id") == request["id"]
    ]
    identity = backend._payload(response["result"])["feature"]
    return query(backend, "timeline.inspect", {"feature": identity})["name"]


def _verify(backend, query, values, modifier, *, holes=4, modified=4, stations=None):
    thickness = values["thickness_mm"]
    radius = values["diameter_mm"] / 2
    distance = values["modifier_mm"]
    px, py = values["pitch_x_mm"], values["pitch_y_mm"]
    (body,) = backend.measure()
    assert body.name == "Plate" and body.closed
    assert body.minimum == pytest.approx((-40, -30, 0), abs=1e-6)
    assert body.maximum == pytest.approx((40, 30, thickness), abs=1e-6)
    if modifier == "chamfer":
        removal = math.pi * distance**2 * (radius + distance / 3)
    else:
        # Revolve the square-minus-quarter-circle cross section. Its area
        # and radial first moment give the volume by Pappus's theorem.
        area = distance**2 * (1 - math.pi / 4)
        moment = distance**3 * (5 / 6 - math.pi / 4)
        removal = 2 * math.pi * (radius * area + moment)
    expected = (
        80 * 60 * thickness
        - holes * math.pi * radius**2 * thickness
        - modified * removal
    )
    assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
    faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
    bores = {
        f["name"]: tuple(round(v, 6) for v in f["cylinder"]["origin"][:2])
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(radius)
    }
    if stations is None:
        stations = (
            {(-20, -15)}
            if holes == 1
            else {(-20 + i * px, -15 + j * py) for i in range(2) for j in range(2)}
        )
    assert len(bores) == holes and set(bores.values()) == stations
    modified_stations = (
        stations if holes == modified else ({(-20, -15)} if modified == 1 else set())
    )
    for f in faces:
        if f["name"] in bores:
            height = thickness - (
                distance if bores[f["name"]] in modified_stations else 0
            )
            assert f["area"] == pytest.approx(2 * math.pi * radius * height)
    if modifier == "chamfer":
        cones = [f for f in faces if f.get("cone")]
        assert len(cones) == modified
        assert {
            tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones
        } == modified_stations
    edges = query(backend, "model.edges", {"body": "Plate"})["edges"]
    names = {f["name"] for f in faces}
    rings = [(adjacent_faces(e["name"], names), e["length"]) for e in edges]
    (top,) = [
        f["name"]
        for f in faces
        if f.get("plane_normal") == pytest.approx([0, 0, 1], abs=1e-9)
    ]
    (bottom,) = [
        f["name"]
        for f in faces
        if f.get("plane_normal") == pytest.approx([0, 0, -1], abs=1e-9)
    ]
    for bore, center in bores.items():
        (lower,) = [length for pair, length in rings if pair == {bore, bottom}]
        assert lower == pytest.approx(2 * math.pi * radius)
        if center in modified_stations:
            # Associate each larger top ring with its original bore through
            # the intervening chamfer/fillet face, not a guessed face label.
            (blend,) = [
                next(iter(pair - {bore}))
                for pair, length in rings
                if pair
                and len(pair) == 2
                and bore in pair
                and bottom not in pair
                and length == pytest.approx(2 * math.pi * radius)
            ]
            assert blend not in {top, bottom} and blend not in bores
            (upper,) = [length for pair, length in rings if pair == {blend, top}]
            assert upper == pytest.approx(2 * math.pi * (radius + distance))
        else:
            (upper,) = [length for pair, length in rings if pair == {bore, top}]
            assert upper == pytest.approx(2 * math.pi * radius)
