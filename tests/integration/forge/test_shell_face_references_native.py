"""Native shell face lineage and attached sketch feasibility for issue #327."""

import json
import math

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

_SOURCE = """
from forge import BOTTOM, Box, Edges

width_mm = 95
depth_mm = 66
height_mm = 24
radius_mm = 5

body = Box(width_mm, depth_mm, height_mm, anchor=BOTTOM, name="Tray")
body = body.fillet(radius_mm, edges=Edges.VERTICAL)
"""


def test_shell_exact_face_attachment(native_case, native_session, native_query):
    """Given: A rounded box with editable source dimensions.
    When: Shell and attach sketches to exact inner floor and outer side faces.
    Then: Native links survive saved edits and cuts reach only intended walls.
    """
    output, command = native_case("shell_face_references")
    forge = Forge()
    # The source has no wall consumer until the native shell is applied.
    model = forge.load_model(_SOURCE, filename="shell_face_references.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    query = native_query
    with forge:
        forge.execute(model)
        query(
            backend,
            "parameters.add",
            {"name": "wall_mm", "expression": 2, "unit": "mm"},
        )
        before = query(backend, "model.faces", {"body": "Tray"})["faces"]
        top = _face(before, (0, 0, 1), 2, 24)
        shell = query(
            backend,
            "solid.shell",
            {
                "body": "Tray",
                "faces": [top["name"]],
                "thickness": "wall_mm",
                "direction": "inside",
                "tangent_chain": False,
            },
        )
        after = query(backend, "model.faces", {"body": "Tray"})["faces"]
        (output / "shell-topology.json").write_text(
            json.dumps({"before": before, "after": after, "shell": shell}, indent=2)
        )
        inner = _face(after, (0, 0, 1), 2, 2)
        underside = _face(after, (0, 0, -1), 2, 0)
        front = _face(after, (0, -1, 0), 1, -33)
        inner_front = _face(after, (0, 1, 0), 1, -31)
        assert len({f["name"] for f in (inner, underside, front, inner_front)}) == 4
        # The geometry checks independently establish actual source planes.
        assert underside["name"] == _face(before, (0, 0, -1), 2, 0)["name"]
        assert front["name"] == _face(before, (0, -1, 0), 1, -33)["name"]
        assert inner["name"].startswith(f"F{shell['feature']}:")
        assert inner_front["name"].startswith(f"F{shell['feature']}:")
        _cut(backend, query, inner, "Inner floor", (0, 0, 2), 0.6)
        _cut(backend, query, front, "Front port", (0, -33, 12), 4)
        _verify(backend, query, 95, 66, 24, 2, 5)
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify(backend, query, 95, 66, 24, 2, 5)
        for name, value in (
            ("wall_mm", 3),
            ("height_mm", 28),
            ("width_mm", 100),
            ("depth_mm", 70),
            ("radius_mm", 6),
        ):
            edit = query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
        _verify(backend, query, 100, 70, 28, 3, 6)
        backend.save(output / "edited.sc")


def _face(faces, normal, axis, coordinate):
    matches = [
        f
        for f in faces
        if f.get("plane_normal") == pytest.approx(normal)
        and f["point"][axis] == pytest.approx(coordinate)
    ]
    assert len(matches) == 1, matches
    (face,) = matches
    assert face["exact"] and face["name"]
    return face


def _cut(backend, query, face, label, center, distance):
    created = query(
        backend,
        "sketch.create",
        {
            "name": label,
            "plane": {
                "face": face["point"],
                "body": "Tray",
                "index": face["index"],
            },
            "project_edges": False,
        },
    )
    assert created["attachment"] == "exact_face"
    sketch = created["sketch"]
    plane = query(backend, "sketch.inspect", {"sketch": sketch})["plane"]
    displacement = [a - b for a, b in zip(center, plane["origin"], strict=True)]
    local = [
        sum(a * b for a, b in zip(displacement, plane[key], strict=True))
        for key in ("x_dir", "y_dir")
    ]
    query(backend, "sketch.circle.center", {"center": local, "diameter": 4})
    query(backend, "sketch.finish", {})
    query(
        backend,
        "solid.extrude",
        {
            "sketch": sketch,
            "profiles": "all",
            "direction": "negative",
            "distance": distance,
            "operation": "cut",
            "targets": ["Tray"],
        },
    )


def _verify(backend, query, width, depth, height, wall, radius):
    (body,) = backend.measure()
    assert body.closed and body.name == "Tray"
    assert body.minimum == pytest.approx((-width / 2, -depth / 2, 0))
    assert body.maximum == pytest.approx((width / 2, depth / 2, height))
    outer = width * depth - (4 - math.pi) * radius**2
    inner = (width - 2 * wall) * (depth - 2 * wall) - (4 - math.pi) * (
        radius - wall
    ) ** 2
    assert body.volume_mm3 == pytest.approx(
        outer * height - inner * (height - wall) - 4 * math.pi * (wall + 0.6),
        abs=1e-4,
        rel=0,
    )
    for name, axis, coordinate in (
        ("Inner floor", 2, wall),
        ("Front port", 1, -depth / 2),
    ):
        plane = query(backend, "sketch.inspect", {"sketch": name})["plane"]
        assert plane["origin"][axis] == pytest.approx(coordinate)
