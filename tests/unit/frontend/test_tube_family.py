"""Tube family uses existing neutral shape operations only."""

import pytest

from cbpf import Anchor, Axis, Faces, ForgeError, OvalTube, Parameter, RectTube, Tube
from cbpf.ir import BoxIR, ShellIR
from cbpf.ir.model import ModelIR
from cbpf.ir.scalar import scalar_value


@pytest.mark.parametrize(
    ("axis", "faces"),
    [
        (Axis.X, (Faces.LEFT, Faces.RIGHT)),
        (Axis.Y, (Faces.FRONT, Faces.BACK)),
        (Axis.Z, (Faces.BOTTOM, Faces.TOP)),
    ],
)
@pytest.mark.verifies("VER-TUBE-ROUND-INTENT", id="TEST-TUBE-ROUND-INTENT")
def test_round_tube_axis_and_parameter_dependencies(axis, faces):
    """Lower public Tube authoring to a neutral shell history.

    Given: Three principal axes, named diameter/wall/height and bottom anchor.
    When: Tube creates a model without engine or backend.
    Then: The axial openings, anchor and parameter names are retained.
    """
    model = ModelIR(
        (
            Tube(
                d=Parameter("diameter_mm", 40),
                wall=Parameter("wall_mm", 2),
                h=Parameter("height_mm", 30),
                axis=axis,
                anchor=Anchor.BOTTOM,
            ).to_ir(),
        )
    )
    geometry = model.objects[0].geometry
    assert isinstance(geometry, ShellIR)
    assert geometry.open_faces == faces
    assert geometry.source.anchor is Anchor.BOTTOM
    assert {parameter.name for parameter in model.parameters} == {
        "diameter_mm",
        "wall_mm",
        "height_mm",
    }


@pytest.mark.parametrize(
    "construct",
    [
        lambda: Tube(d=40, wall=20, h=30),
        lambda: RectTube(80, 50, 25, 30),
        lambda: OvalTube(60, 40, 14, 30),
        lambda: OvalTube(40, 60, 2, 30),
        lambda: OvalTube(40, 40, 2, 30),
        lambda: Tube(d=40, wall=2, h=0),
    ],
    ids=[
        "round-wall-limit",
        "rect-wall-limit",
        "oval-curvature-limit",
        "swapped-ellipse-axes",
        "circular-ellipse",
        "zero-height",
    ],
)
@pytest.mark.verifies("VER-TUBE-INVALID", id="TEST-TUBE-INVALID")
def test_invalid_tube_dimensions(construct):
    """Reject invalid hollow-section inputs before execution.

    Given: A wall at the limit, invalid ellipse axes or zero height.
    When: The public tube constructor is called.
    Then: ForgeError is raised without invoking a backend.
    """
    with pytest.raises(ForgeError):
        construct()


@pytest.mark.verifies("VER-TUBE-OVAL-ANCHOR", id="TEST-TUBE-OVAL-ANCHOR")
def test_oval_keeps_own_origin_and_symbolic_anchor():
    """Preserve the authored oval origin and symbolic position.

    Given: Parametric OvalTube with FRONT_TOP_RIGHT anchor.
    When: Its neutral IR is inspected.
    Then: Origin stays zero; extrusion is negative and XY offsets are -30/+20.
    """
    shape = OvalTube(
        Parameter("width_mm", 60),
        Parameter("depth_mm", 40),
        Parameter("wall_mm", 2),
        Parameter("height_mm", 30),
        anchor=Anchor.FRONT_TOP_RIGHT,
    )
    intent = shape.to_ir()
    assert intent.origin_position() == (0, 0, 0)
    assert isinstance(intent.geometry, ShellIR)
    extrusion = intent.geometry.source.geometry
    assert extrusion.direction.value == "negative"
    assert extrusion.source.entity_geometry(0).position[0].evaluate() == -30
    assert extrusion.source.entity_geometry(0).position[1].evaluate() == 20


@pytest.mark.verifies("VER-TUBE-RECT-INTENT", id="TEST-TUBE-RECT-INTENT")
def test_rect_tube_keeps_box_anchor_and_parameters():
    """Given: A rectangular tube with four named dimensions and a bounds datum.
    When: Author the factory without a backend.
    Then: The exact box/shell intent retains all dimensions and the datum.
    """
    shape = RectTube(
        Parameter("width_mm", 60),
        Parameter("depth_mm", 40),
        Parameter("wall_mm", 2),
        Parameter("height_mm", 30),
        anchor=Anchor.FRONT_TOP_RIGHT,
    )
    model = ModelIR((shape.to_ir(),))
    shell = model.objects[0].geometry
    assert isinstance(shell, ShellIR)
    assert shell.open_faces == (Faces.BOTTOM, Faces.TOP)
    assert shell.source.anchor is Anchor.FRONT_TOP_RIGHT
    box = shell.source.geometry
    assert isinstance(box, BoxIR)
    assert (
        scalar_value(box.length),
        scalar_value(box.width),
        scalar_value(box.height),
        scalar_value(shell.thickness),
    ) == (60, 40, 30, 2)
    assert {parameter.name for parameter in model.parameters} == {
        "width_mm",
        "depth_mm",
        "height_mm",
        "wall_mm",
    }
