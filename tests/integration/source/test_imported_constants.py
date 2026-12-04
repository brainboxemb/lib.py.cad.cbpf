"""Real Python imports and local component-root parameter binding."""

from pathlib import Path

import pytest

from forge.forge import Forge

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"


@pytest.mark.parametrize("patterned", [True, False])
def test_imported_component_fixed_constants(monkeypatch, patterned):
    """Given: A normal imported geometry class with plain fixed constants.
    When: Load either selected local component root.
    Then: Only the two inputs are editable and derived geometry stays symbolic.
    """
    monkeypatch.syspath_prepend(str(FIXTURES))
    model = Forge().load_model(
        "from forge import component\n"
        "from imported_constants_geometry import ImportedGeometry, COUNT\n"
        "assert type(COUNT) is int and list(range(COUNT)) == [0, 1, 2]\n"
        "@component\n"
        "class Selected(ImportedGeometry):\n"
        "    pass\n"
        f"model = Selected(patterned={patterned!r})\n"
    )
    assert {parameter.name for parameter in model.parameters} == {
        "length_mm",
        "key_height_mm",
    }
    (component,) = model.objects
    (body,) = component.objects
    geometry = body.geometry
    if patterned:
        assert geometry.length.evaluate() == 20
    else:
        assert geometry.length == 10
    assert geometry.width.evaluate() == 9
    assert geometry.height.evaluate() == 12.5
