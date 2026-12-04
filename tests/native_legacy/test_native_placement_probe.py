"""Direct native feasibility probe for associative same-owner body frames."""

import json
from dataclasses import asdict

import pytest
from test_parameters_native import _query, _runtime

from forge import Anchor, Box, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_native_associative_frame_probe():
    output, command = _runtime("native_associative_frame_probe")
    target = Box(
        40, 30, Parameter("target_height_mm", 10), anchor=Anchor.BOTTOM, name="Target"
    )
    child = Box(
        8, 8, Parameter("child_height_mm", 5), anchor=Anchor.BOTTOM, name="Child"
    ).move(z=30)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(ModelIR((target.to_ir(), child.to_ir())))
            assert set(result.created_bodies) == {"Target", "Child"}
            top = _face_name(backend, "Target", (0, 0, 1))
            bottom = _face_name(backend, "Child", (0, 0, -1))
            aligned = _query(
                backend,
                "solid.align",
                {
                    "bodies": ["Child"],
                    "from_frame": {"face": bottom, "body": "Child"},
                    "to_frame": {"face": top, "body": "Target"},
                },
            )
            print("native align response:", json.dumps(aligned))
            assert aligned["created_bodies"] == []
            assert aligned["removed_bodies"] == []
            assert aligned["changed_bodies"] == ["Child"]
            feature = aligned["feature"]
            assert type(feature) is int
            _verify(forge, 10, 5, 0)
            _query(
                backend,
                "parameters.add",
                {"name": "offset_mm", "expression": 2, "unit": "mm"},
            )
            moved = _query(
                backend,
                "solid.move",
                {"bodies": ["Child"], "translate": ["offset_mm", 0, 0]},
            )
            assert moved["changed_bodies"] == ["Child"]
            _verify(forge, 10, 5, 2)
            forge.save(design)
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            _verify(fresh, 10, 5, 2)
            for name, value, expected in (
                ("target_height_mm", 14, (14, 5, 2)),
                ("child_height_mm", 7, (14, 7, 2)),
                ("offset_mm", 4, (14, 7, 4)),
            ):
                changed = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                print("native parameter edit:", name, json.dumps(changed))
                assert changed["errors"] == []
                _verify(fresh, *expected)
            history = _query(reopened, "timeline.inspect", {"feature": feature})
            (output / "alignment-history.json").write_text(
                json.dumps(history, indent=2)
            )
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _face_name(backend, body, normal):
    response = _query(backend, "model.faces", {"body": body})
    faces = [
        face
        for face in response["faces"]
        if face["plane_normal"] == pytest.approx(normal)
    ]
    assert len(faces) == 1
    name = faces[0]["name"]
    assert isinstance(name, str) and name
    print("observed face:", body, json.dumps(faces[0]))
    return name


def _verify(forge, height, child_height, offset, depth=8):
    bodies = {body.name: body for body in forge.measure()}
    print("measured bodies:", json.dumps([asdict(body) for body in bodies.values()]))
    assert set(bodies) == {"Target", "Child"}
    target, child = bodies["Target"], bodies["Child"]
    assert target.closed and child.closed
    assert target.minimum == pytest.approx((-20, -15, 0))
    assert target.maximum == pytest.approx((20, 15, height))
    assert target.volume_mm3 == pytest.approx(1200 * height)
    assert child.minimum == pytest.approx((offset - 4, -depth / 2, height))
    assert child.maximum == pytest.approx(
        (offset + 4, depth / 2, height + child_height)
    )
    assert child.volume_mm3 == pytest.approx(8 * depth * child_height)


def test_public_native_attachment_preserves_symbolic_dependencies():
    output, command = _runtime("native_public_attachment")
    target = Box(
        40, 30, Parameter("target_height_mm", 10), anchor=Anchor.BOTTOM, name="Target"
    )
    child = Box(
        8, 6, Parameter("child_height_mm", 5), anchor=Anchor.BOTTOM, name="Child"
    ).move(z=30)
    placed = child.on(target.top, x=Parameter("offset_mm", 2))
    model = ModelIR((target.to_ir(), placed.to_ir()))
    assert {parameter.name for parameter in model.parameters} == {
        "target_height_mm",
        "child_height_mm",
        "offset_mm",
    }
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(model)
            assert set(result.created_bodies) == {"Target", "Child"}
            commands = [c.to_dict() for c in backend.last_commands]
            (align,) = [c for c in commands if c["command"] == "solid.align"]
            assert align["params"]["bodies"] == ["Child"]
            assert align["params"]["from_frame"]["body"] == "Child"
            assert align["params"]["to_frame"]["body"] == "Target"
            assert commands[-1]["params"]["translate"] == ["offset_mm", 0, 0]
            _verify(forge, 10, 5, 2, depth=6)
            forge.save(design)
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            for name, value, expected in (
                ("target_height_mm", 14, (14, 5, 2)),
                ("child_height_mm", 7, (14, 7, 2)),
                ("offset_mm", 4, (14, 7, 4)),
            ):
                changed = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
                _verify(fresh, *expected, depth=6)
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )
