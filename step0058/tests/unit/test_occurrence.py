from pathlib import Path

import pytest

from forge import Box, Component, ForgeError
from forge.forge import Forge
from forge.ir import ModelIR, OccurrenceIR


def test_linked_identity():
    with Component("Plate") as plate:
        Box(60, 40, 10)
    second = plate.copy()
    third = second.copy()
    assert second.to_ir().source is plate.to_ir()
    assert third.to_ir().source is second.to_ir()
    model = ModelIR((plate.to_ir(), second.to_ir(), third.to_ir()))
    assert model.to_dict()["objects"] == [
        plate.to_ir().to_dict(),
        {"type": "occurrence", "source": 0},
        {"type": "occurrence", "source": 1},
    ]


def test_equal_definitions_not_deduplicated():
    with Component("Plate") as first:
        Box(1, 2, 3)
    with Component("Plate") as second:
        Box(1, 2, 3)
    linked = second.copy()
    assert first.to_ir() == second.to_ir()
    assert first.to_ir() is not second.to_ir()
    model = ModelIR((first.to_ir(), second.to_ir(), linked.to_ir()))
    assert model.to_dict()["objects"][-1] == {"type": "occurrence", "source": 1}


def test_incomplete_and_unresolved_source():
    with pytest.raises(ForgeError):
        Component("Part").copy()
    with Component("Part") as part:
        Box(1, 2, 3)
    copy = OccurrenceIR(part.to_ir())
    with pytest.raises(ForgeError):
        ModelIR((copy, part.to_ir()))
    with pytest.raises(ForgeError):
        ModelIR((part.to_ir(), part.to_ir()))


@pytest.mark.parametrize(
    "tail",
    [
        "with Component('Other'):\\n    part.copy()",
        "with Sketch():\\n    part.copy()",
        "model = part.copy()",
        "Box(1, 2, 3) + part.copy()",
    ],
)
def test_invalid_copy_context(tmp_path: Path, tail: str):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, Component, Sketch\n"
        "with Component('Plate') as part:\n    Box(1, 2, 3)\n"
        + tail.replace("\\n", "\n")
        + "\n"
    )
    with pytest.raises(ForgeError):
        Forge().load_file_model(path)
