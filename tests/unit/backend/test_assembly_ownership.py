"""The native component tree must corroborate linked-copy reply identities."""

import pytest

from forge.backend.core.contracts import ComponentResult, OccurrenceResult
from forge.backend.solidcraft.assembly_ownership import verify_assembly_ownership
from forge.shared.diagnostics import ForgeError


def _case():
    components = [
        ComponentResult(3, 4, "Assembly", (), False),
        ComponentResult(5, 6, "First", ("FirstBody",), False, 3),
        ComponentResult(9, 10, "Second", ("MirroredBody",), False, 3),
    ]
    copies = [OccurrenceResult(9, 11, 10, 3)]
    snapshot = {
        "components": [
            {
                "id": 0,
                "bodies": [],
                "children": [{"id": 4}],
            },
            {
                "id": 3,
                "parent": 0,
                "bodies": [],
                "children": [{"id": 6}, {"id": 10}, {"id": 11}],
                "occurrences": [{"id": 4}],
            },
            {
                "id": 5,
                "parent": 3,
                "bodies": ["FirstBody"],
                "children": [],
                "occurrences": [{"id": 6}],
            },
            {
                "id": 9,
                "parent": 3,
                "bodies": ["MirroredBody"],
                "children": [],
                "occurrences": [{"id": 10}, {"id": 11}],
            },
        ]
    }
    return components, copies, snapshot


def test_observed_tree_matches_realized_definition_and_copy():
    """Given: A nested assembly with one linked mirrored component.
    When: Validate its independently observed native tree.
    Then: Accept exactly the declared owners and linked occurrence IDs.
    """
    components, copies, snapshot = _case()
    verify_assembly_ownership(snapshot, components, copies)


@pytest.mark.verifies("VER-OCCURRENCE-OWNERSHIP", id="TEST-OCCURRENCE-OWNERSHIP")
@pytest.mark.parametrize(
    "defect", ["reparent", "duplicate-body", "lost-copy", "parent"]
)
def test_observed_tree_rejects_valid_reply_with_wrong_membership(defect):
    """Given: Valid copy reply IDs but a corrupted observed native tree.
    When: Verify bodies, definition membership and parent links.
    Then: Reject silent reparenting, duplication or missing occurrence IDs.
    """
    components, copies, snapshot = _case()
    _, parent, _, mirrored = snapshot["components"]
    if defect == "reparent":
        parent["bodies"] = mirrored["bodies"]
        mirrored["bodies"] = []
    elif defect == "duplicate-body":
        parent["bodies"] = mirrored["bodies"]
    elif defect == "lost-copy":
        mirrored["occurrences"].pop()
    else:
        parent["children"].pop()

    with pytest.raises(ForgeError) as caught:
        verify_assembly_ownership(snapshot, components, copies)
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    assert caught.value.phase == "backend_execution"


def test_duplicate_native_occurrence_result_is_not_hidden_by_sets():
    """Given: Two realized copies reporting the same native occurrence ID.
    When: Validate the complete component tree.
    Then: Reject the duplicated result rather than collapsing its identity.
    """
    components, copies, snapshot = _case()
    copies.append(copies[0])
    with pytest.raises(ForgeError, match="Duplicate realized"):
        verify_assembly_ownership(snapshot, components, copies)


def test_unexpected_child_in_leaf_definition_is_rejected():
    """Given: A native leaf definition containing an unexpected child occurrence.
    When: Verify the full observed assembly tree.
    Then: Reject the extra child even though all expected links are present.
    """
    components, copies, snapshot = _case()
    snapshot["components"][2]["children"].append({"id": 99})
    with pytest.raises(ForgeError, match="parent occurrence membership"):
        verify_assembly_ownership(snapshot, components, copies)
