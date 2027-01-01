"""Check the SolidCraft command mapping independently of execution."""

import pytest

from cbpf.backend.solidcraft.translators.profile_path import ProfilePathPlan
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.path import (
    LineSegmentIR,
    PathIR,
    PathVertexIR,
    TangentArcSegmentIR,
)
from cbpf.ir.profile_path import CoilIR, PipeIR, SweepIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.verifies("VER-PROFILE-PATH-WIRE", id="TEST-PROFILE-PATH-WIRE")
def test_section_and_guide_binding():
    """Given: A circle and an ordered line with a tangent arc.
    When: Bind independently observed profile, guide and curve identifiers.
    Then: The commands retain only their actual dependencies and quantities.
    """
    path = PathIR(
        tuple(PathVertexIR(p) for p in ((0, 0), (0, -20), (30, -50))),
        (LineSegmentIR("Lead"), TangentArcSegmentIR("Bend")),
        closed=False,
    )
    guide = SketchIR("Guide", Plane.XZ, (path,))
    section = SketchIR("Section", Plane.XY, (Circle2DIR(4),))
    for op, kind, ids, options in (
        (SweepIR(section, guide, 2), "sweep", (9,), {"sketch": 9, "scale": 2}),
        (PipeIR(guide, 10), "pipe", (), {"diameter": 10}),
        (PipeIR(guide, 10, 2), "pipe", (), {"diameter": 10, "wall": 2}),
    ):
        plan = ProfilePathPlan(op)
        assert plan.guide() is guide
        command = plan.command_for("new", "Stock")
        with pytest.raises(ForgeError):
            plan.bind_sketches(command, (1, 2))
        bound = plan.bind_sketches(command, ids)
        with pytest.raises(ValueError):
            bound.to_dict()
        assert bound.bind_path(7, ("c8", "c3")).to_dict() == {
            "command": "solid." + kind,
            "params": {
                "operation": "new",
                "body_name": "Stock",
                "path_sketch": 7,
                "path": ["c8", "c3"],
                **options,
            },
        }
    plan = ProfilePathPlan(CoilIR(None, 40, 2, None, 20, 2.5))
    assert plan.guide() is None and not plan.sketch_dependencies()
    assert plan.command_for("new", None).to_dict() == {
        "command": "solid.coil",
        "params": {
            "operation": "new",
            "diameter": 40,
            "section_size": 2,
            "height": 20,
            "revolutions": 2.5,
        },
    }
