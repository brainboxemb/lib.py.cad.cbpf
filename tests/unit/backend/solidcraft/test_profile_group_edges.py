"""Check exact profile roots and tangent-chain coverage."""

import pytest

from cbpf.backend.solidcraft.edges import (
    observe_profile_group,
    select_profile_group_edges,
    verify_profile_chain,
)
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-PROFILE-GROUP-TOPOLOGY", id="TEST-PROFILE-GROUP-TOPOLOGY")
def test_split_profile_roots_and_coverage():
    """Given: Original side roots and a numbered split descendant.
    When: Bind a tangent chain using exact seeds.
    Then: Require an observed blend for every omitted edge.
    """
    original = [
        {"name": name, "exact": True}
        for name in ("F2:side:a", "F2:top", "F2:bottom", "F2:side:b")
    ]
    side, cap = observe_profile_group(2, ("a",), original)
    assert side == frozenset(("F2:side:a",))
    assert cap == frozenset(("F2:top", "F2:bottom"))
    split = "F2:side:a#[F4:side:c]#1"
    faces = [*original, {"name": split, "exact": False}]
    edges = [
        {"index": 0, "name": "F2:side:a|F2:top"},
        {"index": 1, "name": f"{split}|F2:top"},
        {"index": 2, "name": "F2:side:b|F2:top"},
    ]
    with pytest.raises(ForgeError):
        select_profile_group_edges(side, cap, edges, faces)
    indices, coverage = select_profile_group_edges(
        side, cap, edges, faces, tangent_chain=True
    )
    assert indices == (0,)
    assert coverage == (edges[1]["name"],)
    with pytest.raises(ForgeError):
        verify_profile_chain(5, coverage, original)
    verify_profile_chain(
        5, coverage, [{"name": f"F5:blend({coverage[0]})", "exact": True}]
    )
