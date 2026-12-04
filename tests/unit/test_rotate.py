import json
from pathlib import Path

import pytest

from forge import Anchor, Axis, Box, ForgeError
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.forge import Forge
from forge.frontend.authoring import collect_roots
from forge.ir import BodyRotateIR, ModelIR
from forge.shared.geometry.rotation import about_point


def test_rotation_preserves_authored_origin_and_name():
    with collect_roots() as roots:
        source = Box(10, 20, 30, anchor=Anchor.BOTTOM_LEFT, name="Plate").move(x=100)
        rotated = source.rotate(y=90)
        assert tuple(roots.values()) == (rotated,)
    assert rotated.name == "Plate"
    assert rotated.to_ir().geometry == BodyRotateIR(source.to_ir(), (0, 90, 0))
    assert rotated.to_ir().origin_position() == (100, 0, 0)
    assert source.to_ir().origin_position() == (100, 0, 0)
    assert rotated.at(20, 30, 40).to_ir().origin_position() == (20, 30, 40)


def test_zero_rotation_is_noop():
    source = Box(10, 20, 30)
    assert source.rotate().to_ir() is source.to_ir()


@pytest.mark.parametrize("value", [float("inf"), float("nan"), "45", True])
def test_invalid_angles(value):
    with pytest.raises(ForgeError, match="finite numeric degrees"):
        Box(10, 20, 30).rotate(x=value)


def test_matrix_fixes_moved_pivot():
    assert about_point((0, 0, 90), (100, 0, 0)) == (
        (0, -1, 0, 100),
        (1, 0, 0, -100),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    )


def test_ordered_xyz_matrix():
    assert about_point((90, 0, 90), (0, 0, 0)) == (
        (0, 0, 1, 0),
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 0, 1),
    )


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


@pytest.mark.parametrize(
    ("args", "kwargs"),
    [
        ((Axis.Z,), {}),
        ((), {"angle": 45}),
        ((Axis.Z, 45), {"x": 0}),
        ((Axis.Z, 45), {"z": 45}),
        ((30, 45), {}),
        (("Z", 45), {}),
    ],
)
def test_invalid_rotation_call_forms(args, kwargs):
    with pytest.raises(ForgeError, match="axis and angle together"):
        Box(10, 20, 30).rotate(*args, **kwargs)


def test_positional_xyz_is_not_accepted():
    with pytest.raises(TypeError):
        Box(10, 20, 30).rotate(30, 45, 90)
