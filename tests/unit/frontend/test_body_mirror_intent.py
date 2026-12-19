"""Verify public body mirror intent and authoring ownership."""

import pytest

from cbpf import Box, Component, ForgeError, Plane
from cbpf.frontend.authoring import collect_roots
from cbpf.ir import BodyMirrorIR, BodyMoveIR, Shape3DIR


@pytest.mark.parametrize(
    ("plane", "expected"),
    [(Plane.XY, (2, 3, -4)), (Plane.XZ, (2, -3, 4)), (Plane.YZ, (-2, 3, 4))],
)
@pytest.mark.verifies("VER-BMIRROR-INTENT", id="TEST-BMIRROR-INTENT")
def test_mirror_origin_and_immutable_source(plane, expected) -> None:
    """Reflect a translated body across each named plane.

    Given: A box translated to (2, 3, 4).
    When: Mirror it across XY, XZ or YZ and move the result.
    Then: The mirror IR, reflected origin, unchanged source and later move agree.
    """
    source = Box(10, 20, 30).move(2, 3, 4)
    mirrored = source.mirror(plane)
    assert mirrored.to_ir() == Shape3DIR(BodyMirrorIR(source.to_ir(), plane))
    assert mirrored.to_ir().origin_position() == expected
    assert source.to_ir().origin_position() == (2, 3, 4)
    assert mirrored.move(x=1).to_ir() == Shape3DIR(
        BodyMoveIR(mirrored.to_ir(), (1, 0, 0))
    )


@pytest.mark.verifies("VER-BMIRROR-ROOT", id="TEST-BMIRROR-ROOT")
def test_mirror_replaces_root() -> None:
    """Replace the authored root with its reflection.

    Given: A box in a root collection.
    When: Mirror it across YZ.
    Then: Only the reflected root remains.
    """
    with collect_roots() as roots:
        source = Box(10, 20, 30)
        reflected = source.mirror(Plane.YZ)
        assert tuple(roots.values()) == (reflected,)


@pytest.mark.verifies("VER-BMIRROR-INVALID-PLANE", id="TEST-BMIRROR-INVALID-PLANE")
def test_invalid_mirror_plane() -> None:
    """Reject a string in place of a named plane.

    Given: A box and the string XY.
    When: Request a mirror.
    Then: ForgeError identifies the named Plane requirement.
    """
    with pytest.raises(ForgeError, match="named Plane"):
        Box(10, 20, 30).mirror("XY")


@pytest.mark.verifies("VER-BMIRROR-FOREIGN-OWNER", id="TEST-BMIRROR-FOREIGN-OWNER")
def test_cross_component_mirror() -> None:
    """Reject reflection of a body owned by another component.

    Given: A box in the first component and a second active component.
    When: Mirror the first box from the second component.
    Then: ForgeError identifies the same-component requirement.
    """
    with collect_roots():
        with Component("First"):
            source = Box(10, 20, 30)
        with Component("Second"):
            Box(1, 1, 1)
            with pytest.raises(ForgeError, match="same component"):
                source.mirror(Plane.YZ)
