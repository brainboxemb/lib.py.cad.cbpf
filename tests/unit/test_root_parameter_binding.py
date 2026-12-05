"""Explicit root selection and ordinary Python signature semantics."""

from pathlib import Path

import pytest

from forge import ForgeError
from forge.forge import Forge


def test_defaults_overrides_and_helpers(tmp_path: Path):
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
    with pytest.raises(ForgeError) as caught:
        _load(tmp_path, source)
    assert caught.value.code == code
    assert caught.value.location is not None


def test_decorated_functions_are_not_rewritten(tmp_path: Path):
    model = _load(
        tmp_path,
        "def decorate(f):\n    return f\n"
        "@decorate\ndef plate(width_mm=60):\n"
        "    return Box(width_mm, 40, 10)\n"
        "model = plate()\n",
    )
    assert not model.parameters


def _load(tmp_path: Path, source: str):
    path = tmp_path / "model.py"
    path.write_text("from forge import Box, num\n" + source, encoding="utf-8")
    return Forge().load_file_model(path)


def test_shared_root_value_binding_preserves_visibility_and_identity():
    """Given: Existing, derived, numeric, private and fixed root inputs.
    When: Apply the shared publication rule.
    Then: Publish only eligible parameters and preserve their identities.
    """
    from forge.frontend.parameters import Parameter, bind_root_value

    declarations = []
    existing = Parameter("width_mm", 10)
    derived = existing * 2
    assert bind_root_value("width_mm", existing, declarations.append) is existing
    assert bind_root_value("derived_mm", derived, declarations.append) is derived
    created = bind_root_value("height_mm", 5, declarations.append)
    assert isinstance(created, Parameter)
    assert declarations == [existing, created]
    assert bind_root_value("_private_mm", 10, declarations.append) == 10
    assert bind_root_value("FIXED_MM", 10, declarations.append) == 10
    assert bind_root_value("ordinary_mm", 10, None) == 10
    assert len(declarations) == 2
