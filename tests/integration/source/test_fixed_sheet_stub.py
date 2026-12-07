"""Fixed source arguments through the real scripted transport."""

import json
from pathlib import Path

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.forge import Forge

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures" / "s121_rail"
_SOURCE = """
from cbpf import Assembly, Circle2D, Rectangle2D, Sketch, component

EQUAL_CM = 10
DEPTH_MM = 80
PROFILE_MM = 15
LONG_MM = 120

class RailGeometry:
    depth_mm = 120

    def build(self):
        with Sketch("Blank") as blank:
            Rectangle2D(80, self.depth_mm)
        sheet = blank.sheet_metal(
            thickness=2, bend_radius=2, rule_name="Sheet Rule",
        )
        with Sketch("Required", offset=2) as required:
            Circle2D(d=4).move(x=-15, y=0)
        sheet = sheet - required.extrude(-4)
        with Sketch("Optional", offset=2) as optional:
            Circle2D(d=4).move(x=-15, y=35)
        tool = optional.extrude(-4)
        sheet = sheet - tool
        with Sketch("Fold line") as sketch:
            line = sketch.line(
                start=(20, -self.depth_mm / 2),
                end=(20, self.depth_mm / 2),
            )
        sheet = sheet.fold(line=line, angle=90, fixed=(-30, 0, 0))
        return sheet.feature_suppress_when(tool, self.depth_mm, below=100)

Rail0 = component(name="Rail0")(RailGeometry)
Rail1 = component(name="Rail1")(RailGeometry)
Rail2 = component(name="Rail2")(RailGeometry)
Rail3 = component(name="Rail3")(RailGeometry)

with Assembly("Fixture") as model:
    first = Rail0(depth_mm=EQUAL_CM)
    first.copy(name="Linked").at(x=100)
    Rail1(depth_mm=DEPTH_MM - 2 * PROFILE_MM).at(x=200)
    Rail2(depth_mm=50).at(x=300)
    Rail3(depth_mm=LONG_MM).at(x=400)
"""


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES",
    id="TEST-CONFIG-SOURCE-FIXED-EXPRESSIONS-STUB",
)
def test_fixed_expression_source_to_stub(tmp_path):
    """Given: Fixed expressions and independent S119 native wire evidence.
    When: Load reusable geometry and execute through the scripted transport.
    Then: Bind the exact cuts and linked occurrence without native parameters.
    """
    fixture = json.loads((FIXTURES / "fixed-switch-connector.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge = Forge()
    forge.configure_backend(backend)
    path = tmp_path / "model.py"
    path.write_text(_SOURCE)
    model = forge.load_file_model(path)
    assert model.parameters == ()
    config = model.configuration
    assert config is not None
    assert config.columns == ()
    assert [switch.parameter for switch in config.switches] == [100, 50, 50, 120]
    assert [switch.initially_suppressed for switch in config.switches] == [
        False,
        True,
        True,
        False,
    ]
    with forge:
        result = forge.execute(model)
    assert result.simulated
    owners = [item for item in result.created_components if item.bodies]
    assert len(owners) == 4
    (copy,) = result.created_occurrences
    assert copy.component == owners[0].component
    requests = [item["request"] for item in backend.trace if "request" in item]
    assert requests == [item["request"] for item in fixture]
    commands = [command.to_dict() for command in backend.last_commands]
    assert not any(
        item["command"].startswith("config.") or item["command"] == "parameters.add"
        for item in commands
    )
    fixed_ids = [item["params"]["feature"] for item in commands[-4:]]
    assert [item["command"] for item in commands[-4:]] == ["timeline.inspect"] * 4
    assert fixed_ids == [10, 20, 30, 40]
    assert set(fixed_ids) <= set(result.created_features)
    inserted = [
        item["params"]["feature"]
        for item in commands
        if item["command"] == "timeline.add"
    ]
    assert len(inserted) == 2
    assert all(entry["suppressed"] is True for entry in inserted)
    assert {tuple(entry["targets"]) for entry in inserted} == {
        owners[1].bodies,
        owners[2].bodies,
    }
