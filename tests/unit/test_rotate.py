"""Legacy cross-boundary rotation translation and execution witnesses."""

import json
from pathlib import Path

import pytest

from cbpf import Axis, Box, ForgeError
from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.forge import Forge
from cbpf.ir import ModelIR


def test_rotate_copy_keeps_source_realization_single():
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
    folder = Path(__file__).resolve().parents[2] / "examples/rotate_shape"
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
