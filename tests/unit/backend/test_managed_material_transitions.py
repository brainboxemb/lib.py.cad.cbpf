"""Shared managed material effect validation and ownership observations."""

import pytest

from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.move import MoveCommand
from cbpf.backend.solidcraft.commands.scale import ScaleCommand
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    observe_fixed_owner,
    requires_owner_observation,
    validate_transition,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize(
    ("command", "required"),
    [
        (ExtrudeCommand(2, "positive"), False),
        (ExtrudeCommand(2, "positive", operation="cut", target="Stock"), False),
        (
            ExtrudeCommand(2, "positive", operation="cut").bind_targets(
                ("Stock", "Witness")
            ),
            True,
        ),
        (SplitCommand(Plane.YZ).bind("Stock", None), True),
        (ScaleCommand(2, (0, 0, 0), False).bind("Stock", None), True),
        (MoveCommand((3, 0, 0), "Stock", retained_split=True), True),
        (MoveCommand((3, 0, 0), "Stock"), False),
    ],
)
def test_bound_owner_observation(command, required):
    """Given: A bound material command or an ordinary operation.
    When: Determine its before/after ownership observation demand.
    Then: Require the complete inventory only for the existing managed effects.
    """
    assert requires_owner_observation(command) is required


@pytest.mark.parametrize(
    ("command", "scope_error", "owner_error"),
    [
        (
            SplitCommand(Plane.YZ).bind("Stock", None),
            "Invalid material partition scope.",
            "Invalid partition component owner.",
        ),
        (
            ScaleCommand(2, (0, 0, 0), False).bind("Stock", None),
            "Invalid scale material scope.",
            "Invalid scale component owner.",
        ),
        (
            MoveCommand((3, 0, 0), "Stock", retained_split=True),
            "Invalid retained Split Move scope.",
            "Invalid retained Split Move component owner.",
        ),
    ],
)
def test_managed_single_receiver_validation_precedence(
    command, scope_error, owner_error
):
    """Given: A managed receiver with invalid scope, owner and response.
    When: Validate its transition.
    Then: Preserve the operation-specific scope/owner/response error order.
    """
    kwargs = _scope()
    with pytest.raises(ForgeError, match=scope_error):
        validate_transition(
            command, {}, **(kwargs | {"target": "Witness", "native_owner": -1})
        )
    with pytest.raises(ForgeError, match=scope_error):
        validate_transition(
            command, {}, **(kwargs | {"fixed_owner_after": None})
        )
    with pytest.raises(ForgeError, match=owner_error):
        validate_transition(command, {}, **(kwargs | {"native_owner": True}))
    with pytest.raises(ForgeError, match="Missing body identity lists"):
        validate_transition(command, {}, **kwargs)


def test_fixed_cut_retains_response_first_precedence():
    """Given: An explicitly bound fixed cut with missing observations.
    When: Validate malformed and then complete response lists.
    Then: Reject malformed effects first, then missing observations, then owner.
    """
    command = ExtrudeCommand(2, "positive", operation="cut").bind_targets(
        ("Stock", "Witness")
    )
    kwargs = _scope() | {"target": None}
    missing = kwargs | {"fixed_owner_after": None, "native_owner": -1}
    with pytest.raises(ForgeError, match="Missing body identity lists"):
        validate_transition(command, {}, **missing)
    with pytest.raises(ForgeError, match="Missing fixed participant ownership"):
        validate_transition(command, _response(), **missing)
    with pytest.raises(ForgeError, match="Invalid fixed participant component owner"):
        validate_transition(
            command, _response(), **(kwargs | {"native_owner": -1})
        )
    assert validate_transition(command, _response(), **kwargs) == ValidatedTransition(
        ("Stock", "Witness"), ("Stock", "Witness"), 42, None
    )


@pytest.mark.parametrize(
    ("command", "effect_error", "feature_error"),
    [
        (
            ScaleCommand(2, (0, 0, 0), False).bind("Stock", None),
            "Invalid material scale effects.",
            "Missing managed scale feature identity.",
        ),
        (
            MoveCommand((3, 0, 0), "Stock", retained_split=True),
            "Invalid retained Split Move effects.",
            "Missing managed retained Move identity.",
        ),
    ],
)
def test_same_receiver_effects(command, effect_error, feature_error):
    """Given: Scale and retained Move with the same current material receiver.
    When: Validate ordinary, malformed and foreign-owner effects.
    Then: Preserve the receiver and reject inconsistent observations.
    """
    kwargs = _scope()
    assert validate_transition(command, _response(), **kwargs) == ValidatedTransition(
        ("Stock",), ("Stock",), 42, None
    )
    for change in (
        {"created_bodies": ["New"]},
        {"removed_bodies": ["Witness"]},
        {"changed_bodies": ["Witness"]},
        {"changed_bodies": []},
        {"bodies": ["Stock", "Witness"]},
    ):
        with pytest.raises(ForgeError, match=effect_error):
            validate_transition(command, _response() | change, **kwargs)
    with pytest.raises(ForgeError, match="Missing body identity lists"):
        validate_transition(
            command, _response() | {"changed_bodies": ["Stock", "Stock"]}, **kwargs
        )
    with pytest.raises(ForgeError, match=feature_error):
        validate_transition(command, _response() | {"feature": True}, **kwargs)
    foreign = {
        "components": [
            {"id": 0, "bodies": ["Stock", "Witness", "Other"]},
            {"id": 1, "bodies": []},
        ]
    }
    with pytest.raises(ForgeError, match="ownership changed outside"):
        validate_transition(
            command, _response(), **(kwargs | {"fixed_owner_after": foreign})
        )


def test_only_identity_scale_accepts_empty_change_list():
    """Given: Identity Scale and retained Move on the same receiver.
    When: Observe an unchanged body list and a managed feature.
    Then: Accept only the identity Scale exception.
    """
    response = _response() | {"changed_bodies": []}
    scale = ScaleCommand(1, (0, 0, 0), True).bind("Stock", None)
    move = MoveCommand((3, 0, 0), "Stock", retained_split=True)
    assert validate_transition(scale, response, **_scope()) == ValidatedTransition(
        ("Stock",), ("Stock",), 42, None
    )
    with pytest.raises(ForgeError, match="Invalid retained Split Move effects"):
        validate_transition(move, response, **_scope())


def _response():
    return {
        "bodies": ["Stock", "Witness", "Other"],
        "created_bodies": [],
        "changed_bodies": ["Stock"],
        "removed_bodies": [],
        "feature": 42,
    }


def _scope():
    live, completed = {"Stock", "Witness"}, {"Other"}
    snapshot = {
        "components": [
            {"id": 0, "bodies": ["Stock", "Witness"]},
            {"id": 1, "bodies": ["Other"]},
        ]
    }
    return {
        "target": "Stock",
        "tool": None,
        "live": live,
        "completed": completed,
        "expected_name": None,
        "native_owner": None,
        "fixed_owner_before": observe_fixed_owner(snapshot, 0, live, completed),
        "fixed_owner_after": snapshot,
    }
