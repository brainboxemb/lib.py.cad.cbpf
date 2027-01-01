"""Pure native body response rules with independently supplied evidence."""

from copy import deepcopy

import pytest

from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.backend.solidcraft.commands.box import BoxCommand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.mirror import MirrorCommand
from cbpf.backend.solidcraft.commands.naming import CopyBodyCommand, RenameBodyCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.results import (
    BodyResponse,
    ValidatedTransition,
    feature_identity,
    normalize_response,
    reconcile_feature_effects,
    result_bodies,
    validate_transition,
    verify_body_owner,
)
from cbpf.backend.solidcraft.translators.plan import PlannedCommand
from cbpf.backend.solidcraft.translators.shape import _available
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize(
    ("target", "tool", "live", "move", "dependent", "response", "expected"),
    [
        (
            None,
            None,
            {"Existing"},
            False,
            None,
            {
                "created_bodies": ["New"],
                "changed_bodies": [],
                "removed_bodies": [],
                "bodies": ["Existing", "New", "OtherOwner"],
            },
            ("New",),
        ),
        (
            "Target",
            "Tool",
            {"Target", "Tool"},
            False,
            None,
            {
                "created_bodies": [],
                "changed_bodies": ["Target"],
                "removed_bodies": ["Tool"],
                "bodies": ["Target", "OtherOwner"],
            },
            ("Target",),
        ),
        (
            "Source",
            None,
            {"Source", "Mirror"},
            False,
            "Mirror",
            {
                "created_bodies": [],
                "changed_bodies": ["Mirror"],
                "removed_bodies": ["Source"],
                "bodies": ["Mirror", "OtherOwner"],
            },
            (),
        ),
        (
            "Target",
            None,
            {"Target"},
            True,
            None,
            {
                "created_bodies": [],
                "changed_bodies": ["Target"],
                "removed_bodies": [],
                "bodies": ["Target", "OtherOwner"],
            },
            ("Target",),
        ),
    ],
)
def test_result_bodies_accept_exact_effects(
    target, tool, live, move, dependent, response, expected
):
    """Given: A native new, combine, mirror removal or move response.
    When: Validate it against the earlier owner-local handles.
    Then: Retain the expected result without treating other owners as live.
    """
    assert (
        result_bodies(response, target, tool, live, move, dependent=dependent)
        == expected
    )


@pytest.mark.parametrize(
    ("patch", "message"),
    [
        ({"created_bodies": None}, "Missing body identity lists"),
        ({"bodies": ["Target", "Target"]}, "Missing body identity lists"),
        ({"changed_bodies": ["Alien"]}, "update its target"),
        ({"removed_bodies": []}, "consume only its tool"),
        ({"removed_bodies": ["Tool", "Alien"]}, "consume only its tool"),
        ({"created_bodies": ["Target"]}, "Inconsistent observed"),
        ({"bodies": ["Target", "Tool"]}, "Inconsistent observed"),
        ({"bodies": []}, "Inconsistent observed"),
    ],
)
def test_result_bodies_reject_invalid_combine_effect(patch, message):
    """Given: A corrupted native response to a combine.
    When: Validate the complete effect against the live target and tool.
    Then: Reject with the same stable execution diagnostic.
    """
    response = {
        "created_bodies": [],
        "changed_bodies": ["Target"],
        "removed_bodies": ["Tool"],
        "bodies": ["Target"],
        **patch,
    }
    with pytest.raises(ForgeError, match=message) as caught:
        result_bodies(response, "Target", "Tool", {"Target", "Tool"}, False)
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    assert caught.value.phase == "backend_execution"


@pytest.mark.verifies("VER-BMIRROR-PURE-RESULT", id="TEST-BMIRROR-PURE-RESULT")
def test_dependent_mirror_removal_cannot_change_an_unrelated_body():
    """Given: A known mirrored survivor and a response changing a third body.
    When: Validate removal of the mirrored source.
    Then: Reject the unrelated native effect.
    """
    response = {
        "created_bodies": [],
        "changed_bodies": ["Alien"],
        "removed_bodies": ["Source"],
        "bodies": ["Mirror", "Alien"],
    }
    with pytest.raises(ForgeError, match="update its target"):
        result_bodies(
            response,
            "Source",
            None,
            {"Source", "Mirror", "Alien"},
            False,
            dependent="Mirror",
        )


def test_copy_fallback_requests_observed_owner_without_mutating_identity():
    """Given: A linked native copy whose requested name differs from the result.
    When: Validate in a component and outside a component.
    Then: Only the component path may require independent owner evidence.
    """
    command = CopyBodyCommand("Requested", "Source")
    response = {
        "created_bodies": ["Observed"],
        "changed_bodies": [],
        "removed_bodies": [],
        "bodies": ["Source", "Observed"],
        "feature": 11,
    }
    context = {
        "target": "Source",
        "tool": None,
        "live": {"Source"},
        "completed": set(),
        "expected_name": None,
    }
    result = validate_transition(command, response, native_owner=17, **context)
    assert result == ValidatedTransition(("Observed",), (), 11, "Observed")
    with pytest.raises(ForgeError, match="copy did not preserve requested name"):
        validate_transition(command, response, native_owner=None, **context)
    context["completed"] = {"Observed"}
    with pytest.raises(ForgeError, match="another group"):
        validate_transition(command, response, native_owner=17, **context)


@pytest.mark.parametrize(
    "components",
    [
        [],
        [{"id": 18, "bodies": ["Observed"]}],
        [
            {"id": 17, "bodies": ["Observed"]},
            {"id": 18, "bodies": ["Observed"]},
        ],
    ],
)
def test_fallback_owner_requires_exact_observed_membership(components):
    """Given: Missing, foreign or duplicated native membership of a body.
    When: Validate the independently observed component tree.
    Then: Reject a successful copy reply without the exact owning definition.
    """
    with pytest.raises(ForgeError, match="does not belong"):
        verify_body_owner({"components": components}, 17, "Observed")


def test_fallback_owner_accepts_only_one_matching_component():
    """Given: An observed body and unrelated definition.
    When: Validate the independent component tree.
    Then: Accept exactly the required owner without global body-set equality.
    """
    verify_body_owner(
        {
            "components": [
                {"id": 17, "bodies": ["Observed"]},
                {"id": 18, "bodies": ["Other"]},
            ]
        },
        17,
        "Observed",
    )


def test_rename_response_has_its_own_exact_identity_contract():
    """Given: A native rename reply without standard body effect lists.
    When: Validate the expected old/new names and completed-group collisions.
    Then: Consume only the old handle and never request an owner fallback.
    """
    command = RenameBodyCommand("New", "Old")
    context = {
        "target": "Old",
        "tool": None,
        "live": {"Old"},
        "completed": set(),
        "expected_name": None,
        "native_owner": 17,
    }
    assert validate_transition(
        command, {"body": "Old", "name": "New"}, **context
    ) == ValidatedTransition(("New",), ("Old",), None, None)
    with pytest.raises(ForgeError, match="Invalid body rename identity"):
        validate_transition(command, {"body": "Old", "name": "Wrong"}, **context)
    context["completed"] = {"New"}
    with pytest.raises(ForgeError, match="Invalid body rename identity"):
        validate_transition(command, {"body": "Old", "name": "New"}, **context)


@pytest.mark.parametrize(
    ("feature_sources", "created", "expected"),
    [
        ((), ["Second", "Third"], ("Target", "Second", "Third")),
        ((0,), [], ("Target",)),
    ],
)
@pytest.mark.verifies("VER-SOLPAT-RESULT-EFFECT", id="TEST-SOLPAT-RESULT-EFFECT")
def test_pattern_result_cardinality_is_defined_by_its_actual_source_mode(
    feature_sources, created, expected
):
    """Given: A three-count native whole-body or applied-feature pattern.
    When: Validate the observed receiver and created handles.
    Then: Body patterns retain all three; feature patterns retain one receiver.
    """
    command = PatternCommand("rectangular", {}, 3, feature_sources)
    response = {
        "created_bodies": created,
        "changed_bodies": ["Target"],
        "removed_bodies": [],
        "bodies": ["Target", *created],
        "feature": 7,
    }
    context = {
        "target": "Target",
        "tool": None,
        "live": {"Target"},
        "completed": set(),
        "expected_name": None,
        "native_owner": None,
    }
    assert validate_transition(command, response, **context) == ValidatedTransition(
        expected, ("Target",), 7, None
    )
    response["created_bodies"] = ["Unexpected"]
    response["bodies"] = ["Target", "Unexpected"]
    with pytest.raises(ForgeError, match="pattern cardinality"):
        validate_transition(command, response, **context)


@pytest.mark.parametrize("value", [None, True, 1.5, "1", -1])
def test_required_feature_identity_rejects_non_native_handle(value):
    """Given: A demanded feature identity outside the exact nonnegative domain.
    When: Validate its native response.
    Then: Reject without inventing a feature binding.
    """
    with pytest.raises(ForgeError, match="Missing feature"):
        feature_identity({"feature": value}, "Missing feature")


def test_legacy_pattern_feature_identity_domain_is_preserved():
    """Given: The legacy pattern response contract accepts an exact integer.
    When: Validate that historical domain explicitly.
    Then: Preserve the old policy rather than silently tightening it.
    """
    assert feature_identity({"feature": -1}, "Missing", nonnegative=False) == -1
    assert feature_identity({"feature": 0}, "Missing") == 0


def test_normalized_body_response_owns_immutable_native_lists():
    """Given: A standard native effect and mutable response lists.
    When: Normalize the response and then mutate the input lists.
    Then: The validated snapshot retains its independent exact observations.
    """
    raw = {
        "bodies": ["Target", "Other"],
        "created_bodies": [],
        "changed_bodies": ["Target"],
        "removed_bodies": ["Tool"],
    }
    observed = normalize_response(raw)
    raw["bodies"].append("Unexpected")
    raw["changed_bodies"].clear()
    assert observed == BodyResponse(("Target", "Other"), (), ("Target",), ("Tool",))


@pytest.mark.parametrize(
    ("changed", "created", "removed", "expected", "matches"),
    [
        (("Target",), (), (), ("Target",), True),
        ((), (), (), (), True),
        ((), (), (), ("Target",), False),
        (("Target",), ("New",), (), ("Target",), False),
        (("Target",), (), ("Other",), ("Target",), False),
        (("Other",), (), (), ("Target",), False),
        (("Other", "Target"), (), (), ("Target", "Other"), False),
        ((), (), (), (None,), False),
    ],
)
def test_exact_changed_body_effect(changed, created, removed, expected, matches):
    """Given: Independently observed body identity lists.
    When: Compare the exact changed-only effect with the expected identities.
    Then: Creation, removal, missing or different changes are not accepted.
    """
    observed = BodyResponse(("Target", "Other"), created, changed, removed)
    assert observed.changes_only(*expected) is matches


@pytest.mark.verifies(
    "VER-BMIRROR-DEPENDENT-RESULT", id="TEST-BMIRROR-DEPENDENT-RESULT"
)
def test_exact_dependent_mirror_remove_observation():
    """Given: One source, its mirror and a separate live body.
    When: Validate removal that reports the surviving mirror changed.
    Then: Accept exactly that dependent and reject unrelated mutations.
    """
    live = {"Source", "Mirror", "Other"}
    response = {
        "created_bodies": [],
        "changed_bodies": ["Mirror"],
        "removed_bodies": ["Source"],
        "bodies": ["Mirror", "Other"],
    }
    assert (
        SolidCraftBackend._result_bodies(
            response, "Source", None, live, False, dependent="Mirror"
        )
        == ()
    )
    with pytest.raises(ForgeError):
        SolidCraftBackend._result_bodies(response, "Source", None, live, False)
    for changes in (
        {"changed_bodies": ["Mirror", "Other"]},
        {"removed_bodies": ["Source", "Other"], "bodies": ["Mirror"]},
        {"created_bodies": ["New"], "bodies": ["Mirror", "Other", "New"]},
    ):
        with pytest.raises(ForgeError):
            SolidCraftBackend._result_bodies(
                {**response, **changes},
                "Source",
                None,
                live,
                False,
                dependent="Mirror",
            )
    with pytest.raises(ForgeError):
        SolidCraftBackend._result_bodies(
            response, "Source", None, live, False, dependent="Unknown"
        )


@pytest.mark.parametrize("count", [1, 2, 3])
def test_independent_text_body_count(count):
    """Given: Two new body identities returned by an independent extrusion.
    When: Validate against one, two or three selected text material regions.
    Then: Only the exact count passes; changing an existing body is rejected.
    """
    response = {
        "created_bodies": ["I", "O"],
        "changed_bodies": [],
        "removed_bodies": [],
        "bodies": ["I", "O", "Existing"],
    }
    command = ExtrudeCommand(3, "positive")
    kwargs = dict(
        target=None,
        tool=None,
        live={"Existing"},
        completed=set(),
        expected_name=None,
        native_owner=None,
        expected_new_bodies=count,
    )
    if count == 2:
        assert validate_transition(command, response, **kwargs).identities == ("I", "O")
        with pytest.raises(ForgeError):
            validate_transition(
                command, {**response, "changed_bodies": ["Existing"]}, **kwargs
            )
    else:
        with pytest.raises(ForgeError):
            validate_transition(command, response, **kwargs)


@pytest.mark.parametrize(
    "command",
    [CopyBodyCommand("New", "Source"), MirrorCommand(Plane.YZ, "Source", "New")],
)
def test_independent_creation_preserves_exact_source_result(command):
    """Given: A planned copy or independent mirror of an existing body.
    When: Validate its observed creation and record the result.
    Then: Both original and independent material keys remain available.
    """
    plan = [
        PlannedCommand(BoxCommand(10, 6, 4, (-5, -3, -2), "Source")),
        PlannedCommand(command, target=0),
    ]
    assert _available(0, plan)
    assert _available(1, plan)
    response = {
        "created_bodies": ["New"],
        "changed_bodies": [],
        "removed_bodies": [],
        "bodies": ["Source", "New"],
        "feature": 11,
    }
    context = {
        "target": "Source",
        "tool": None,
        "live": {"Source"},
        "completed": set(),
        "expected_name": "New",
        "native_owner": None,
    }
    transition = validate_transition(command, response, **context)
    assert transition == ValidatedTransition(("New",), (), 11, None)
    ledger = BodyExecution[str, int]()
    ledger.record(("Source",))
    ledger.record(transition.identities, consumed=transition.consumed)
    assert ledger.final((0, 1)) == ("Source", "New")
    with pytest.raises(ForgeError, match="Expected exactly one new body"):
        validate_transition(
            command, {**response, "changed_bodies": ["Source"]}, **context
        )


def _feature_effect_evidence(sheet=False):
    live = set() if sheet else {"Plate", "Local"}
    completed = {"Earlier"}
    created = ["Sheet"] if sheet else []
    local = [] if sheet else ["Plate"]
    raw = {
        "feature": 42,
        "name": "Feature42",
        "bodies": sorted(live | completed | set(created)),
        "changed_bodies": ["Earlier", *local],
        "created_bodies": created,
        "removed_bodies": [],
    }
    detail = {
        "id": 42,
        "name": "Feature42",
        "definition": {"component": 3},
        "rolled_back": False,
        "suppressed": False,
        "error": None,
        "changed_bodies": local,
        "created_bodies": list(created),
        "removed_bodies": [],
    }
    scope = {
        "owner": 3,
        "live": live,
        "completed": completed,
        "target": None if sheet else "Plate",
    }
    return raw, detail, scope


@pytest.mark.parametrize("sheet", [False, True])
def test_evaluated_feature_effects_preserve_exact_local_result(sheet):
    """Given: A completed foreign body wrongly reported changed.
    When: Compare the creating reply with the evaluated feature.
    Then: Exclude only the contradicted foreign change, retaining the raw reply.
    """
    raw, detail, scope = _feature_effect_evidence(sheet)
    original = deepcopy(raw)
    corrected = reconcile_feature_effects(raw, detail, **scope)
    assert raw == original
    assert corrected == {**original, "changed_bodies": detail["changed_bodies"]}


@pytest.mark.parametrize(
    "fault",
    [
        "identity",
        "name",
        "owner",
        "rollback",
        "suppressed",
        "error",
        "missing_effect",
        "duplicate_effect",
        "foreign_effect",
        "local_change",
        "unknown_change",
        "removed",
        "created",
        "missing_target",
        "inventory",
    ],
)
def test_evaluated_feature_effects_reject_contradictory_evidence(fault):
    """Given: Inconsistent or missing evaluated feature effects.
    When: Reconcile the original reply.
    Then: Reject without accepting or hiding any unexpected body effect.
    """
    raw, detail, scope = _feature_effect_evidence()
    if fault == "identity":
        detail["id"] = 41
    elif fault == "name":
        detail["name"] = "Other"
    elif fault == "owner":
        detail["definition"]["component"] = 2
    elif fault == "rollback":
        detail["rolled_back"] = True
    elif fault == "suppressed":
        detail["suppressed"] = True
    elif fault == "error":
        detail["error"] = "Failed"
    elif fault == "missing_effect":
        detail.pop("changed_bodies")
    elif fault == "duplicate_effect":
        detail["changed_bodies"].append("Plate")
    elif fault == "foreign_effect":
        detail["changed_bodies"].append("Earlier")
    elif fault == "local_change":
        raw["changed_bodies"].append("Local")
    elif fault == "unknown_change":
        raw["changed_bodies"].append("Unknown")
    elif fault == "removed":
        raw["removed_bodies"] = ["Earlier"]
    elif fault == "created":
        raw["created_bodies"] = ["New"]
    elif fault == "missing_target":
        detail["changed_bodies"] = []
    elif fault == "inventory":
        raw["bodies"].remove("Earlier")
    original = deepcopy(raw)
    with pytest.raises(ForgeError):
        reconcile_feature_effects(raw, detail, **scope)
    assert raw == original
