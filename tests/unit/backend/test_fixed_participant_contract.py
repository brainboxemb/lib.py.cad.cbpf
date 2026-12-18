"""Verify a candidate fixed-participant cut contract without public authoring."""

from dataclasses import replace

import pytest

from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    observe_fixed_owner,
    validate_transition,
)
from cbpf.shared.diagnostics import ForgeError


def _ledger():
    execution: BodyExecution[int, int] = BodyExecution()
    execution.record((10,), feature=100)
    execution.record((20,), feature=200)
    execution.record(())
    execution.record(None)
    execution.record((30, 31))
    execution.record((40,))
    execution.record((40,), consumed=(40,))
    return execution


@pytest.mark.parametrize(
    "indices",
    [
        (),
        (0,),
        (0, 0),
        (0, -1),
        (0, 7),
        (0, 2),
        (0, 3),
        (0, 4),
        (0, 5),
        (0, True),
    ],
)
def test_fixed_operand_rejection_preserves_live_results(indices):
    """Given: Distinct current, stale, empty and multi-member material results.
    When: Resolve an invalid fixed selection of result indices.
    Then: Reject it atomically and retain valid ordered operands and history.
    """
    execution = _ledger()
    with pytest.raises(ForgeError):
        execution.fixed_operands(indices)
    assert execution.fixed_operands((1, 0)) == (20, 10)
    assert execution.final((0, 1, 2, 4, 6)) == (10, 20, 30, 31, 40)
    assert execution.feature(0) == 100
    assert execution.feature(1) == 200


def _command():
    return (
        ExtrudeCommand(2, "positive", operation="cut", all_profiles=True)
        .bind_targets(("B", "A"))
        .bind_sketch(7, ())
    )


def test_fixed_target_binding_is_distinct_from_scalar_binding():
    """Given: A finite extrusion cut and two ordered distinct bodies.
    When: Bind fixed targets and serialize the command.
    Then: Emit one explicit target list and preserve the separate scalar path.
    """
    command = _command()
    assert command.to_dict() == {
        "command": "solid.extrude",
        "params": {
            "sketch": 7,
            "direction": "positive",
            "operation": "cut",
            "distance": 2,
            "targets": ["B", "A"],
            "profiles": "all",
        },
    }
    with pytest.raises(ValueError):
        command.bind("A", None)
    with pytest.raises(ValueError):
        command.bind_targets(("A", "B"))
    scalar = ExtrudeCommand(2, "positive", operation="cut").bind("A", None)
    assert scalar.bind_sketch(7, ()).to_dict()["params"]["targets"] == ["A"]


@pytest.mark.parametrize("targets", [(), ("A",), ("A", "A"), ("A", "")])
def test_invalid_fixed_target_binding(targets):
    """Given: An empty, singleton, duplicated or invalid body-name selection.
    When: Attempt fixed-target binding.
    Then: Reject the invalid selection before serialization.
    """
    with pytest.raises(ValueError):
        ExtrudeCommand(2, "positive", operation="cut").bind_targets(targets)


@pytest.mark.parametrize(
    "changes",
    [
        {"operation": "new"},
        {"operation": "join"},
        {"target": "A"},
        {"body_name": "Named"},
        {"distance": None},
        {"through_all": True},
    ],
)
def test_fixed_target_binding_refuses_other_operations(changes):
    """Given: An extrusion outside the bounded finite fixed-target cut scope.
    When: Attempt fixed-target binding.
    Then: Reject the operation rather than changing its meaning.
    """
    command = replace(ExtrudeCommand(2, "positive", operation="cut"), **changes)
    with pytest.raises(ValueError):
        command.bind_targets(("A", "B"))


def _response():
    return {
        "bodies": ["Completed", "A", "Sentinel", "B"],
        "created_bodies": [],
        "changed_bodies": ["A"],
        "removed_bodies": [],
        "feature": 42,
    }


def _root_snapshot():
    return {
        "components": [
            {"id": 0, "bodies": ["A", "B", "Sentinel"]},
            {"id": 1, "bodies": ["Completed"]},
            {"id": 2, "bodies": []},
        ]
    }


def _validate(response, command=None, **options):
    live = {"A", "B", "Sentinel"}
    completed = {"Completed"}
    kwargs = {
        "target": None,
        "tool": None,
        "live": live,
        "completed": completed,
        "expected_name": None,
        "native_owner": None,
        "fixed_owner_before": observe_fixed_owner(_root_snapshot(), 0, live, completed),
        "fixed_owner_after": _root_snapshot(),
    }
    return validate_transition(command or _command(), response, **(kwargs | options))


@pytest.mark.parametrize(
    ("removed", "created", "changed", "expected"),
    [
        ([], [], [], ("B", "A")),
        ([], [], ["A"], ("B", "A")),
        (["B"], ["A2"], ["A"], ("A", "A2")),
        (["B", "A"], ["A2", "A3"], [], ("A2", "A3")),
        (["A", "B"], [], [], ()),
        (["A"], [], [], ("B",)),
    ],
)
@pytest.mark.verifies("VER-SC-SHAPE-JOINT-CUT-EFFECT", id="TEST-JOINT-CUT-EFFECT-ORDER")
def test_fixed_participant_transition_preserves_exact_order(
    removed, created, changed, expected
):
    """Given: A joint cut response with retained, removed or newly created bodies.
    When: Validate the exact effects and record the joint result.
    Then: Consume both selected results, preserve ordering and unrelated history.
    """
    response = _response()
    response.update(
        bodies=sorted(
            ({"A", "B", "Sentinel", "Completed"} - set(removed)) | set(created)
        ),
        removed_bodies=removed,
        created_bodies=created,
        changed_bodies=changed,
    )
    after = _root_snapshot()
    after["components"][0]["bodies"] = ["Sentinel", *expected]
    transition = _validate(response, fixed_owner_after=after)
    assert transition == ValidatedTransition(expected, ("B", "A"), 42, None)
    execution: BodyExecution[str, int] = BodyExecution()
    execution.record(("A",), feature=1)
    execution.record(("B",), feature=2)
    execution.record(("Sentinel",), feature=3)
    assert execution.fixed_operands((1, 0)) == transition.consumed
    execution.record(
        transition.identities, consumed=transition.consumed, feature=transition.feature
    )
    assert execution.final((2, 3)) == ("Sentinel", *expected)
    assert execution.feature(0) == 1 and execution.feature(1) == 2
    assert execution.feature(3) == 42


@pytest.mark.parametrize(
    "changes",
    [
        {"bodies": ["A", "B", "Sentinel"]},
        {"bodies": ["A", "B", "Sentinel", "Completed", "Foreign"]},
        {"bodies": ["A", "B", "Completed"]},
        {"changed_bodies": ["Sentinel"]},
        {"changed_bodies": ["Completed"]},
        {"removed_bodies": ["Sentinel"]},
        {"removed_bodies": ["Completed"]},
        {"removed_bodies": ["A"], "changed_bodies": ["A"]},
        {"created_bodies": ["A"]},
        {"created_bodies": ["Completed"]},
        {"created_bodies": ["New"]},
        {"created_bodies": ["New", "New"]},
        {"changed_bodies": ["A", "A"]},
        {"removed_bodies": None},
        {"feature": True},
        {"feature": -1},
        {"feature": None},
    ],
)
@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-EFFECT", id="TEST-JOINT-CUT-EFFECT-INVALID"
)
def test_fixed_participant_rejects_inconsistent_effects(changes):
    """Given: A malformed or inconsistent complete document inventory or effect list.
    When: Validate the joint cut response.
    Then: Reject it without accepting any material transition.
    """
    with pytest.raises(ForgeError):
        _validate(_response() | changes)


@pytest.mark.parametrize(
    "options",
    [
        {"target": "A"},
        {"tool": "B"},
        {"native_owner": 1},
        {"expected_name": "Named"},
        {"named_feature": True},
        {"join_required": True},
        {"sheet_history": True},
        {"dependent": "Sentinel"},
        {"expected_new_bodies": 2},
        {"live": {"A", "Sentinel"}},
        {"completed": {"B", "Completed"}},
    ],
)
def test_fixed_participant_rejects_invalid_scope(options):
    """Given: A fixed-target command with conflicting execution scope or ownership.
    When: Validate its effects.
    Then: Reject unsupported scope instead of applying scalar semantics.
    """
    with pytest.raises(ForgeError):
        _validate(_response(), **options)


@pytest.mark.parametrize(
    "changes",
    [
        {"targets": ("A",)},
        {"targets": ("A", "A")},
        {"targets": ("A", "Completed")},
        {"targets": ("A", "Missing")},
        {"operation": "join"},
        {"target": "A"},
        {"body_name": "Named"},
        {"through_all": True},
        {"distance": None},
    ],
)
def test_fixed_participant_rejects_invalid_bound_command(changes):
    """Given: An invalid directly constructed fixed-target extrusion command.
    When: Validate the returned effects.
    Then: Reject malformed targets and unsupported operation types.
    """
    with pytest.raises(ForgeError):
        _validate(_response(), command=replace(_command(), **changes))


def _owner_snapshot():
    return {
        "components": [
            {"id": 0, "bodies": ["Completed"]},
            {"id": 1, "bodies": ["A", "B", "Sentinel"]},
            {"id": 2, "bodies": []},
        ]
    }


@pytest.mark.parametrize(
    "defect", ["missing", "duplicate", "foreign", "wrong", "owner", "definition"]
)
def test_fixed_owner_observation_refuses_bad_inventory(defect):
    """Given: An invalid component ownership snapshot before the cut.
    When: Observe the exact current material owner.
    Then: Refuse the invalid inventory before any material edit.
    """
    snapshot = _owner_snapshot()
    root, local, other = snapshot["components"]
    if defect == "missing":
        local["bodies"].remove("B")
    elif defect == "duplicate":
        other["bodies"].append("A")
    elif defect == "foreign":
        root["bodies"].append("Unknown")
    elif defect == "wrong":
        local["bodies"].remove("B")
        root["bodies"].append("B")
    elif defect == "owner":
        local["id"] = 3
    else:
        other["id"] = 1
    with pytest.raises(ForgeError):
        observe_fixed_owner(snapshot, 1, {"A", "B", "Sentinel"}, {"Completed"})


@pytest.mark.parametrize("empty", [False, True])
@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-EFFECT", id="TEST-JOINT-CUT-EFFECT-COMPONENT"
)
def test_component_fixed_transition_checks_exact_ownership(empty):
    """Given: A component-local cut with split or completely consumed material.
    When: Validate the command effects and independent ownership observation.
    Then: Retain the unselected bodies and require the active definition.
    """
    live = {"A", "B", "Sentinel"}
    completed = {"Completed"}
    before = observe_fixed_owner(_owner_snapshot(), 1, live, completed)
    response = _response()
    response.update(
        bodies=["Completed", "Sentinel"]
        if empty
        else ["Completed", "Sentinel", "A", "A2"],
        removed_bodies=["A", "B"] if empty else ["B"],
        changed_bodies=[] if empty else ["A"],
        created_bodies=[] if empty else ["A2"],
    )
    after = _owner_snapshot()
    after["components"][1]["bodies"] = (
        ["Sentinel"] if empty else ["Sentinel", "A", "A2"]
    )
    expected = () if empty else ("A", "A2")
    assert _validate(
        response, native_owner=1, fixed_owner_before=before, fixed_owner_after=after
    ) == ValidatedTransition(expected, ("B", "A"), 42, None)


@pytest.mark.parametrize(
    "defect",
    ["created", "completed", "retained", "duplicate", "lost-empty", "extra-empty"],
)
@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-EFFECT", id="TEST-JOINT-CUT-EFFECT-COMPONENT-OWNER"
)
def test_component_fixed_transition_refuses_reparenting(defect):
    """Given: Correct cut effects but inconsistent post-cut body ownership.
    When: Validate the proposed material transition.
    Then: Reject incorrect ownership without committing the ledger.
    """
    before = observe_fixed_owner(
        _owner_snapshot(), 1, {"A", "B", "Sentinel"}, {"Completed"}
    )
    response = _response() | {
        "bodies": ["Completed", "Sentinel", "A", "A2"],
        "removed_bodies": ["B"],
        "changed_bodies": ["A"],
        "created_bodies": ["A2"],
    }
    after = _owner_snapshot()
    root, local, other = after["components"]
    local["bodies"] = ["Sentinel", "A", "A2"]
    if defect == "completed":
        root["bodies"].remove("Completed")
        other["bodies"].append("Completed")
    elif defect == "duplicate":
        other["bodies"].append("A")
    elif defect == "lost-empty":
        after["components"].pop()
    elif defect == "extra-empty":
        after["components"].append({"id": 3, "bodies": []})
    else:
        body = "A2" if defect == "created" else "A"
        local["bodies"].remove(body)
        other["bodies"].append(body)
    with pytest.raises(ForgeError):
        _validate(
            response, native_owner=1, fixed_owner_before=before, fixed_owner_after=after
        )


@pytest.mark.parametrize(
    "defect",
    [
        "created",
        "completed",
        "retained",
        "duplicate",
        "lost-empty",
        "extra-empty",
        "missing-before",
        "missing-after",
    ],
)
@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-EFFECT", id="TEST-JOINT-CUT-EFFECT-ROOT-OWNER"
)
def test_root_fixed_transition_refuses_reparenting(defect):
    """Given: Correct cut effects but an invalid root or foreign ownership partition.
    When: Validate the proposed material transition.
    Then: Reject it before committing the material result.
    """
    before = observe_fixed_owner(
        _root_snapshot(), 0, {"A", "B", "Sentinel"}, {"Completed"}
    )
    response = _response() | {
        "bodies": ["Completed", "Sentinel", "A", "A2"],
        "removed_bodies": ["B"],
        "changed_bodies": ["A"],
        "created_bodies": ["A2"],
    }
    after = _root_snapshot()
    root, foreign, empty = after["components"]
    root["bodies"] = ["Sentinel", "A", "A2"]
    if defect == "completed":
        foreign["bodies"].remove("Completed")
        root["bodies"].append("Completed")
    elif defect == "duplicate":
        empty["bodies"].append("A")
    elif defect == "lost-empty":
        after["components"].pop()
    elif defect == "extra-empty":
        after["components"].append({"id": 3, "bodies": []})
    elif defect in {"created", "retained"}:
        body = "A2" if defect == "created" else "A"
        root["bodies"].remove(body)
        foreign["bodies"].append(body)
    with pytest.raises(ForgeError):
        _validate(
            response,
            fixed_owner_before=None if defect == "missing-before" else before,
            fixed_owner_after=None if defect == "missing-after" else after,
        )
