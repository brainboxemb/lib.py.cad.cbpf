"""Native tests of public edge selectors, independent of raw topology probes."""

import json
import math
from itertools import combinations

import pytest

from cbpf import Anchor, Axis, Box, Cylinder, Edges, Parameter, Vector
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR

_CARDINALS = (
    Anchor.LEFT,
    Anchor.RIGHT,
    Anchor.FRONT,
    Anchor.BACK,
    Anchor.TOP,
    Anchor.BOTTOM,
)
_PAIRS = [
    a + b
    for a, b in combinations(_CARDINALS, 2)
    if sum(x * y for x, y in zip(a.vector, b.vector)) == 0
]


@pytest.mark.parametrize("pair", _PAIRS)
def test_public_cardinal_pair(pair, native_case):
    """Given: A box and a pair of cardinal planes.
    When: Apply a radius-one fillet to their shared edge.
    Then: The exact edge is bound and the analytic volume is preserved.
    """
    output, command = native_case("fillet_pair_" + pair.value)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = Box(80, 50, 15).fillet(1, edges=pair)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        length = (80, 50, 15)[pair.vector.index(0)]
        assert body.closed
        assert body.volume_mm3 == pytest.approx(
            80 * 50 * 15 - length * (1 - math.pi / 4)
        )
        _assert_picks(backend, 1, pair.value)
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.parametrize(
    "case,selector,expected",
    [
        ("vertical", Edges.VERTICAL, 4),
        ("horizontal", Edges.HORIZONTAL, 8),
        ("all", Edges.ALL, 12),
        ("parallel_x", Edges.parallel(Axis.X), 4),
        ("rotated", Edges.VERTICAL, 4),
        ("diagonal", Edges.parallel(Vector(1, 1, 0)), 4),
        ("cylinder", Edges.HORIZONTAL, 2),
        ("drilled", Edges.HORIZONTAL, 10),
    ],
)
def test_public_edge_groups(case, selector, expected, native_case):
    """Given: An authored solid with an edge group selector.
    When: Apply a radius-one fillet to the group.
    Then: Exactly the expected edges are bound and the solid remains closed.
    """
    output, command = native_case("fillet_group_" + case)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    seed = Box(80, 50, 15)
    volume = 80 * 50 * 15
    if case == "rotated":
        seed = seed.rotate(Axis.X, 90)
    elif case == "diagonal":
        seed = seed.rotate(Axis.Z, 45)
    elif case == "cylinder":
        seed = Cylinder(d=20, h=15)
        volume = math.pi * 100 * 15
    elif case == "drilled":
        seed = seed - Cylinder(d=12, h=30)
        volume -= math.pi * 36 * 15
    model = seed.fillet(1, edges=selector)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        assert body.closed and 0 < body.volume_mm3 < volume
        _assert_picks(backend, expected, case)
        if case in ("vertical", "parallel_x", "rotated", "diagonal"):
            length = {"vertical": 15, "parallel_x": 80, "rotated": 50, "diagonal": 80}[
                case
            ]
            assert body.volume_mm3 == pytest.approx(
                volume - 4 * length * (1 - math.pi / 4)
            )
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def test_edge_binding_survives_upstream_dimension_edit(native_case, native_query):
    """Given: A saved box with a parameterized height and a cardinal fillet.
    When: Reopen the model and edit the source height twice.
    Then: The original edge binding and the analytic edited volumes agree.
    """
    output, command = native_case("fillet_pair_source_edit")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    height = Parameter("height_mm", 15)
    model = Box(80, 50, height).fillet(1, edges=Anchor.FRONT + Anchor.LEFT)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        _assert_picks(backend, 1, "front_left")
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for height_mm in (25, 10):
            changed = native_query(
                reopened,
                "parameters.change",
                {
                    "name": "height_mm",
                    "expression": height_mm,
                },
            )
            assert changed["errors"] == []
            (body,) = fresh.measure()
            assert body.closed
            assert body.volume_mm3 == pytest.approx(
                height_mm * (80 * 50 - (1 - math.pi / 4))
            )
        fresh.save(output / "edited.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _assert_picks(backend, count, case):
    (modifier,) = [
        c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)
    ]
    assert len(modifier.references) == count
    assert len(set(modifier.references)) == count

    edges = _pre_fillet_edges(backend)
    assert set(modifier.references) == {
        edge["index"] for edge in edges if _matches_selection(edge, case)
    }


def _pre_fillet_edges(backend):
    """Use only the recorded topology between the last solid edit and fillet."""
    pending = set()
    observed = None
    for entry in backend.trace:
        request = entry.get("request", {})
        args = request.get("params", {}).get("arguments", {})
        command = args.get("command", "")
        if command == "model.edges":
            pending.add(request["id"])
        elif command == "solid.fillet":
            assert observed is not None
            return observed
        elif command.startswith("solid."):
            observed = None
            pending.clear()
        response = entry.get("response", {})
        if response.get("id") in pending and "result" in response:
            observed = backend._payload(response["result"])["edges"]
            pending.remove(response["id"])
    pytest.fail("No pre-fillet topology observation")


def _matches_selection(edge, case):
    planes = {
        "left": (0, -40),
        "right": (0, 40),
        "front": (1, -25),
        "back": (1, 25),
        "bottom": (2, -7.5),
        "top": (2, 7.5),
    }
    points = (edge["start"], edge["mid"], edge["end"])
    pair = case.split("_")
    if len(pair) == 2 and all(face in planes for face in pair):
        return all(
            _near(point[axis], value)
            for axis, value in (planes[face] for face in pair)
            for point in points
        )
    if case == "all":
        return True
    if case in ("horizontal", "cylinder", "drilled"):
        return any(all(_near(point[2], z) for point in points) for z in (-7.5, 7.5))
    dx, dy, dz = (
        abs(end - start)
        for start, end in zip(edge["start"], edge["end"], strict=True)
    )
    if case in ("vertical", "rotated"):
        return _near(dx, 0) and _near(dy, 0) and not _near(dz, 0)
    if case == "parallel_x":
        return not _near(dx, 0) and _near(dy, 0) and _near(dz, 0)
    assert case == "diagonal"
    return (
        not _near(dx, 0)
        and _near(dx, dy)
        and _near(dz, 0)
        and (edge["end"][0] - edge["start"][0])
        * (edge["end"][1] - edge["start"][1])
        > 0
    )


def _near(actual, expected):
    return math.isclose(actual, expected, abs_tol=1e-6, rel_tol=0)
