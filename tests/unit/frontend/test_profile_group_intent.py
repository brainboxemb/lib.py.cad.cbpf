"""Check original entity selection in the receiver history."""

import pytest

from cbpf import Box, Circle2D, Edges, ForgeError, Rectangle2D, Sketch
from cbpf.frontend.authoring import collect_roots
from cbpf.shared.geometry.contour_reference import ProfileAddress


@pytest.mark.verifies("VER-PROFILE-GROUP-INTENT", id="TEST-PROFILE-GROUP-INTENT")
def test_original_profiles_are_resolved_by_identity():
    """Given: A sketch with independent outer and inner contours.
    When: Select the original bore after a modifier of its receiver.
    Then: Retain the operation and entity address, not a coordinate.
    """
    with collect_roots():
        with Sketch("Profiles") as sketch:
            outer = Rectangle2D(80, 60)
            bore = Circle2D(d=20)
        body = sketch.extrude(10, profiles=[(30, 0)])
        body = body.fillet(1, edges=Edges.from_profile(outer.profile))
        result = body.fillet(1, edges=Edges.from_profile(bore.profile))
        assert result.to_ir().geometry.edges.names == (ProfileAddress(1, 1),)


@pytest.mark.verifies("VER-PROFILE-GROUP-INTENT", id="TEST-PROFILE-GROUP-FOREIGN")
def test_foreign_profile_is_rejected():
    """Given: An unrelated sketch entity.
    When: Use it on another receiver.
    Then: Reject without registering a new result.
    """
    with collect_roots() as roots:
        with Sketch("Foreign"):
            foreign = Circle2D(d=20)
        body = Box(80, 60, 10)
        before = tuple(roots.values())
        with pytest.raises(ForgeError):
            body.fillet(1, edges=Edges.from_profile(foreign.profile))
        assert tuple(roots.values()) == before
