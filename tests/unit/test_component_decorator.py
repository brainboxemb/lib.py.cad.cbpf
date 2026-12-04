from pathlib import Path

import pytest

from forge import Box, Component, ForgeError, component
from forge.forge import Forge


def test_constructor_and_single_shape():
    @component
    class Plate:
        def __init__(self, length=20):
            self.length = length

        def build(self):
            return Box(self.length, 10, 5)

    part = Plate(length=40)
    assert isinstance(part, Component)
    assert part.to_ir().name == "Plate"
    assert part.to_ir().objects[0].geometry.length == 40
    assert Plate.__name__ == "Plate"
    assert Plate() is not Plate()


def test_declaration_does_not_author_geometry(tmp_path: Path):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, component\n"
        "@component\nclass Part:\n    def build(self):\n        Box(1, 2, 3)\n"
        "Box(2, 3, 4)\n"
    )
    assert len(Forge().load_file_model(path).objects) == 1


@pytest.mark.parametrize(
    "body",
    [
        "return 123",
        "return foreign",
        "a = Box(1, 2, 3); Box(2, 3, 4); return a",
        "pass",
    ],
)
def test_invalid_build_restores_root(tmp_path: Path, body: str):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, component, ForgeError\n"
        "foreign = Box(1, 1, 1)\n"
        "@component\nclass Part:\n    def build(self):\n"
        f"        {body}\n"
        "try:\n    Part()\nexcept ForgeError:\n    pass\n"
        "Box(2, 3, 4)\n"
    )
    assert len(Forge().load_file_model(path).objects) == 2


def test_failed_build_restores_root(tmp_path: Path):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, component\n"
        "@component\nclass Part:\n    def build(self):\n"
        "        Box(1, 2, 3)\n        raise ValueError()\n"
        "try:\n    Part()\nexcept ValueError:\n    pass\n"
        "Box(2, 3, 4)\n"
    )
    assert len(Forge().load_file_model(path).objects) == 1


def test_invalid_class():
    with pytest.raises(ForgeError, match="expects a class"):
        component(object)
