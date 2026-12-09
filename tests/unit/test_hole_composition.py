"""Compose, transform and reuse hole definitions without running CAD."""

import pytest

from cbpf import (
    Axis,
    Box,
    CounterboreHole,
    CountersinkHole,
    ForgeError,
    Hole,
    Parameter,
    ThreadedHole,
    Vector,
)
from cbpf.frontend.authoring import collect_roots
from cbpf.ir.model import ModelIR
from cbpf.ir.primitives3d.hole import HoleIR
from cbpf.ir.scalar import scalar_value


@pytest.mark.verifies("VER-HOLE-ORDER-POSE", id="TEST-HOLE-ORDER-POSE")
def test_composed_seat_order_rotation_and_copy():
    """Preserve drilling order and independent operation identities.

    Given: Three ordered seat operations using wall and recess parameters.
    When: Copy, rotate and apply the seat twice to a box.
    Then: Six distinct operations retain the stated entries and directions;
          the original seat and both named parameters remain unchanged.
    """
    wall = Parameter("wall_mm", 12)
    recess = Parameter("recess_mm", 1)
    head = Hole(d=10.4, depth=recess, direction=Vector(0, 0, -1)).at(0, 0, 0)
    bore = CountersinkHole(
        d=5.4, countersink_d=10.4, depth=wall - recess, direction=Vector(0, 0, -1)
    ).at(0, 0, -recess)
    relief = Hole(d=5.8, depth=0.2, direction=Vector(0, 0, 1)).at(0, 0, -wall)
    seat = head + (bore + relief)
    with collect_roots() as roots:
        body = Box(60, 40, 12, name="Plate")
        placed = seat.copy().rotate(Axis.Y, -90).at(-30, 0, 0)
        body = body + placed
        assert list(roots.values()) == [body]
        first = _holes(body)
        body = body + placed.move(y=10)
        second = _holes(body)
        assert list(roots.values()) == [body]
    assert [h.direction for h in first] == [(1, 0, 0), (1, 0, 0), (-1, 0, 0)]
    assert [_entry(h) for h in first] == [(-30, 0, 0), (-29, 0, 0), (-18, 0, 0)]
    assert [_entry(h) for h in second[3:]] == [
        (-30, 10, 0),
        (-29, 10, 0),
        (-18, 10, 0),
    ]
    assert len({h.authored_source for h in second}) == 6
    assert head.entry == (0, 0, 0)
    assert head.direction == (0, 0, -1)
    assert {p.name for p in ModelIR((body.to_ir(),)).parameters} == {
        "wall_mm",
        "recess_mm",
    }


@pytest.mark.verifies("VER-HOLE-MIXED-ROTATION", id="TEST-HOLE-MIXED-ROTATION")
def test_nonzero_pivot_and_mixed_axis_rotation():
    """Rotate and place a hole pair about its original first entry.

    Given: Two holes with different directions and a nonzero first entry.
    When: Rotate the pair about X and Z and place its first entry at (1, 2, 3).
    Then: Entries and directions match the stated coordinates; the source
          pair remains at its original placement.
    """
    first = Hole(d=4, direction=Vector(0, 0, -1)).at(10, 20, 30)
    second = Hole(d=6, direction=Vector(1, 0, 0)).at(11, 22, 33)
    pair = first + second
    placed = pair.rotate(x=90, z=90).at(1, 2, 3)
    holes = _holes(Box(60, 40, 30) + placed)
    assert [_entry(h) for h in holes] == [(1, 2, 3), (4, 3, 5)]
    assert holes[0].direction == (-1, 0, 0)
    assert holes[1].direction == (0, 1, 0)
    assert _entry(_holes(Box(60, 40, 30) + pair)[0]) == (10, 20, 30)


@pytest.mark.verifies(
    "VER-HOLE-OPTIONS-APPLICATION",
    id="TEST-HOLE-OPTIONS-APPLICATION",
)
def test_all_hole_options_and_duplicate_application():
    """Reuse all four hole types without sharing operation identities.

    Given: Four placed hole types, including both recesses and a thread.
    When: Apply the same ordered group twice to a box.
    Then: Eight distinct operation identities retain the original option order.
    """
    direction = Vector(0, 0, -1)
    operations = (
        Hole(d=5, direction=direction),
        CounterboreHole(d=5, counterbore_d=8, counterbore_depth=2, direction=direction),
        CountersinkHole(d=5, countersink_d=8, direction=direction),
        ThreadedHole(thread="M6", depth=8, direction=direction),
    )
    group = operations[0].at(0, 0, 0)
    for index, operation in enumerate(operations[1:], 1):
        group = group + operation.at(index * 10, 0, 0)
    body = Box(100, 40, 10)
    body = body + group
    body = body + group
    holes = _holes(body)
    assert len({hole.authored_source for hole in holes}) == 8
    assert [hole.options for hole in holes] == [op.options for op in operations] * 2


@pytest.mark.verifies("VER-HOLE-INVALID-INTENT", id="TEST-HOLE-INVALID-INTENT")
def test_unsupported_intents_fail_explicitly():
    """Reject unsupported hole transformations and operators.

    Given: Face-attached, direction-inferred and explicitly placed holes.
    When: Request each of the eleven unsupported transformations or operators.
    Then: Every request raises ForgeError.
    """
    plate = Box(60, 40, 10)
    attached = Hole(d=6).on(plate.top)
    inferred = Hole(d=6).at(0, 0, 5)
    placed = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 5)
    for action in (
        lambda: attached.copy(),
        lambda: attached.at(0, 0, 5),
        lambda: attached.move(z=1),
        lambda: placed + attached,
        lambda: placed + inferred,
        lambda: inferred.rotate(y=90),
        lambda: placed.rotate(y=Parameter("angle_deg", 90)),
        lambda: placed.rotate(y=True),
        lambda: placed.rotate(Axis.Y, 90, z=1),
        lambda: placed + Hole(d=6),
        lambda: plate - (placed + placed.copy()),
    ):
        with pytest.raises(ForgeError):
            action()


def _holes(body):
    result = []
    intent = body.to_ir()
    while isinstance(intent.geometry, HoleIR):
        result.append(intent.geometry)
        intent = intent.geometry.source
    return list(reversed(result))


def _entry(hole):
    return tuple(scalar_value(value) for value in hole.entry)
