"""Frontend copy contract: independent authored drilling identities."""

import pytest

from forge import Box, CounterboreHole, Hole, Parameter, Vector


@pytest.mark.parametrize("composed", [False, True])
@pytest.mark.verifies("VER-HOLE-COPY-IDENTITY", id="TEST-HOLE-COPY-IDENTITY")
def test_copy_renews_every_authored_identity_without_application(composed):
    """Given: A placed drilling intent with editable dimensions and options.
    When: Copy the single operation or ordered composition twice.
    Then: Equivalent neutral intent retains independent authored identities.
    """
    wall = Parameter("wall_mm", 12)
    direction = Vector(0, 0, -1)
    original = Hole(d=6, depth=wall, direction=direction).at(0, 0, 5)
    if composed:
        original = original + CounterboreHole(
            d=4,
            counterbore_d=8,
            counterbore_depth=2,
            depth=wall,
            direction=direction,
        ).at(wall, 0, 5)
    receiver = Box(60, 40, 20).to_ir()
    # Do not apply a group, move or rotate it: those operations independently
    # renew identities and would hide a defective copy implementation.
    before = tuple(member.to_ir(receiver) for member in original._members())
    first = tuple(member.to_ir(receiver) for member in original.copy()._members())
    second = tuple(member.to_ir(receiver) for member in original.copy()._members())
    after = tuple(member.to_ir(receiver) for member in original._members())

    assert len(before) == (2 if composed else 1)
    assert before == first == second == after
    assert all(member.source is receiver for member in before + first + second)
    identities = [member.authored_source for member in before + first + second]
    assert None not in identities
    assert len(set(identities)) == len(identities)
    assert all(
        a.authored_source is b.authored_source
        for a, b in zip(before, after, strict=True)
    )
