"""Verify authored body transformations with translated plans and scripted responses."""

import json
from pathlib import Path

import pytest

from cbpf import Axis, Box, ForgeError
from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.forge import Forge
from cbpf.ir import ModelIR


@pytest.mark.parametrize(
    ("index", "changes"),
    [
        (4, {"created_bodies": ["FixtureBody"]}),
        (4, {"removed_bodies": ["FixtureBody"]}),
        (5, {"removed_bodies": []}),
        (5, {"created_bodies": ["Unexpected"]}),
    ],
)
@pytest.mark.verifies(
    "VER-SC-BMIRROR-INVALID-RESULT", id="TEST-SC-BMIRROR-INVALID-RESULT"
)
def test_invalid_mirror_results(index, changes) -> None:
    """Reject unexpected body identities in scripted mirror execution.

    Given: The recorded mirror exchanges with one modified body identity list.
    When: Load and execute the model through Forge and the scripted adapter.
    Then: ForgeError rejects the modified response.
    """
    folder = Path(__file__).resolve().parents[3] / "examples/mirror_shape"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    content = fixture[index]["response"]["result"]["content"][0]
    content["text"] = json.dumps({**json.loads(content["text"]), **changes})
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    ir = forge.load_file_model(folder / "model.py")
    with pytest.raises(ForgeError), forge:
        forge.execute(ir)


def test_rotate_copy_keeps_source_realization_single():
    """Plan one source body and a transformed copy.

    Given: A named box and a copy rotated about Z and moved along X.
    When: Translate both authored roots together.
    Then: One box, copy, rotation and move occur in order with the stated indices.
    """
    source = Box(10, 20, 30, name="Left")
    copy = source.copy(name="Right").rotate(z=90).move(x=100)
    plan, roots = ShapeTranslator().plan_model(ModelIR((source.to_ir(), copy.to_ir())))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CopyBodyCommand",
        "RotateCommand",
        "MoveCommand",
    ]
    assert plan[2].target == 1
    assert roots == (0, 3)


@pytest.mark.parametrize(
    "changes",
    [
        {"created_bodies": ["Unexpected"]},
        {"removed_bodies": ["FixtureBody"]},
        {"feature": None},
    ],
)
def test_invalid_native_rotation_response(changes):
    """Reject invalid scripted rotation responses.

    Given: The rotation fixture with unexpected body identities or no feature.
    When: Execute the authored model through Forge and the scripted adapter.
    Then: ForgeError rejects each modified response.
    """
    folder = Path(__file__).resolve().parents[3] / "examples/rotate_shape"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    content = fixture[4]["response"]["result"]["content"][0]
    content["text"] = json.dumps({**json.loads(content["text"]), **changes})
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    with pytest.raises(ForgeError), forge:
        forge.execute(ir)


@pytest.mark.parametrize(
    ("axis", "keyword"), [(Axis.X, "x"), (Axis.Y, "y"), (Axis.Z, "z")]
)
@pytest.mark.parametrize("angle", [0, 45, -90])
def test_axis_angle_and_xyz_forms_are_identical(axis, keyword, angle):
    """Compare public rotation call forms through translation.

    Given: A translated box, each named axis and angles 0, 45 and -90 degrees.
    When: Author equivalent positional, named and XYZ rotation calls.
    Then: All three IR values and their translated plans are equal.
    """
    source = Box(10, 20, 30, name="Plate").move(x=100)
    variants = [
        source.rotate(axis, angle),
        source.rotate(axis=axis, angle=angle),
        source.rotate(**{keyword: angle}),
    ]
    assert variants[0].to_ir() == variants[1].to_ir() == variants[2].to_ir()
    translator = ShapeTranslator()
    plans = [translator.translate_shape(variant.to_ir()) for variant in variants]
    assert plans[0] == plans[1] == plans[2]
