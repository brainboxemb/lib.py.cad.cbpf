from pathlib import Path

import pytest

from forge import Box, Component, ForgeError
from forge.forge import Forge
from forge.ir import ModelIR, PlacementIR
from forge.ir.pose import Pose


def test_pose_order_and_absolute_position():
    with Component("Part") as part:
        Box(1, 2, 3)
    target = part.to_ir()
    pose = Pose().apply(PlacementIR(target, "move", (10, 20, 30)))
    pose = pose.apply(PlacementIR(target, "rotate", (0, 0, 90)))
    assert pose.position == (10, 20, 30)
    assert pose.rotation == ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    pose = pose.apply(PlacementIR(target, "rotate", (90, 0, 0)))
    assert pose.rotation == ((0, -1, 0), (0, 0, -1), (1, 0, 0))
    pose = pose.apply(PlacementIR(target, "move", (1, 0, 0)))
    assert pose.position == (11, 20, 30)
    reset = pose.apply(PlacementIR(target, "at", (0, 0, 0)))
    assert reset.rotation == pose.rotation
    assert reset.position == (0, 0, 0)
    assert reset.apply(PlacementIR(target, "at", (0, 0, 0), (0, 0, 0))) == Pose()


def test_explicit_component_selection(tmp_path: Path):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, Component\n"
        "with Component('Part') as model:\n    Box(1, 2, 3)\n"
        "copy = model.copy()\ncopy.move(x=20)\nmodel.move(x=10)\n"
    )
    model = Forge().load_model(path)
    assert len(model.objects) == 2
    assert model.to_dict()["objects"][-1] == {
        "type": "placement",
        "target": 0,
        "operation": "move",
        "xyz": [10, 0, 0],
    }


@pytest.mark.parametrize(
    "tail",
    [
        "part.move(x=float('inf'))",
        "part.rotate(z=True)",
        "part.at(rotation=(0, 1))",
        "with Component('Other'):\\n    part.move(x=5)",
        "with Sketch():\\n    part.rotate(z=90)",
    ],
)
def test_invalid_placement(tmp_path: Path, tail: str):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, Component, Sketch\n"
        "with Component('Part') as part:\n    Box(1, 2, 3)\n"
        + tail.replace("\\n", "\n")
        + "\n"
    )
    with pytest.raises(ForgeError):
        Forge().load_model(path)


def test_outside_scope_and_forward_target():
    with Component("Part") as part:
        Box(1, 2, 3)
    with pytest.raises(ForgeError):
        part.move(x=20)
    action = PlacementIR(part.to_ir(), "move", (1, 0, 0))
    with pytest.raises(ForgeError):
        ModelIR((action, part.to_ir()))
