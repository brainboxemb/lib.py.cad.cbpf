"""Check shell-relative face attachment and rim rounding on SolidCraft models."""

import json
import math

import pytest

from cbpf import Face, Faces, ForgeError
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge

_BASE = """
from cbpf import BOTTOM, Box, Circle2D, Edges, Faces, Sketch, Text2D

width_mm = 95
depth_mm = 66
height_mm = 24
wall_mm = 2
radius_mm = 5

body = Box(width_mm, depth_mm, height_mm, anchor=BOTTOM, name="Tray")
body = body.fillet(radius_mm, edges=Edges.VERTICAL)
body = body.shell(wall_mm, open=Faces.TOP)
"""

_CUTS = """
with Sketch("Front port", plane=body.face(Faces.OUTER_FRONT)) as port:
    Circle2D(d=4).move(y=12)
body = body - port.extrude(-wall_mm)

with Sketch("Outer floor vent", plane=body.face(Faces.OUTER_BOTTOM)) as vent:
    Circle2D(d=4).move(x=20)
body = body - vent.extrude(-wall_mm)

with Sketch("Inner floor", plane=body.face(Faces.INNER_BOTTOM)) as label:
    Text2D("IO", height=6).move(x=-10, y=-3)
body = body - label.extrude(-0.6)
"""

_RIM = """
body = body.fillet(1, edges=Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP))
"""

_INITIAL = (95, 66, 24, 2, 5)
_EDITED = (100, 70, 28, 3, 6)


@pytest.mark.verifies("VER-SHELL-NATIVE-RIM", id="TEST-SHELL-NATIVE-RIM")
def test_shell_outer_rim_edge(native_case, native_session, native_query):
    """Given: The rounded shell's exterior and interior rear rim edges.
    When: Select the exterior rear edge and apply a 1 mm fillet.
    Then: Only the outer edge is rounded and persists after saved edits.
    """
    output, command = native_case("shell_outer_rim")
    forge = Forge()
    model = forge.load_model(_BASE + _RIM, filename="shell_outer_rim.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            try:
                forge.execute(model)
            except ForgeError as error:
                pytest.fail(f"{error}: {_topology_diagnostic(backend)}")
            commands = [
                c.to_dict()["params"]
                for c in backend.last_commands
                if c.to_dict()["command"] == "solid.fillet"
            ]
            assert len(commands) == 2
            (edge,) = commands[-1]["edges"]
            observed = _responses(backend, "model.edges")[-1]["edges"]
            (selected,) = [e for e in observed if e["index"] == edge["index"]]
            assert selected["start"][1:] == pytest.approx((33, 24))
            assert selected["end"][1:] == pytest.approx((33, 24))
            assert sorted((selected["start"][0], selected["end"][0])) == pytest.approx(
                (-42.5, 42.5)
            )
            _verify_rim(backend, native_query, *_INITIAL)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_rim(backend, native_query, *_INITIAL)
        _edit(backend, native_query)
        _verify_rim(backend, native_query, *_EDITED)
        backend.save(output / "edited.sc")


@pytest.mark.parametrize("rim", [False, True])
@pytest.mark.verifies(
    "VER-SHELL-NATIVE-FACE-SELECT",
    "VER-SHELL-NATIVE-ATTACHED-CUTS",
    id="TEST-SHELL-NATIVE-FACE-ATTACHMENT",
)
def test_shell_exact_face_attachment(rim, native_case, native_session, native_query):
    """Given: A rounded 95 x 66 x 24 mm tray with 2 mm walls.
    When: Attach exact exterior port, inner engraving and exterior floor vent.
    Then: Sketch origins, text link, closed bounds and calculated material
          volume agree before and after the five saved edits.
    """
    case = "shell_combined" if rim else "shell_face_references"
    output, command = native_case(case)
    forge = Forge()
    source = _BASE + (_RIM if rim else "") + _CUTS
    model = forge.load_model(source, filename=f"{case}.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert result.created_bodies == ("Tray",)
            _verify_cuts(backend, native_query, *_INITIAL, rim=rim)
            _verify_selectors(backend, native_query, model.objects[0], *_INITIAL[:-1])
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_cuts(backend, native_query, *_INITIAL, rim=rim)
        _edit(backend, native_query)
        _verify_cuts(backend, native_query, *_EDITED, rim=rim)
        backend.save(output / "edited.sc")


def _verify_selectors(backend, query, owner, width, depth, height, wall):
    expected = {
        Faces.OUTER_BOTTOM: (2, 0),
        Faces.OUTER_FRONT: (1, -depth / 2),
        Faces.INNER_FRONT: (1, -depth / 2 + wall),
        Faces.OUTER_BACK: (1, depth / 2),
        Faces.INNER_BACK: (1, depth / 2 - wall),
        Faces.OUTER_LEFT: (0, -width / 2),
        Faces.INNER_LEFT: (0, -width / 2 + wall),
        Faces.OUTER_RIGHT: (0, width / 2),
        Faces.INNER_RIGHT: (0, width / 2 - wall),
        Faces.RIM_TOP: (2, height),
    }
    # The geometry remains unchanged throughout these selector checks.
    topology = query(backend, "model.faces", {"body": "Tray"})
    names = set()
    failures = {}
    for selector, (axis, coordinate) in expected.items():
        try:
            reference = Face(owner, selector)
            if selector is Faces.OUTER_BOTTOM:
                face = backend._solid_executor.topology.resolve_face(reference, "Tray")
            else:
                face = backend._solid_executor.topology.select_face(
                    reference, "Tray", topology
                )
        except ForgeError as error:
            failures[selector.name] = str(error)
            continue
        assert face.exact and face.name
        assert face.point[axis] == pytest.approx(coordinate)
        names.add(face.name)
    if failures:
        pytest.fail(
            json.dumps(
                {
                    "failures": failures,
                    "planes": topology["faces"],
                }
            )
        )
    assert len(names) == len(expected)
    # The O counter creates a second disconnected face on the original floor.
    # Both carry exact source lineage; a unique face cannot be chosen silently.
    with pytest.raises(ForgeError) as caught:
        backend._solid_executor.topology.resolve_face(
            Face(owner, Faces.INNER_BOTTOM), "Tray"
        )
    assert caught.value.code == "AMBIGUOUS_FACE"
    for selector in (Faces.INNER_TOP, Faces.OUTER_TOP, Faces.RIM_BOTTOM):
        with pytest.raises(ForgeError) as caught:
            backend._solid_executor.topology.select_face(
                Face(owner, selector), "Tray", topology
            )
        assert caught.value.code == "FACE_NOT_FOUND"


def _verify_cuts(backend, query, width, depth, height, wall, radius, *, rim):
    (body,) = backend.measure()
    assert body.closed and body.name == "Tray"
    assert body.minimum == pytest.approx((-width / 2, -depth / 2, 0))
    assert body.maximum == pytest.approx((width / 2, depth / 2, height))
    text_area = 30.9410358408
    removed = 8 * math.pi * wall + text_area * 0.6
    remaining = _shell_volume(width, depth, height, wall, radius) - removed
    if rim:
        # Straight R1 segment removes this cross-section, with corner transitions.
        straight = (width - 2 * radius) * (1 - math.pi / 4)
        assert straight <= remaining - body.volume_mm3 <= straight + 2 * radius
        _verify_rim(backend, query, width, depth, height, wall, radius, body=body)
    else:
        assert body.volume_mm3 == pytest.approx(remaining, abs=1e-4, rel=0)
    for name, axis, coordinate in (
        ("Inner floor", 2, wall),
        ("Outer floor vent", 2, 0),
        ("Front port", 1, -depth / 2),
    ):
        sketch = query(backend, "sketch.inspect", {"sketch": name})
        assert sketch["plane"]["origin"][axis] == pytest.approx(coordinate)
        if name == "Inner floor":
            (link,) = [item for item in sketch["links"] if item["kind"] == "text"]
            assert link["source"]["height"] == pytest.approx(6)
            assert link["source"]["font"] == "DejaVu Sans Bold"


def _verify_rim(backend, query, width, depth, height, wall, radius, *, body=None):
    if body is None:
        (body,) = backend.measure()
    assert body.closed and body.name == "Tray"
    assert 0 < body.volume_mm3 < _shell_volume(width, depth, height, wall, radius)
    rays = [
        {"origin": [0, y, height + 10], "dir": [0, 0, -1]}
        for y in (depth / 2 - 0.25, depth / 2 - wall + 0.25)
    ]
    hits = query(
        backend, "view.pick", {"bodies": ["Tray"], "clouds": False, "rays": rays}
    )["hits"]
    assert hits[0]["point"][2] == pytest.approx(height - 1 + math.sqrt(1 - 0.75**2))
    assert hits[1]["point"][2] == pytest.approx(height)


def _shell_volume(width, depth, height, wall, radius):
    outer = width * depth - (4 - math.pi) * radius**2
    inner = (width - 2 * wall) * (depth - 2 * wall) - (4 - math.pi) * (
        radius - wall
    ) ** 2
    return outer * height - inner * (height - wall)


def _edit(backend, query):
    for name, value in zip(
        ("width_mm", "depth_mm", "height_mm", "wall_mm", "radius_mm"),
        _EDITED,
        strict=True,
    ):
        edit = query(backend, "parameters.change", {"name": name, "expression": value})
        assert edit["errors"] == [], (name, edit)


def _responses(backend, command):
    requests = set()
    responses = []
    for entry in backend.trace:
        request = entry.get("request", {})
        if request.get("method") == "tools/call":
            arguments = request.get("params", {}).get("arguments", {})
            if arguments.get("command") == command:
                requests.add(request["id"])
        response = entry.get("response", {})
        if response.get("id") in requests and "result" in response:
            responses.append(backend._payload(response["result"]))
    return responses


def _topology_diagnostic(backend):
    observations = _responses(backend, "model.faces")
    planes = [
        [
            (f["name"], f["exact"], f["plane_normal"], f["point"])
            for f in response["faces"]
            if f.get("plane_normal")
        ]
        for response in observations[:3] + observations[-1:]
    ]
    executor = backend._solid_executor
    return (executor.topology.shell_faces if executor is not None else {}), planes
