from pathlib import Path

import pytest

from forge import Box, Component, ForgeError
from forge.forge import Forge
from forge.ir import ComponentIR


def test_component_direct_context():
    with Component("Part") as part:
        Box(1, 2, 3)
        Box(2, 3, 4)
    assert isinstance(part.to_ir(), ComponentIR)
    assert len(part.to_ir().objects) == 2


@pytest.mark.parametrize(
    "source",
    [
        'with Component("A"):\n    pass',
        'with Component("A"):\n    with Component("B"):\n        Box(1, 2, 3)',
        'with Component("A") as c:\n    Box(1, 2, 3)\nwith c:\n    Box(1, 2, 3)',
        'a = Box(1, 2, 3)\nwith Component("A"):\n    a.move(x=3)',
        'with Component("A"):\n    a = Box(1, 2, 3)\na.move(x=3)',
        'a = Box(1, 2, 3)\nwith Component("A"):\n    Box(1, 2, 3).on(a.top)',
        'with Component("A"):\n    Rectangle2D(1, 2)',
        'with Component(""):\n    Box(1, 2, 3)',
        'with Component("A") as c:\n    Box(1, 2, 3)\nBox(1, 2, 3) + c',
    ],
)
def test_invalid_component_context(tmp_path: Path, source: str):
    model = tmp_path / "model.py"
    model.write_text("from forge import Box, Component, Rectangle2D\n" + source)
    with pytest.raises(ForgeError):
        Forge().load_model(model)


def test_failed_scope_restores_root(tmp_path: Path):
    model = tmp_path / "model.py"
    model.write_text(
        'from forge import Box, Component\ntry:\n    with Component("Failed"):\n'
        "        Box(1, 2, 3)\n        raise ValueError()\n"
        "except ValueError:\n    pass\nBox(4, 5, 6)\n"
    )
    assert len(Forge().load_model(model).objects) == 1


def test_explicit_component_selection(tmp_path: Path):
    model = tmp_path / "model.py"
    model.write_text(
        "from forge import Box, Component\nBox(1, 1, 1)\n"
        'with Component("Part") as model:\n    Box(1, 2, 3)\n'
    )
    (part,) = Forge().load_model(model).objects
    assert isinstance(part, ComponentIR)
