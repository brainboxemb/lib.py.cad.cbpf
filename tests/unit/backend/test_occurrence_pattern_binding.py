"""Assembly planning and observed occurrence-pattern effects."""

from copy import deepcopy

import pytest

from cbpf.backend.core.assembly import plan_assembly
from cbpf.backend.core.contracts import ComponentResult
from cbpf.backend.mitcad.plan import Plan
from cbpf.backend.solidcraft.assembly_ownership import (
    validate_occurrence_pattern_transition,
    verify_assembly_ownership,
)
from cbpf.backend.solidcraft.commands.pattern import OccurrencePatternCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.backend.solidcraft.translators.sketch_pattern import translate_pattern
from cbpf.ir import (
    BodyPatternIR,
    BoxIR,
    ComponentIR,
    ModelIR,
    OccurrencePatternIR,
    ShapeIR,
)
from cbpf.ir.component import PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch_pattern import PatternSourceIR, RectangularPatternIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-OCCURRENCE-PATTERN-PLAN", id="TEST-OCCURRENCE-PATTERN-PLAN")
def test_pattern_plan_and_exact_wire_binding():
    """Given: A neutral pattern after an authored placement.
    When: Plan and bind the observed root identity.
    Then: Keep intent separate from wire IDs and reject MitCAD execution.
    """
    part = ComponentIR("Part", (ShapeIR(BoxIR(6, 4, 4)),))
    place = PlacementIR(part, "at", (20, 5, 0))
    row = OccurrencePatternIR(part, 3, 15, (0, 1, 0))
    model = ModelIR((part, place, row))
    plan = plan_assembly(model.objects)
    assert plan.placements[0].action is place
    assert plan.patterns[0].action is row
    assert plan.patterns[0].owner is None
    wire = OccurrencePatternCommand(7, "count_n", "pitch_mm", (0, 1, 0))
    assert wire.to_dict() == {
        "command": "solid.pattern.rectangular",
        "params": {
            "occurrences": [[7]],
            "count1": "count_n",
            "spacing1": "pitch_mm",
            "dir1": [0, 1, 0],
        },
    }
    authored = model.to_dict()
    with pytest.raises(ForgeError) as caught:
        Plan.from_model(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == authored


@pytest.mark.parametrize("count", [1, 4])
@pytest.mark.parametrize(
    "extent_mode, distance_value", [(False, 90), (True, 90), (False, -90)]
)
def test_shared_row_wire_retains_existing_command_fields(
    count, extent_mode, distance_value
):
    """Given: A named count and pitch or extent in the existing domains.
    When: Lower the independent body, sketch and applicable occurrence rows.
    Then: Preserve the exact quantity fields, source binding and initial pitch.
    """
    quantity = ParameterIR("count_count", LiteralIR(count), "")
    distance = ParameterIR("distance_mm", LiteralIR(distance_value), "mm")
    spacing = None if extent_mode else distance
    extent = distance if extent_mode else None
    seed = ShapeIR(BoxIR(6, 4, 4))
    body = BodyPatternIR(
        seed,
        "linear",
        (quantity,),
        () if spacing is None else (spacing,),
        (1, 0, 0),
        extent=extent,
    )
    sketch = RectangularPatternIR(
        PatternSourceIR(0),
        quantity,
        spacing,
        1,
        None,
        (1, 0),
        None,
        "start",
        "start",
        False,
        False,
        extent=extent,
    )
    shape_fields = ShapeTranslator().translate_shape(ShapeIR(body))[-1].command.params
    command = translate_pattern(sketch)
    for fields, count_key, pitch_key in (
        (shape_fields, "count1", "spacing1"),
        (command.params, "count", "spacing"),
    ):
        assert fields[count_key] == "count_count"
        if extent_mode:
            assert fields["distance1"] == "count_extent"
            assert fields["extent1"] == "distance_mm"
            assert pitch_key not in fields
        else:
            assert fields[pitch_key] == "distance_mm"
            assert "distance1" not in fields and "extent1" not in fields
    pitch = (
        (0 if count == 1 else distance_value / (count - 1))
        if extent_mode
        else distance_value
    )
    assert command.grid.pitch == (pitch, pitch)
    if not extent_mode:
        part = ComponentIR("Part", (seed,))
        row = OccurrencePatternIR(part, quantity, distance, (1, 0, 0))
        wire = OccurrencePatternCommand(
            7, native_scalar(row.count, ""), native_scalar(row.spacing), row.direction
        )
        assert wire.to_dict()["params"] == {
            "occurrences": [[7]],
            "count1": "count_count",
            "spacing1": "distance_mm",
            "dir1": [1, 0, 0],
        }


def _snapshots():
    source = {
        "id": 7,
        "transform": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
    }
    before = {
        "components": [
            {"id": 0, "bodies": ["Sentinel"], "children": [{"id": 7}]},
            {
                "id": 3,
                "parent": 0,
                "bodies": ["Block"],
                "children": [],
                "occurrences": [source],
            },
        ]
    }
    after = deepcopy(before)
    after["components"][0]["children"].append({"id": 8})
    generated = deepcopy(source)
    generated["id"] = 8
    generated["transform"][3][0] = 15
    after["components"][1]["occurrences"].append(generated)
    return before, after


@pytest.mark.verifies(
    "VER-OCCURRENCE-PATTERN-EFFECTS", id="TEST-OCCURRENCE-PATTERN-EFFECTS"
)
@pytest.mark.parametrize("count", [1, 2])
def test_exact_pattern_effects(count):
    """Given: An observed root source and managed feature.
    When: Validate the exact additions, including count one.
    Then: Retain producer evidence independently of authored copies.
    """
    before, after = _snapshots()
    if count == 1:
        after = deepcopy(before)
    reply = {"feature": 11, "occurrences": [8] if count == 2 else []}
    result = validate_occurrence_pattern_transition(
        before, after, reply, component=3, source=7, count=count
    )
    assert result.generated_occurrences == ((8,) if count == 2 else ())
    assert (result.feature, result.component, result.source, result.parent) == (
        11,
        3,
        7,
        0,
    )
    verify_assembly_ownership(
        after, [ComponentResult(3, 7, "Part", ("Block",), False)], [], (result,)
    )


@pytest.mark.parametrize(
    "defect",
    ["missing-feature", "duplicate", "foreign", "body", "root", "pose", "warning"],
)
def test_reject_inconsistent_pattern_effects(defect):
    """Given: A malformed managed pattern reply or changed ownership.
    When: Validate the observed occurrence effects.
    Then: Reject the inconsistent result explicitly.
    """
    before, after = _snapshots()
    reply = {"feature": 11, "occurrences": [8]}
    if defect == "missing-feature":
        reply.pop("feature")
    elif defect == "duplicate":
        reply["occurrences"] = [8, 8]
    elif defect == "foreign":
        reply["occurrences"] = [9]
    elif defect == "body":
        after["components"][1]["bodies"].append("Unexpected")
    elif defect == "root":
        after["components"][0]["children"].pop()
    elif defect == "pose":
        after["components"][1]["occurrences"][0]["transform"][3][0] = 30
    elif defect == "warning":
        reply["warning"] = "unmanaged placements"
    with pytest.raises(ForgeError) as caught:
        validate_occurrence_pattern_transition(
            before, after, reply, component=3, source=7, count=2
        )
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"
