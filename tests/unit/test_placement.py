from pathlib import Path

import pytest

from forge import Box, Component, ForgeError, Parameter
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
    model = Forge().load_file_model(path)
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
        Forge().load_file_model(path)


def test_outside_scope_and_forward_target():
    with Component("Part") as part:
        Box(1, 2, 3)
    with pytest.raises(ForgeError):
        part.move(x=20)
    action = PlacementIR(part.to_ir(), "move", (1, 0, 0))
    with pytest.raises(ForgeError):
        ModelIR((action, part.to_ir()))


@pytest.mark.parametrize("target", ["part", "copy"])
@pytest.mark.parametrize("axis", ["X", "Y", "Z"])
def test_equivalent_placement_rotation_forms(tmp_path: Path, target, axis):
    path = tmp_path / "model.py"
    prefix = (
        "from forge import Axis, Box, Component\n"
        "with Component('Part') as part:\n    Box(1, 2, 3)\n"
        "copy = part.copy()\n"
    )
    intents = []
    for call in (
        f"{target}.rotate(Axis.{axis}, 45)",
        f"{target}.rotate(axis=Axis.{axis}, angle=45)",
        f"{target}.rotate({axis.lower()}=45)",
    ):
        path.write_text(prefix + f"assert {call} is {target}\n")
        intents.append(Forge().load_file_model(path).to_dict())
    assert intents[0] == intents[1] == intents[2]
    action = intents[0]["objects"][-1]
    assert action["operation"] == "rotate"
    assert action["xyz"] == [45 if key == axis else 0 for key in "XYZ"]


@pytest.mark.parametrize("target", ["part", "copy"])
@pytest.mark.parametrize(
    "arguments",
    [
        "Axis.Z",
        "angle=45",
        "Axis.Z, 45, x=0",
        "axis=Axis.Z, angle=45, z=0",
        "45, 0",
        "'Z', 45",
        "Axis.Z, True",
        "z=float('nan')",
    ],
)
def test_invalid_placement_rotation_forms(tmp_path: Path, target, arguments):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Axis, Box, Component\n"
        "with Component('Part') as part:\n    Box(1, 2, 3)\n"
        "copy = part.copy()\n"
        f"{target}.rotate({arguments})\n"
    )
    with pytest.raises(ForgeError):
        Forge().load_file_model(path)


@pytest.mark.verifies("VER-OCCURRENCE-EDITABLE-IR", id="TEST-OCCURRENCE-EDITABLE-IR")
def test_symbolic_occurrence_position_intent():
    """Given: A length parameter and a first absolute occurrence placement.
    When: Inspect the neutral action and its initial numeric pose.
    Then: The editable expression is retained and its initial pose is exact.
    """
    with Component("Part") as part:
        Box(1, 2, 3)
    target = part.to_ir()
    distance = Parameter("distance_mm", 20)
    action = PlacementIR(target, "at", (distance.ir, 2, 3), (0, 0, 90))
    model = ModelIR((target, action))
    assert model.parameters[0].name == "distance_mm"
    assert action.to_dict(0)["xyz"] == [distance.ir.to_dict(), 2, 3]
    pose = Pose().apply(action)
    assert pose.position[0] is distance.ir
    assert pose.position[1:] == (2, 3)
    assert tuple(row[3] for row in pose.matrix()[:3]) == (20, 2, 3)
