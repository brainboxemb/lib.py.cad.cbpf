"""Check exact validated terminal side retention effects."""

import pytest

from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    split_retention_members,
    validate_split_retention,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Keep, Plane


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-RETENTION-EFFECT", id="TEST-KEEP-EFFECT")
@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
def test_retention_effect(keep):
    """Given: A validated two-piece partition and independent witness.
    When: Validate removal of the opposite side.
    Then: Accept only exact retention effects and distinct feature identities.
    """
    command = SplitCommand(Plane.YZ, "Stock", keep)
    split = ValidatedTransition(("Stock", "New"), ("Stock",), 42, None)
    retained, discarded = split_retention_members(command, split)
    assert retained == ("Stock" if keep is Keep.POSITIVE else "New")
    before = {"components": [{"id": 0, "bodies": ["Stock", "New", "Witness"]}]}
    after = {"components": [{"id": 0, "bodies": [retained, "Witness"]}]}
    response = {
        "bodies": [retained, "Witness"],
        "created_bodies": [],
        "changed_bodies": [],
        "removed_bodies": [discarded],
        "feature": 43,
    }

    def validate(reply):
        return validate_split_retention(
            command,
            split,
            reply,
            owner=0,
            live={"Stock", "Witness"},
            completed=set(),
            before=before,
            after=after,
        )

    assert validate(response) == (
        ValidatedTransition((retained,), ("Stock",), 42, None),
        43,
    )
    for invalid in (
        {"feature": 42},
        {"removed_bodies": [retained]},
        {"changed_bodies": ["Witness"]},
        {"created_bodies": ["Extra"]},
    ):
        with pytest.raises(ForgeError):
            validate(response | invalid)
    with pytest.raises(ForgeError):
        split_retention_members(
            command,
            ValidatedTransition(("Stock", "New", "Extra"), ("Stock",), 42, None),
        )
