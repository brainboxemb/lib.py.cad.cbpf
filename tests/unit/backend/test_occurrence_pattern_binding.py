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
from cbpf.ir import BoxIR, ComponentIR, ModelIR, OccurrencePatternIR, ShapeIR
from cbpf.ir.component import PlacementIR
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
    with pytest.raises(ForgeError, match="Occurrence patterns"):
        Plan.from_model(model)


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
