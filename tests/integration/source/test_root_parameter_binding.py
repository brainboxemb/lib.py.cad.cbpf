"""Explicit root selection and ordinary Python signature semantics."""

from pathlib import Path

import pytest

from cbpf import ForgeError
from cbpf.forge import Forge


def test_defaults_overrides_and_helpers(tmp_path: Path):
    """Given: A root function with positional-only, default and keyword-only dimensions and a helper.
    When: Load a model calling it with explicit width and height.
    Then: Publish width 80, wall 3 and height 15.
    """
    model = _load(
        tmp_path,
        "def inner(width, wall):\n"
        "    deduction = 2 * wall\n"
        "    return width - deduction\n"
        "def plate(width_mm=60, /, wall_mm=3, *, height_mm=10):\n"
        "    return Box(inner(width_mm, wall_mm), 40, height_mm)\n"
        "model = plate(80, height_mm=15)\n",
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {
        "width_mm": 80,
        "wall_mm": 3,
        "height_mm": 15,
    }


def test_existing_parameter_identity(tmp_path: Path):
    """Given: An editable outer dimension passed directly and as a derived expression.
    When: Load the explicit root call.
    Then: Publish only outer_mm at 60 and evaluate the height to 30.
    """
    model = _load(
        tmp_path,
        "outer_mm = 60\n"
        "def plate(width_mm, height_mm):\n"
        "    return Box(width_mm, 40, height_mm)\n"
        "model = plate(outer_mm, outer_mm / 2)\n",
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {
        "outer_mm": 60,
    }
    assert model.objects[0].geometry.height.evaluate() == 30


def test_ordinary_bare_call_and_private_arguments(tmp_path: Path):
    """Given: A root-like function with editable, private, constant and label arguments.
    When: Load a bare call, then an explicitly assigned call.
    Then: The bare call publishes nothing; the assigned call publishes only width_mm.
    """
    model = _load(
        tmp_path,
        "def plate(width_mm=60, _depth=40, HEIGHT=10):\n"
        "    return Box(width_mm, _depth, HEIGHT)\n"
        "plate()\n",
    )
    assert not model.parameters
    model = _load(
        tmp_path,
        "def plate(width_mm=60, _depth=40, HEIGHT=10, label='Plate'):\n"
        "    return Box(width_mm, _depth, HEIGHT, name=label)\n"
        "model = plate()\n",
    )
    assert [p.name for p in model.parameters] == ["width_mm"]


def test_arguments_and_root_called_once(tmp_path: Path):
    """Given: A root and argument function recording their calls.
    When: Load the explicit model assignment.
    Then: The script observes one argument call followed by one root call; the parameter is 40.
    """
    model = _load(
        tmp_path,
        "_calls = []\n"
        "def value():\n"
        "    _calls.append('argument')\n"
        "    return 40\n"
        "def plate(function=60):\n"
        "    _calls.append('root')\n"
        "    return Box(function, 40, 10)\n"
        "model = plate(function=value())\n"
        "assert _calls == ['argument', 'root']\n",
    )
    assert model.parameters[0].evaluate() == 40


def test_root_diagnostics(tmp_path: Path, caplog: pytest.LogCaptureFixture):
    """Given: A root with a used width, numeric snapshot depth and unused dimension.
    When: Load the model and inspect captured diagnostics.
    Then: Only width is published; the snapshot and unused-parameter messages are retained.
    """
    model = _load(
        tmp_path,
        "def plate(width_mm=60, depth_mm=40, unused_mm=7):\n"
        "    return Box(width_mm, num(depth_mm), 10)\n"
        "model = plate()\n",
    )
    assert [p.name for p in model.parameters] == ["width_mm"]
    assert "depth_mm read via num(); no native dependency" in caplog.text
    assert "Unused parameter unused_mm" in caplog.text


@pytest.mark.parametrize(
    ("source", "code"),
    [
        (
            "def plate(*args):\n    return Box(1, 2, 3)\nmodel = plate(1)\n",
            "ROOT_VARIADIC_ARGUMENTS",
        ),
        (
            "def plate(width_mm):\n    return Box(width_mm, 2, 3)\nmodel = plate()\n",
            "ROOT_ARGUMENTS_INVALID",
        ),
        (
            "width_mm = 10\ndef plate(width_mm=20):\n"
            "    return Box(width_mm, 2, 3)\nmodel = plate()\n",
            "PARAMETER_NAME_CONFLICT",
        ),
        (
            "def plate(width_mm=20):\n    return Box(width_mm, 2, 3)\n"
            "model = plate()\nmodel = Box(1, 2, 3)\n",
            "AMBIGUOUS_MODEL_ROOT",
        ),
        (
            "def plate(width_mm=20):\n    return Box(width_mm, 2, 3)\n"
            "plate = lambda: Box(1, 2, 3)\nmodel = plate()\n",
            "AMBIGUOUS_MODEL_ROOT",
        ),
    ],
)
def test_invalid_root(tmp_path: Path, source: str, code: str):
    """Given: Five source inputs with invalid root signatures, arguments, names or assignments.
    When: Load each source and capture the error.
    Then: The expected diagnostic code and a source location are present.
    """
    with pytest.raises(ForgeError) as caught:
        _load(tmp_path, source)
    assert caught.value.code == code
    assert caught.value.location is not None


def test_decorated_functions_are_not_rewritten(tmp_path: Path):
    """Given: A decorated function with a default dimension.
    When: Load an explicit model assignment calling it.
    Then: No editable parameters are published.
    """
    model = _load(
        tmp_path,
        "def decorate(f):\n    return f\n"
        "@decorate\ndef plate(width_mm=60):\n"
        "    return Box(width_mm, 40, 10)\n"
        "model = plate()\n",
    )
    assert not model.parameters


def test_imported_public_function_is_not_a_parameterized_root():
    """Given: A public CBPF factory implemented as an ordinary function.
    When: Compile an explicit model assignment using literal arguments.
    Then: Preserve the literal geometry instead of binding its signature.
    """
    model = Forge().load_model(
        "from cbpf import TaperedBox\n"
        "model = TaperedBox(40, 30, 20, from_z=10, inset=2)\n"
    )
    assert not model.parameters
    assert len(model.objects) == 1


def test_imported_user_function_retains_parameter_binding(tmp_path):
    """Given: A separately imported ordinary model-author function.
    When: Compile it as the explicit model root.
    Then: Publish only its authored editable argument.
    """
    (tmp_path / "a02_root_fixture.py").write_text(
        "from cbpf import Box\n"
        "def plate(width_mm=20, _height=4):\n"
        "    return Box(width_mm, 10, _height)\n",
        encoding="utf-8",
    )
    forge = Forge()
    forge.set_import_paths([tmp_path])
    model = forge.load_model("from a02_root_fixture import plate\nmodel = plate(35)\n")
    assert {p.name: p.evaluate() for p in model.parameters} == {"width_mm": 35}
    assert model.objects[0].geometry.length.evaluate() == 35


def _load(tmp_path: Path, source: str):
    path = tmp_path / "model.py"
    path.write_text("from cbpf import Box, num\n" + source, encoding="utf-8")
    return Forge().load_file_model(path)
