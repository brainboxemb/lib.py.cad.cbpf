"""Source regression extracted from the actual Simple MFT rail assembly."""

from pathlib import Path

import pytest

from cbpf.forge import Forge
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.history import receiver_history
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import BooleanIR, ShapeIR
from cbpf.ir.sketch import SketchIR

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures" / "s121_rail"
_SOURCE = """
from cbpf import Material, assembly
from MountingRailLengthDriven import MountingRailLengthDriven

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")
WORKTOP_WIDTH_MM = 805
WORKTOP_DEPTH_MM = 555
SUPPORT_LENGTH_MM = 1000
PROFILE_DEPTH_MM = 18
PROFILE_WIDTH_MM = 27


@assembly
class RailAssembly:
    def build(self):
        rail_x_mm = -WORKTOP_WIDTH_MM / 2 + PROFILE_DEPTH_MM
        rail_y_mm = WORKTOP_DEPTH_MM / 2 - PROFILE_DEPTH_MM
        rail_z_mm = -PROFILE_WIDTH_MM / 2
        rail = MountingRailLengthDriven.with_material(STEEL)
        rail.instance(
            name="Upper rail", length_mm=SUPPORT_LENGTH_MM,
        ).at(x=rail_x_mm, y=rail_y_mm, z=rail_z_mm, rotation=(0, -90, -90))
        rail.instance(
            name="Lower rail", length_mm=SUPPORT_LENGTH_MM,
        ).at(x=rail_x_mm, y=-rail_y_mm, z=rail_z_mm, rotation=(0, 90, -90))
        rail.instance(
            name="Left rail", length_mm=WORKTOP_DEPTH_MM - 2 * PROFILE_DEPTH_MM,
        ).at(x=rail_x_mm, y=-rail_y_mm, z=rail_z_mm, rotation=(0, -90, 0))


model = RailAssembly()
"""


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES",
    id="TEST-CONFIG-SOURCE-ACTUAL-FIXED-RAILS",
)
def test_actual_fixed_rail_argument_binding(tmp_path):
    """Given: The unchanged catalog rail classes and original assembly arguments.
    When: Load the three-rail source via normal Python imports and model loading.
    Then: Two definitions, three occurrences and exact fixed cut intents survive.
    """
    for name in ("MountingRailLengthDriven", "MountingRailM8"):
        text = (FIXTURES / f"{name}.py.txt").read_text(encoding="utf-8")
        (tmp_path / f"{name}.py").write_text(text, encoding="utf-8")
    source_path = tmp_path / "model.py"
    source_path.write_text(_SOURCE, encoding="utf-8")
    forge = Forge()
    forge.set_import_paths([str(tmp_path)])
    model = forge.load_file_model(source_path)
    assert model.parameters == ()
    (assembly,) = model.objects
    assert isinstance(assembly, ComponentIR)
    definitions = [
        item for item in assembly.objects if isinstance(item, ComponentIR)
    ]
    (upper, left) = definitions
    (lower,) = [
        item for item in assembly.objects if isinstance(item, OccurrenceIR)
    ]
    assert lower.source is upper
    assert (upper.occurrence_name, lower.name, left.occurrence_name) == (
        "Upper rail",
        "Lower rail",
        "Left rail",
    )
    placements = [
        item for item in assembly.objects if isinstance(item, PlacementIR)
    ]
    assert len(placements) == 3
    for action, target, xyz, rotation in zip(
        placements,
        (upper, lower, left),
        ((-384.5, 259.5, -13.5), (-384.5, -259.5, -13.5), (-384.5, -259.5, -13.5)),
        ((0, -90, -90), (0, 90, -90), (0, -90, 0)),
        strict=True,
    ):
        assert action.target is target
        assert tuple(scalar_value(value) for value in action.xyz) == xyz
        assert action.rotation == rotation
    config = model.configuration
    assert config is not None
    assert config.columns == ()
    assert config.rows == (("Default", ()),)
    assert len(config.switches) == 2
    for definition, switch, length, counts in zip(
        definitions,
        config.switches,
        (1000, 519),
        ((20, 10, 10), (11, 5, 5)),
        strict=True,
    ):
        (body,) = definition.objects
        assert isinstance(body, ShapeIR)
        cuts = [
            node
            for node in receiver_history(body)
            if isinstance(node.geometry, BooleanIR)
            and node.geometry.operation == "cut"
        ]
        optional, required = cuts
        assert switch.feature is optional
        assert switch.parameter == length
        assert switch.below == 91.7
        assert not switch.initially_suppressed
        actual = []
        for cut in (required, optional):
            tool = cut.geometry
            assert isinstance(tool, BooleanIR)
            extrusion = tool.right.geometry
            assert isinstance(extrusion, ExtrudeIR)
            sketch = extrusion.source
            assert isinstance(sketch, SketchIR)
            actual.extend(scalar_value(pattern.count) for pattern in sketch.patterns)
        assert tuple(actual) == counts
