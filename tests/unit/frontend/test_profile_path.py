"""Public section and guide validation without an engine."""

import pytest

from cbpf import Axis, Circle2D, Coil, ForgeError, Plane, Sketch


@pytest.mark.verifies("VER-PROFILE-PATH-INTENT", id="TEST-PROFILE-PATH-INTENT")
def test_section_and_guide_inputs():
    """Given: A closed circle and an open line.
    When: Try invalid guides, walls, ratios and quantity sets before valid authoring.
    Then: The original sketches remain available and no derived input is frozen.
    """
    with Sketch("Guide", plane=Plane.XZ) as guide:
        guide.line(start=(0, 0), end=(0, -20))
    with Sketch("Section") as section:
        Circle2D(r=2)
    for invalid in (
        lambda: section.pipe(d=10),
        lambda: guide.pipe(d=10, wall=5),
        lambda: guide.pipe(d=10, wall=0),
        lambda: section.sweep(path=section),
        lambda: section.sweep(path=guide, scale=0),
        lambda: guide.sweep(path=guide),
        lambda: Coil(d=40, section_d=2, pitch=8),
        lambda: Coil(d=40, section_d=2, height=24, pitch=8, turns=3),
        lambda: Coil(d=40, section_d=2, height=24, pitch=-8),
        lambda: Coil(d=40, section_d=2, height=24, pitch=8, axis=Axis.X),
    ):
        with pytest.raises(ForgeError):
            invalid()
    sweep = section.sweep(path=guide).to_ir().geometry
    assert sweep.to_dict()["scale"] == 1
    assert sweep.to_dict()["path"] == guide.to_ir().to_dict()
    coil = Coil(d=40, section_d=2, pitch=8, turns=2.5).to_ir().geometry
    assert coil.to_dict() == dict(
        type="coil", axis="Z", d=40, section_d=2, pitch=8, turns=2.5
    )
