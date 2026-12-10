"""Verify authored body copy, naming and scripted execution evidence."""

import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from cbpf import Box, Component, Cylinder, ForgeError
from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.forge import Forge
from cbpf.ir import ModelIR

STEP = Path(__file__).resolve().parents[3]


def test_native_copy_wire_contract():
    """Verify body copy through the scripted execution chain.

    Given: The body-copy model, independent IR and connector fixture.
    When: Load and execute through Forge and the simulated SolidCraft adapter.
    Then: One primitive and one copy produce the expected named bodies and wire trace.
    """
    folder = STEP / "examples/body_copy"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert result.created_bodies == ("Left", "RightPlate")
    assert result.created_features == (73,)
    assert result.simulated
    requests = [item["request"] for item in backend.trace if "request" in item]
    assert requests == [item["request"] for item in fixture]
    commands = [command.to_dict() for command in backend.last_commands]
    assert sum(cmd["command"] == "solid.box" for cmd in commands) == 1
    assert sum(cmd["params"].get("copy") is True for cmd in commands) == 1
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_body_copy"
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": commands,
            },
            indent=2,
        )
    )


def test_copy_is_native_not_a_second_source_realization():
    """Translate a cut body and its moved copy without rebuilding the cut.

    Given: A box cut by a cylinder and a copy translated along X.
    When: Plan the source and copy together.
    Then: The commands create the box and cut once, copy the result and move the copy.
    """
    source = Box(60, 40, 10) - Cylinder(d=8, h=20)
    copy = source.copy(name="Right").move(x=100)
    plan, roots = ShapeTranslator().plan_model(ModelIR((source.to_ir(), copy.to_ir())))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CylinderCommand",
        "CopyBodyCommand",
        "MoveCommand",
    ]
    assert plan[2].target == 1
    assert plan[3].target == 2
    assert roots == (1, 3)


def test_copy_precedes_later_source_cut():
    """Retain the source state observed when a copy is created.

    Given: A cut body, its copy and a later additional source cut.
    When: Plan the final source and copy together.
    Then: Copy precedes the later cut and both command targets are the source body.
    """
    source = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20)
    copy = source.copy(name="Right")
    cut = source - Cylinder(d=4, h=20).move(x=15)
    plan, roots = ShapeTranslator().plan_model(ModelIR((cut.to_ir(), copy.to_ir())))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CylinderCommand",
        "CopyBodyCommand",
        "CylinderCommand",
    ]
    assert plan[2].target == plan[3].target == 1
    assert roots == (3, 2)


def test_equal_shapes_are_distinct_copy_sources():
    """Distinguish two equal authored shapes by their source identity.

    Given: Two boxes of equal dimensions and a copy of the second.
    When: Plan all three roots.
    Then: Two boxes are created and the copy targets the second.
    """
    a = Box(10, 20, 30)
    b = Box(10, 20, 30)
    copy = b.copy()
    plan, roots = ShapeTranslator().plan_model(
        ModelIR((a.to_ir(), b.to_ir(), copy.to_ir()))
    )
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "BoxCommand",
        "CopyBodyCommand",
    ]
    assert plan[-1].target == 1
    assert roots == (0, 1, 2)


def test_explicit_copy_selection_removes_only_source():
    """Retain only the selected copy in the translated plan.

    Given: A box and a copy with only the copy selected as a model root.
    When: Plan the selected root.
    Then: Create, copy and remove the source; the copy remains the sole root.
    """
    source = Box(10, 20, 30)
    copy = source.copy()
    plan, roots = ShapeTranslator().plan_model(ModelIR((copy.to_ir(),)))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CopyBodyCommand",
        "RemoveCommand",
    ]
    assert plan[1].target == plan[2].target == 0
    assert roots == (1,)


def test_duplicate_explicit_final_names_are_rejected():
    """Reject two final bodies with the same explicit name.

    Given: A named box and a copy with the same name.
    When: Plan both roots.
    Then: ForgeError reports the duplicate final body name.
    """
    a = Box(10, 20, 30, name="Plate")
    b = a.copy(name="Plate")
    with pytest.raises(ForgeError, match="Duplicate final body name"):
        ShapeTranslator().plan_model(ModelIR((a.to_ir(), b.to_ir())))


@pytest.mark.parametrize(
    ("index", "changes"),
    [
        (4, {"created_bodies": ["Left"]}),
        (4, {"removed_bodies": ["Left"]}),
        (4, {"created_bodies": ["Other"]}),
        (5, {"name": "Other"}),
    ],
)
def test_invalid_native_copy_or_rename_response(index, changes):
    """Reject unexpected copy and rename responses.

    Given: Recorded body-copy exchanges with one modified identity or name.
    When: Execute the example through Forge and the scripted adapter.
    Then: ForgeError rejects each modified response.
    """
    folder = STEP / "examples/body_copy"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    content = fixture[index]["response"]["result"]["content"][0]
    content["text"] = json.dumps({**json.loads(content["text"]), **changes})
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    with pytest.raises(ForgeError), forge:
        forge.execute(ir)


def test_cross_group_copy_is_not_rebuilt(tmp_path: Path):
    """Reject a copied body that would cross execution ownership groups.

    Given: An authored source, component and later moved copy in a model file.
    When: Execute through Forge with a scripted connector.
    Then: ForgeError identifies the placement or component restriction before commands run.
    """
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf import Box, Component\n"
        "source = Box(10, 20, 30)\n"
        'with Component("Other"):\n'
        "    Box(2, 2, 2)\n"
        "copy = source.copy().move(x=50)\n"
    )
    forge = Forge()
    ir = forge.load_file_model(script)
    folder = STEP / "examples/body_copy"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture[:2]))
    forge.configure_backend(backend)
    with forge:
        with pytest.raises(ForgeError, match="across component or placement"):
            forge.execute(ir)
        assert not backend.last_commands


def test_copy_within_component_is_one_native_source():
    """Translate an owned body and a copy within the same component.

    Given: A component containing a box and its moved copy.
    When: Plan the component objects.
    Then: One box, one copy and one move are emitted with the stated root indices.
    """
    with Component("Part") as part:
        source = Box(10, 20, 30)
        source.copy().move(x=50)
    plan, roots = ShapeTranslator().plan_model(ModelIR(part.to_ir().objects))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CopyBodyCommand",
        "MoveCommand",
    ]
    assert roots == (0, 2)
