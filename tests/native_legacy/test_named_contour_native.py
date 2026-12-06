"""Native named picks against independent geometry evidence."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from cbpf import (
    ArcTo,
    Axis,
    Close,
    Cylinder,
    Direction,
    Edges,
    Faces,
    ForgeError,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Polygon2D,
    Sketch,
    Start,
)
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize("plane", [Plane.XY, Plane.XZ])
@pytest.mark.parametrize("kind", ["vertex", "profile"])
def test_named_edges(plane, kind):
    output, command = _runtime(f"named_{plane.value}_{kind}")
    v = -40 if plane is Plane.XZ else 40
    with Sketch(plane=plane) as sketch:
        Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, v)), ("d", (0, v))])
    body = sketch.extrude(15, dir=Direction.BOTH)
    if kind == "vertex":
        model = body.fillet(2, edges=Edges.from_vertices(body.vertices["b"]))
        removed = 15 * 4 * (1 - math.pi / 4)
    else:
        model = body.chamfer(1, edges=Edges.from_profile("a", sides="both"))
        removed = 60
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx(60 * 40 * 15 - removed)
        forge.save(output / "model.sc")


def test_consumer_corner_bracket_named_chain():
    output, command = _runtime("named_corner_bracket")
    with Sketch(plane=Plane.XZ) as sketch:
        Polygon2D(
            [
                ("inside", (0, 0)),
                ("tip", (60, 0)),
                ("o_tip", (60, 12)),
                ("o_top", (-12, 12)),
                ("o_back", (-12, -60)),
                ("v_tip", (0, -60)),
            ]
        )
    body = sketch.extrude(24, dir=Direction.BOTH)
    body = body.fillet(4, edges=Edges.from_vertices("inside"))
    model = body.chamfer(1, edges=Edges.from_profile("o_*"))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.minimum == pytest.approx((-12, -12, -60))
        assert actual.maximum == pytest.approx((60, 12, 12))
        forge.save(output / "model.sc")


@pytest.mark.parametrize("kind", ["arc", "rounded", "trimmed"])
def test_profile_survives_native_curve_geometry(kind):
    output, command = _runtime("named_profile_" + kind)
    if kind == "arc":
        body = Path2D(
            [
                Start(0, 0),
                LineTo(20, 0, name="base"),
                ArcTo(end=(0, 0), through=(10, 10), name="curve"),
                Close(),
            ]
        ).extrude(15)
        names = ("curve",)
    else:
        body = Polygon2D(
            [
                ("a", (0, 0, 3) if kind == "rounded" else (0, 0)),
                ("b", (60, 0)),
                ("c", (60, 40)),
                ("d", (0, 40)),
            ]
        ).extrude(15)
        if kind == "trimmed":
            body = body.fillet(3, edges=Edges.from_vertices("a"))
        names = ("fillet_a",) if kind == "rounded" else ("a",)
    model = body.chamfer(1, edges=Edges.from_profile(*names))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed and actual.volume_mm3 > 0
        forge.save(output / "model.sc")


def test_public_named_edge_reopens_and_follows_width():
    output, command = _runtime("named_public_edit")
    width = Parameter("width_mm", 60)
    profile = Polygon2D(
        [("a", (0, 0)), ("b", (width, 0)), ("c", (width, 40)), ("d", (0, 40))]
    )
    model = profile.extrude(15)
    model = model.fillet(2, edges=Edges.from_vertices("b"))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "width_mm", "expression": 80}
        )
        assert changed["errors"] == []
        (actual,) = fresh.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx(
            (80 * 40 - 4 * (1 - math.pi / 4)) * 15
        )
        fresh.save(output / "edited.sc")


@pytest.mark.parametrize("history", ["move", "rotate", "cut", "rename"])
def test_named_material_history(history):
    output, command = _runtime("named_history_" + history)
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    volume = 60 * 40 * 15
    if history == "move":
        body = body.move(10, -20, 7)
    elif history == "rotate":
        body = body.rotate(Axis.Y, 45)
    elif history == "cut":
        body = body - Cylinder(d=8, h=30).move(30, 20, 7.5)
        volume -= math.pi * 16 * 15
    else:
        body = body.rename("NamedPlate")
    assert body.vertices.names == ("a", "b", "c", "d")
    model = body.fillet(2, edges=Edges.from_vertices(body.vertices["b"]))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx(volume - 60 * (1 - math.pi / 4))
        (modifier,) = [
            c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)
        ]
        assert len(modifier.references) == 1
        forge.save(output / "model.sc")


def test_removed_vertex_fails_closed():
    output, command = _runtime("named_removed_vertex")
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    body = body.fillet(2, edges=Edges.from_vertices("b"))
    model = body.fillet(1, edges=Edges.from_vertices("b"))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge, pytest.raises(ForgeError, match="surviving exact edge"):
        forge.execute(ModelIR((model.to_ir(),)))
    modifiers = [c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)]
    assert len(modifiers) == 1


def test_wall_hook_derived_edge_history():
    expected = _wall_hook_derived_edge_history("points")
    actual = _wall_hook_derived_edge_history("named")
    assert actual == pytest.approx(expected)


def _wall_hook_derived_edge_history(mode):
    output, command = _runtime("named_wall_hook_" + mode)
    world = (
        ("back_lower", (0, 0)),
        ("diagonal_lower", (6, 0)),
        ("diagonal_upper", (32, 26)),
        ("outer_tip_upper", (32, 42)),
        ("inner_tip_upper", (26, 42)),
        ("inner_tip_lower", (26, 32)),
        ("inner_back_corner", (6, 32)),
        ("back_upper_inner", (6, 57)),
        ("back_upper_outer", (0, 57)),
    )
    with Sketch("Wall hook outline", plane=Plane.XZ) as outline:
        Polygon2D([(name, (x, z)) for name, (x, z) in world])
    body = outline.extrude(15, dir=Direction.BOTH)
    selection = (
        Edges.from_vertices(*body.vertices.names)
        if mode == "named"
        else [(x, 0, z) for _, (x, z) in world]
    )
    body = body.fillet(2, edges=selection)
    diagonal = 6 * math.sqrt(2)
    window = ((6, diagonal), (26 - (diagonal - 6), 26), (6, 26))
    with Sketch("Wall hook window", plane=Plane.XZ) as sketch:
        Polygon2D([(x, z) for x, z in window])
    body = body - sketch.extrude(15, dir=Direction.BOTH)
    body = body.fillet(2, edges=[(x, 0, z) for x, z in window])
    model = body.chamfer(1.5, edges=Edges.from_faces(Faces.FRONT, Faces.BACK))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    try:
        with forge:
            forge.execute(ModelIR((model.to_ir(),)))
            (actual,) = forge.measure()
            assert actual.closed
            assert actual.minimum == pytest.approx((0, -7.5, 0))
            assert actual.maximum == pytest.approx((32, 7.5, 57))
            assert 0 < actual.volume_mm3 < 15 * 32 * 57
            modifiers = [
                c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)
            ]
            assert len(modifiers) == 3
            if mode == "named":
                assert len(modifiers[0].references) == len(world)
            _verify_wall_hook_edges(backend, modifiers, world, mode)
            forge.save(output / "model.sc")
            return actual.volume_mm3
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _verify_wall_hook_edges(backend, modifiers, world, mode):
    """Match bound edges to the independently authored outline and planes."""
    observations = _observed_modifier_edges(backend)
    assert len(observations) == 3
    if mode == "named":
        first = observations[0]
        assert first is not None
        expected = set()
        for _, (x, z) in world:
            matches = [
                edge["index"]
                for edge in first
                if all(
                    _near(point[0], x) and _near(point[2], z)
                    for point in (edge["start"], edge["end"])
                )
                and all(
                    _near(actual, wanted)
                    for actual, wanted in zip(
                        sorted((edge["start"][1], edge["end"][1])),
                        (-7.5, 7.5),
                        strict=True,
                    )
                )
            ]
            assert len(matches) == 1
            expected.update(matches)
        assert set(modifiers[0].references) == expected
    perimeter = observations[-1]
    assert perimeter is not None
    expected = set()
    for edge in perimeter:
        points = (edge.get("start"), edge.get("mid"), edge.get("end"))
        if all(isinstance(point, list) and len(point) == 3 for point in points):
            if any(
                all(_near(point[1], y) for point in points) for y in (-7.5, 7.5)
            ):
                expected.add(edge["index"])
    assert expected
    assert len(modifiers[-1].references) == len(expected)
    assert set(modifiers[-1].references) == expected


def _observed_modifier_edges(backend):
    """Recover only edge observations since the preceding solid mutation."""
    requests = set()
    edges = None
    observations = []
    for entry in backend.trace:
        request = entry.get("request", {})
        arguments = request.get("params", {}).get("arguments", {})
        command = arguments.get("command", "")
        if command == "model.edges":
            requests.add(request["id"])
        elif command.startswith("solid."):
            if command in {"solid.fillet", "solid.chamfer"}:
                observations.append(edges)
            edges = None
        response = entry.get("response", {})
        if response.get("id") in requests and "result" in response:
            edges = backend._payload(response["result"])["edges"]
            requests.remove(response["id"])
    return observations


def _near(actual, expected):
    return math.isclose(actual, expected, abs_tol=1e-6, rel_tol=0)
