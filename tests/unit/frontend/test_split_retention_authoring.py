"""Check neutral terminal retention authoring and compatibility."""

import pytest

from cbpf import Box, Faces, ForgeError, Keep, Parameter, Plane
from cbpf.frontend.authoring import collect_component, collect_roots
from cbpf.ir.shape import BodyMoveIR, SplitIR


@pytest.mark.verifies("VER-SHAPE-SPLIT-RETENTION-INTENT", id="TEST-KEEP-INTENT")
@pytest.mark.parametrize("keep", list(Keep))
def test_retention_intent(keep):
    """Given: A box and an independent witness.
    When: Author terminal retention with a valid or invalid selector.
    Then: Preserve the exact source, default serialization and atomic rejection.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6)
        witness = Box(2, 2, 2)
        with pytest.raises(ForgeError):
            stock.split(Plane.YZ, keep="positive")
        assert tuple(roots.values()) == (stock, witness)
        result = stock.split(Plane.YZ, keep=keep)
        assert tuple(roots.values()) == (witness, result)
        intent = result.to_ir().geometry
        assert isinstance(intent, SplitIR)
        assert intent.source is stock.to_ir()
        assert intent.keep is keep
        if keep is Keep.BOTH:
            assert "keep" not in intent.to_dict()
        else:
            assert intent.to_dict()["keep"] == keep.value
        if keep is Keep.BOTH:
            with pytest.raises(ForgeError):
                result.move(x=1)
        assert tuple(roots.values()) == (witness, result)


@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
@pytest.mark.verifies("VER-SHAPE-SPLIT-RETENTION-INTENT", id="TEST-KEEP-TERMINAL")
def test_retention_stays_terminal(keep):
    """Given: An exclusive box retained on one side and another current body.
    When: Request scalar continuation or independent reuse of consumed stock.
    Then: Reject each attempt and preserve the current authoring roots.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6)
        witness = Box(2, 2, 2)
        result = stock.split(Plane.YZ, keep=keep)
        before = tuple(roots.values())
        for operation in (
            lambda: result.rotate(z=10),
            lambda: result.fillet(1),
            lambda: result.split(Plane.XY),
            lambda: result - witness,
            lambda: stock.split(Plane.YZ),
        ):
            with pytest.raises(ForgeError):
                operation()
            assert tuple(roots.values()) == before


@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
@pytest.mark.verifies("VER-SHAPE-SPLIT-MOVE-INTENT", id="TEST-KEEP-MOVE-INTENT")
def test_retention_move_chain(keep):
    """Given: A retained side and an independent current root.
    When: Apply literal and symbolic Move and attempt unsupported continuations.
    Then: Preserve exact lineage, current ownership and restricted references.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6)
        witness = Box(2, 2, 2)
        retained = stock.split(Plane.YZ, keep=keep)
        first = retained.move(x=3)
        distance = Parameter("move_mm", 15, unit="mm")
        second = first.move(y=distance)
        assert tuple(roots.values()) == (witness, second)
        assert isinstance(first.to_ir().geometry, BodyMoveIR)
        assert first.to_ir().geometry.source is retained.to_ir()
        assert isinstance(second.to_ir().geometry, BodyMoveIR)
        assert second.to_ir().geometry.source is first.to_ir()
        assert second.to_ir().translated(0, 0, 0) is second.to_ir()
        before = tuple(roots.values())
        for operation in (
            lambda: retained.move(x=1),
            lambda: first.move(x=1),
            lambda: second.rotate(z=10),
            lambda: second.scale(2),
            lambda: second.at(x=1),
            lambda: second.fillet(1),
            lambda: second - witness,
            lambda: witness - second,
            lambda: second.copy(),
            lambda: second.split(Plane.XY),
            lambda: second.face(Faces.TOP),
            lambda: second.center,
        ):
            with pytest.raises(ForgeError):
                operation()
            assert tuple(roots.values()) == before
        with collect_component() as local:
            marker = Box(1, 1, 1)
            with pytest.raises(ForgeError, match="same component"):
                second.move(z=1)
            assert tuple(local.values()) == (marker,)
        assert tuple(roots.values()) == before
