"""Constructor and class-field binding, ownership and compatibility."""

from pathlib import Path

import pytest

from forge import ForgeError
from forge.forge import Forge


def test_explicit_constructor_root(tmp_path: Path):
    model = _load(
        tmp_path,
        "calls = []\n"
        "@component\nclass Plate:\n"
        "    def __init__(self, width_mm=60, *, height_mm=10):\n"
        "        calls.append('init')\n"
        "        self.width = width_mm\n"
        "        self.height = height_mm\n"
        "    def build(self):\n"
        "        calls.append('build')\n"
        "        return Box(self.width, 40, self.height)\n"
        "model = Plate(width_mm=80)\n"
        "assert calls == ['init', 'build']\n",
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {
        "width_mm": 80,
        "height_mm": 10,
    }


def test_inherited_fields_and_fixed_constants(tmp_path: Path):
    model = _load(
        tmp_path,
        "class Base:\n"
        "    width_mm = 50\n"
        "    depth_mm = 40\n"
        "@component(name='Panel')\nclass Plate(Base):\n"
        "    width_mm = 60\n"
        "    HEIGHT = 10\n"
        "    _preview = False\n"
        "    def build(self):\n"
        "        assert not self._preview\n"
        "        return Box(self.width_mm, self.depth_mm, self.HEIGHT)\n"
        "model = Plate(80, depth_mm=30)\n"
        "assert Plate.__wrapped__.width_mm == 60\n"
        "assert Base.depth_mm == 40\n",
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {
        "width_mm": 80,
        "depth_mm": 30,
    }


def test_ordinary_component_calls_keep_fixed_defaults(tmp_path: Path):
    model = _load(
        tmp_path,
        "@component\nclass Plate:\n"
        "    width_mm = 60\n"
        "    def build(self):\n"
        "        return Box(self.width_mm, 40, 10)\n"
        "Plate()\n"
        "Plate(width_mm=70)\n",
    )
    assert not model.parameters
    assert len(model.objects) == 2


def test_parent_and_local_identity(tmp_path: Path):
    model = _load(
        tmp_path,
        "shared_mm = 60\n"
        "@component\nclass Plate:\n"
        "    width_mm = 50\n"
        "    depth_mm = 40\n"
        "    def build(self):\n"
        "        return Box(self.width_mm, self.depth_mm, 10)\n"
        "left = Plate(width_mm=shared_mm, depth_mm=Parameter('left__depth_mm', 35))\n"
        "left.copy(name='copy')\n"
        "Plate(width_mm=shared_mm, depth_mm=Parameter('right__depth_mm', 45))\n",
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {
        "shared_mm": 60,
        "left__depth_mm": 35,
        "right__depth_mm": 45,
    }


def test_component_root_diagnostics(tmp_path: Path, caplog: pytest.LogCaptureFixture):
    model = _load(
        tmp_path,
        "@component\nclass Plate:\n"
        "    width_mm = 60\n"
        "    depth_mm = 40\n"
        "    unused_mm = 5\n"
        "    def build(self):\n"
        "        return Box(self.width_mm, num(self.depth_mm), 10)\n"
        "model = Plate()\n",
    )
    assert [p.name for p in model.parameters] == ["width_mm"]
    assert "depth_mm read via num(); no native dependency" in caplog.text
    assert "Unused parameter unused_mm" in caplog.text


@pytest.mark.parametrize("call", ["Plate(80, width_mm=70)", "Plate(other=70)"])
def test_invalid_fields(tmp_path: Path, call: str):
    with pytest.raises(ForgeError, match="Unknown or repeated"):
        _load(
            tmp_path,
            "@component\nclass Plate:\n"
            "    width_mm = 60\n"
            "    def build(self):\n"
            "        return Box(self.width_mm, 40, 10)\n"
            f"model = {call}\n",
        )


def test_distinct_local_parameters_cannot_share_name(tmp_path: Path):
    with pytest.raises(ForgeError) as caught:
        _load(
            tmp_path,
            "@component\nclass Plate:\n"
            "    width_mm = 60\n"
            "    def build(self):\n"
            "        return Box(self.width_mm, 40, 10)\n"
            "Plate(width_mm=Parameter('local_mm', 40))\n"
            "Plate(width_mm=Parameter('local_mm', 40))\n",
        )
    assert caught.value.code == "PARAMETER_NAME_CONFLICT"


def test_root_preserves_passed_parameter_identity(tmp_path: Path):
    model = _load(
        tmp_path,
        "outer_mm = 60\n"
        "@component\nclass Plate:\n"
        "    width_mm = 50\n"
        "    def build(self):\n"
        "        return Box(self.width_mm, 40, 10)\n"
        "model = Plate(width_mm=outer_mm)\n",
    )
    assert [p.name for p in model.parameters] == ["outer_mm"]


def test_nested_constructor_inputs_remain_ordinary(tmp_path: Path):
    model = _load(
        tmp_path,
        "@component\nclass Plate:\n"
        "    def __init__(self, width_mm=60):\n"
        "        assert type(width_mm) is int\n"
        "        self.width = width_mm\n"
        "    def build(self):\n"
        "        return Box(self.width, 40, 10)\n"
        "Plate()\n",
    )
    assert not model.parameters


def _load(tmp_path: Path, source: str):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, Parameter, component, num\n" + source,
        encoding="utf-8",
    )
    return Forge().load_file_model(path)
