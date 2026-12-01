from pathlib import Path

import pytest

from forge import ForgeError
from forge.forge import Forge
from forge.ir import BoxIR, ModelIR, ShapeIR


def test_load_user_dimensions(tmp_path: Path) -> None:
    script = tmp_path / "model.py"
    script.write_text(
        "from forge import Box\nmodel = Box(7 * 2, 4, 3)\n",
        encoding="utf-8",
    )
    assert Forge().load_model(script) == ModelIR((ShapeIR(BoxIR(14, 4, 3)),))


@pytest.mark.parametrize(
    ("source", "code"),
    [
        ("other = 1", "MODEL_MISSING"),
        ("model = 1", "MODEL_INVALID_TYPE"),
        ("model = (", "MODEL_SYNTAX_ERROR"),
        ("from forge import Cone", "API_SYMBOL_UNAVAILABLE"),
        ("from forge import Model", "API_SYMBOL_UNAVAILABLE"),
        ("raise NameError('custom')", "MODEL_EXECUTION_ERROR"),
        ("import nonexistent_forge_test_dependency", "MODEL_EXECUTION_ERROR"),
        ("from forge import Box\nmodel = Box(0, 1, 2)", "INVALID_DIMENSION"),
    ],
)
def test_invalid_result(tmp_path: Path, source: str, code: str) -> None:
    script = tmp_path / "model.py"
    script.write_text(source, encoding="utf-8")
    with pytest.raises(ForgeError) as caught:
        Forge().load_model(script)
    assert caught.value.code == code
    assert caught.value.location is not None
    assert caught.value.location["path"] == str(script)


def test_missing_file(tmp_path: Path) -> None:
    with pytest.raises(ForgeError) as caught:
        Forge().load_model(tmp_path / "missing.py")
    assert caught.value.code == "MODEL_FILE_NOT_FOUND"
    assert isinstance(caught.value.__cause__, FileNotFoundError)


def test_shape_substitution(tmp_path: Path) -> None:
    script = tmp_path / "model.py"
    script.write_text(
        "from forge.frontend.primitives3d.shape import Shape\n"
        "from forge.ir.shape import ShapeIR\n"
        "from forge.ir import BoxIR\n"
        "class Other(Shape):\n"
        "    pass\n"
        "model = Other(ShapeIR(BoxIR(2, 3, 4)))\n",
        encoding="utf-8",
    )
    assert Forge().load_model(script).to_dict() == {
        "type": "model",
        "objects": [
            {
                "geometry": {"type": "box", "length": 2, "width": 3, "height": 4},
                "position": [0, 0, 0],
            }
        ],
    }
