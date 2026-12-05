"""Explicit imported component roots retain native parameter intent (#464)."""

from pathlib import Path

import pytest

from forge import ForgeError
from forge.forge import Forge


@pytest.fixture(autouse=True)
def imported_geometry_path(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "fixtures"))


@pytest.mark.parametrize(
    "root",
    [
        "model = Part()",
        "model: object = Part()",
        "model = Part().with_material(PETG).with_appearance('#112233')",
        "model = Part().with_appearance('#112233').with_material(PETG)",
    ],
)
def test_imported_component_root_parameters(root):
    source = (
        "from forge import Material\n"
        "from imported_component_geometry import ImportedPart as Part\n"
        "PETG = Material('PETG', density_g_cm3=1.27)\n" + root
    )
    model = Forge().load_model(source)
    assert {p.name: (p.unit, p.evaluate()) for p in model.parameters} == {
        "length_mm": ("mm", 10),
        "height_mm": ("mm", 5),
    }
    assert len(model.objects) == 1


def test_imported_root_matches_local_root():
    local = Forge().load_model(
        "from forge import Box, component\n"
        "@component\n"
        "class Part:\n"
        "    length_mm = 10\n"
        "    height_mm = 5\n"
        "    def build(self):\n"
        "        return Box(self.length_mm, self.length_mm / 2, self.height_mm * 2)\n"
        "model = Part()\n"
    )
    imported = Forge().load_model(
        "from imported_component_geometry import ImportedPart\nmodel = ImportedPart()\n"
    )
    assert imported.parameters == local.parameters


def test_imported_root_only_evaluates_argument_once():
    model = Forge().load_model(
        "from imported_component_geometry import ImportedPart\n"
        "calls = []\n"
        "def argument():\n"
        "    calls.append(1)\n"
        "    return 12\n"
        "model = ImportedPart(length_mm=argument())\n"
        "assert calls == [1]\n"
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {
        "length_mm": 12,
        "height_mm": 5,
    }


def test_imported_root_does_not_bind_child_defaults():
    model = Forge().load_model(
        "from imported_component_geometry import ImportedAssembly\n"
        "model = ImportedAssembly()\n"
    )
    assert [p.name for p in model.parameters] == ["offset_mm"]


def test_plain_imported_helper_remains_unbound():
    model = Forge().load_model(
        "from imported_component_geometry import ordinary_helper\n"
        "model = ordinary_helper()\n"
    )
    assert not model.parameters


@pytest.mark.parametrize(
    "suffix",
    [
        "model = ImportedPart()\n",
        "ImportedPart = None\n",
    ],
)
def test_imported_root_rebinding_is_rejected(suffix):
    with pytest.raises(ForgeError) as error:
        Forge().load_model(
            "from imported_component_geometry import ImportedPart\n"
            "model = ImportedPart()\n" + suffix
        )
    assert error.value.code == "AMBIGUOUS_MODEL_ROOT"
