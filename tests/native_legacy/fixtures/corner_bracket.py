"""Six-segment CornerBracket with public operation selectors."""

from forge import (
    CountersinkHole,
    Direction,
    Edges,
    Faces,
    Hole,
    Parameter,
    Plane,
    Polygon2D,
    Sketch,
    Vector,
)

arm_width_mm = Parameter("arm_width_mm", 24)
arm_height_mm = 12
horizontal_length_mm = 60
vertical_length_mm = 60
inside_radius_mm = Parameter("inside_radius_mm", 4)
outer_chamfer_mm = 6
arm_end_chamfer_mm = 3
tip_relief_mm = 0.6
side_chamfer_mm = 2

with Sketch("Profile", plane=Plane.XZ) as sketch:
    Polygon2D(
        [
            ("inner_horizontal", (0, 0)),
            ("horizontal_tip", (horizontal_length_mm, 0)),
            ("outer_horizontal", (horizontal_length_mm, arm_height_mm)),
            ("outer_vertical", (-arm_height_mm, arm_height_mm)),
            ("vertical_tip", (-arm_height_mm, -vertical_length_mm)),
            ("inner_vertical", (0, -vertical_length_mm)),
        ]
    )
body = sketch.extrude(arm_width_mm, dir=Direction.BOTH, name="CornerBracket")
body = body.fillet(inside_radius_mm, edges=Edges.at_start("inner_horizontal"))
body = body.chamfer(
    outer_chamfer_mm, edges=Edges.at_start("outer_vertical"), name="outer_corner"
)
body = body.chamfer(
    arm_end_chamfer_mm,
    edges=Edges.at_end("horizontal_tip") + Edges.at_start("vertical_tip"),
    name="arm_ends",
)
body = body.chamfer(
    tip_relief_mm,
    edges=Edges.at_start("horizontal_tip") + Edges.at_end("vertical_tip"),
)
body = body.chamfer(
    side_chamfer_mm,
    edges=(
        Edges.from_profile(
            "outer_horizontal", "outer_vertical", "horizontal_tip", "vertical_tip"
        )
        + Edges.from_operation("outer_corner", faces=(Faces.FRONT, Faces.BACK))
        + Edges.from_operation("arm_ends", faces=(Faces.FRONT, Faces.BACK))
    ),
)
body = body.chamfer(
    tip_relief_mm,
    edges=Edges.from_profile("inner_horizontal"),
    tangent_chain=True,
)

# Preserve the four reference wedge prisms using public solid transforms.
# The production wedge frames are fixed at the nominal dimensions.
_S2 = 2**0.5 / 2
_CUT_LENGTH = 2 * 2**0.5 + 2
_frames = (
    ((60 - 2 - _S2, 12 + _S2, 0), (90, 0, 45), _CUT_LENGTH),
    ((60 - 2 - _S2, -12 - _S2, 0), (90, 0, -45), -_CUT_LENGTH),
    ((0, 12 - 2 - _S2, -60 - _S2), (0, 45, 90), _CUT_LENGTH),
    ((0, -12 + 2 + _S2, -60 - _S2), (180, 45, -90), -_CUT_LENGTH),
)
for _origin, _rotation, _distance in _frames:
    _wedge = Polygon2D([(-1.6, -1), (1, -1), (1, 1.6)]).extrude(_distance)
    _wedge = _wedge.rotate(x=_rotation[0], y=_rotation[1], z=_rotation[2])
    body = body - _wedge.move(*_origin)

# Four preserved recessed bolt seats; each has four native hole operations.
for _position in (24, 42):
    for _outside, _entry, _inside, _direction in (
        ((_position, 0, 12), (_position, 0, 11), (_position, 0, 0), (0, 0, -1)),
        ((-12, 0, -_position), (-11, 0, -_position), (0, 0, -_position), (1, 0, 0)),
    ):
        _inward = Vector(*_direction)
        _outward = Vector(*(-value for value in _direction))
        body = body + Hole(d=10.4, depth=1, direction=_inward).at(*_outside)
        body = body + CountersinkHole(
            d=5.4, countersink_d=10.4, depth=11, direction=_inward
        ).at(*_entry)
        body = body + Hole(d=10.8, depth=0.2, direction=_inward).at(*_outside)
        body = body + Hole(d=5.8, depth=0.2, direction=_outward).at(*_inside)
