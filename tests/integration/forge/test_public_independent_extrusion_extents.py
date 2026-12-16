"""Exercise the approved extrusion API through public Python source."""

import math

import pytest


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-PUBLIC", id="TEST-EXTRUDE-PUBLIC-SOURCE"
)
@pytest.mark.parametrize("reference", [False, True])
def test_public_extent_source_replay(
    reference, native_case, forge_session, native_query
):
    """Given: Public Python source for independent signed or plane-reference endpoints.
    When: Compile and execute the source, then edit both parameters and reopen.
    Then: The named solid retains its analytic volume and bounds.
    """
    source = """
from cbpf import Circle2D, Parameter, Plane, Sketch, ToObject

back_mm = Parameter("back_mm", 4)
front_mm = Parameter("front_mm", 20)
with Sketch("Profile") as sketch:
    Circle2D(d=10)
"""
    if reference:
        source += """
upper = Plane.XY.move(z=front_mm)
model = sketch.extrude((0, ToObject(upper, offset=back_mm)), name="Cylinder")
"""
    else:
        source += """
model = sketch.extrude((-back_mm, front_mm), name="Cylinder")
"""
    output, command = native_case(f"public_extent_{reference}")
    design = output / "model.sc"

    def check(forge, back, front):
        lower, upper = (0, front + back) if reference else (-back, front)
        (body,) = forge.measure()
        assert body.name == "Cylinder" and body.closed
        assert body.minimum == pytest.approx((-5, -5, lower))
        assert body.maximum == pytest.approx((5, 5, upper))
        assert body.volume_mm3 == pytest.approx(25 * math.pi * (upper - lower))

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="extent.py")
        assert {parameter.name for parameter in model.parameters} == {
            "back_mm",
            "front_mm",
        }
        result = forge.execute(model)
        assert not result.simulated
        assert result.created_bodies == ("Cylinder",)
        check(forge, 4, 20)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        check(fresh, 4, 20)
        for key, value, back, front in (
            ("back_mm", 0, 0, 20),
            ("front_mm", 30, 0, 30),
            ("back_mm", 7, 7, 30),
            ("front_mm", 20, 7, 20),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == []
            check(fresh, back, front)
            fresh.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            check(fresh, back, front)
