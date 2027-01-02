"""Reproduce the ordinary Box sketch attachment independently of taper."""
from math import isclose

import pytest

from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize("support", ["top", "face"])
def test_symbolic_box_straight_cut(native_case, forge_session, support):
    """Compare the cardinal datum with the actual face on accepted S0199."""
    plane = "base.top" if support == "top" else "base.face(Faces.TOP)"
    source = f"""
from cbpf import *
size_mm = 100
base = Box(size_mm, size_mm, 30, anchor=Anchor.BOTTOM)
with Sketch("Pocket", plane={plane}) as profile:
    Rectangle2D(40, 40)
model = base - profile.extrude(12, dir=Direction.NEGATIVE)
"""
    output, command = native_case(f"symbolic_box_{support}")
    with forge_session(output, command) as (forge, backend):
        if support == "top":
            with pytest.raises(ForgeError, match="cannot resolve a symbolic coordinate"):
                forge.execute(forge.load_model(source, filename="ordinary_cut.py"))
        else:
            forge.execute(forge.load_model(source, filename="ordinary_cut.py"))
            (body,) = forge.measure()
            assert body.closed
            assert isclose(body.volume_mm3, 280800, abs_tol=0.05, rel_tol=0)
