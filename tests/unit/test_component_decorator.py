from pathlib import Path

import pytest

from cbpf.forge import Forge


def test_declaration_does_not_author_geometry(tmp_path: Path):
    path = tmp_path / "model.py"
    path.write_text(
        "from cbpf import Box, component\n"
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
        "from cbpf import Box, component, ForgeError\n"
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
        "from cbpf import Box, component\n"
        "@component\nclass Part:\n    def build(self):\n"
        "        Box(1, 2, 3)\n        raise ValueError()\n"
        "try:\n    Part()\nexcept ValueError:\n    pass\n"
        "Box(2, 3, 4)\n"
    )
    assert len(Forge().load_file_model(path).objects) == 1
