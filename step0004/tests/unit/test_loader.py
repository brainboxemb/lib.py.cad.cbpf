from pathlib import Path

import pytest

from forge import ForgeError, Model
from forge.forge import Forge
from forge.ir import BoxIR, ModelIR


def test_load_user_dimensions(tmp_path: Path) -> None:
    script = tmp_path / "model.py"
    script.write_text(
        "from forge import Box\nmodel = Box(7 * 2, 4, 3)\n",
        encoding="utf-8",
    )
    assert Forge().load_model(script) == ModelIR((BoxIR(14, 4, 3),))


@pytest.mark.parametrize(
    ("source", "code"),
    [
        ("other = 1", "MODEL_MISSING"),
        ("model = 1", "MODEL_INVALID_TYPE"),
        ("model = (", "MODEL_SYNTAX_ERROR"),
        ("from forge import Sphere", "API_SYMBOL_UNAVAILABLE"),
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
        "from forge.frontend.shapes.shape import Shape\n"
        "from forge.ir.shape import ShapeIR\n"
        "class OtherIR(ShapeIR):\n"
        "    def to_dict(self): return {'type': 'test-only'}\n"
        "class Other(Shape):\n"
        "    def to_ir(self): return OtherIR()\n"
        "model = Other()\n",
        encoding="utf-8",
    )
    assert Forge().load_model(script).to_dict() == {
        "type": "model",
        "objects": [{"type": "test-only"}],
    }


def test_invalid_model_objects() -> None:
    with pytest.raises(ForgeError, match="at least one Shape"):
        Model()


def test_explicit_model_remains_accepted(tmp_path: Path) -> None:
    script = tmp_path / "model.py"
    script.write_text(
        "from forge import Box, Model\nmodel = Model(Box(14, 4, 3))\n",
        encoding="utf-8",
    )
    assert Forge().load_model(script) == ModelIR((BoxIR(14, 4, 3),))
