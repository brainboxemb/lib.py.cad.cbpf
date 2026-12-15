"""Check neutral terminal retention authoring and compatibility."""

import pytest

from cbpf import Box, ForgeError, Keep, Plane
from cbpf.frontend.authoring import collect_roots
from cbpf.ir.shape import SplitIR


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
        with pytest.raises(ForgeError):
            result.move(x=1)
        assert tuple(roots.values()) == (witness, result)
