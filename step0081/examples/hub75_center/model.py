"""HUB75 Center Coupler, source features 65–81, in physical local coordinates.

One rounded cross, one mirrored guide seed, three native feature patterns,
three native revolutions and one two-section seam loft. Optional reference
ticks and blind tapered holes are deliberately disabled for this baseline.
"""

from math import sqrt

from forge import (
    ArcTo,
    Axis,
    AxisLine,
    Close,
    Faces,
    LineTo,
    Loft,
    Parameter,
    Path2D,
    Plane,
    Polygon2D,
    RoundedRectangle2D,
    Sketch,
    Start,
    cadmath,
)


def center_coupler():
    """Author the actual retained Center geometry with editable size inputs."""
    size = Parameter("mid_size_mm", 80)
    wall = Parameter("mid_wall_mm", 4)
    base_depth = Parameter("mid_base_mm", 3)
    guide_depth = Parameter("mid_guide_mm", 6)
    fit = Parameter("mid_fit_mm", 0.25)
    rib_x = Parameter("mid_rib_x_mm", 12.6265625)
    rib_z = Parameter("mid_rib_z_mm", 9.9909375)
    bay_r = Parameter("mid_bay_r_mm", 4.990625)
    ro = Parameter("mid_ro_mm", 6)
    ri = Parameter("mid_ri_mm", 10)
    rounding = Parameter("mid_round_mm", 1.5)
    x = Parameter("mid_x_mm", rib_x + fit + wall)
    z = Parameter("mid_z_mm", rib_z + fit + wall)
    outer = Parameter("mid_outer_r_mm", cadmath.min(ro, cadmath.min(x, z) - 0.01))
    inner = Parameter(
        "mid_inner_r_mm", cadmath.min(ri, size / 2 - cadmath.max(x, z) - 0.01)
    )

    with Sketch("Rounded cross base", plane=Plane.XZ) as sketch:
        _rounded_cross(size / 2, x, z, outer, inner)
    body = sketch.extrude(base_depth, name="Center")

    # The source overlaps the base by 0.05 mm. Starting on its exact +Y
    # face is geometrically equivalent and preserves one native join.
    with Sketch("Guide quadrants", plane=body.face(Faces.BACK)) as sketch:
        seed = _guide(size, wall, fit, rib_x, rib_z, bay_r, rounding, x, z, outer, inner)
        left = sketch.mirror(seed, Axis.Y)
        sketch.mirror(seed, Axis.X)
        sketch.mirror(left, Axis.X)
    body = body + sketch.extrude(guide_depth)

    screw_x = Parameter("mid_screw_x_mm", 8)
    bushing_z = Parameter("mid_bushing_z_mm", 11)
    bushing_r = Parameter("mid_bushing_r_mm", 7)
    bushing_gap = Parameter("mid_bushing_gap_mm", 0.45)
    # Revolving a radial rectangle makes the exact cylindrical clearance
    # directly on the body. A symbolically moved Cylinder would require a
    # separate tool body and Boolean combine in the current translator.
    with Sketch("Bushing clearance half section", offset=bushing_z) as sketch:
        Polygon2D(
            [
                (-screw_x, 0),
                (-screw_x + bushing_r + bushing_gap, 0),
                (-screw_x + bushing_r + bushing_gap, guide_depth + 0.05),
                (-screw_x, guide_depth + 0.05),
            ]
        )
    clearance = sketch.revolve(
        axis=AxisLine(Axis.Y, origin=(-screw_x, 0, bushing_z))
    )
    body = (body - clearance).circular_pattern(clearance, count=2, axis=Axis.Y)

    # Exact stepped mounting profile; one native linear feature pattern.
    bore = Parameter("mid_screw_d_mm", 3.4) / 2
    relief_r = Parameter("mid_screw_relief_r_mm", 0.4)
    relief_d = Parameter("mid_screw_relief_d_mm", 0.2)
    tube_r = Parameter("mid_tube_r_mm", 4.25)
    tube_gap = Parameter("mid_tube_gap_mm", 0.45)
    pocket = Parameter("mid_tube_depth_mm", 0.9)
    sx = -screw_x
    with Sketch("Mounting half section") as sketch:
        Polygon2D(
            [
                (sx, -base_depth - 0.1),
                (sx + bore + relief_r, -base_depth - 0.1),
                (sx + bore + relief_r, -base_depth + relief_d),
                (sx + bore, -base_depth + relief_d),
                (sx + bore, -pocket),
                (sx + tube_r + tube_gap, -pocket),
                (sx + tube_r + tube_gap, 0.025),
                (sx, 0.025),
            ]
        )
    mount = sketch.revolve(axis=AxisLine(Axis.Y, origin=(sx, 0, 0)))
    body = (body - mount).linear_pattern(mount, count=2, spacing=2 * screw_x)

    # The locator is a 180-degree diagonal repeat, not a single mirror.
    pad_r = Parameter("mid_pad_r_mm", 4.7)
    pad_h = Parameter("mid_pad_h_mm", 2.4)
    pin_r = Parameter("mid_pin_r_mm", 1.05)
    pin_h = Parameter("mid_pin_h_mm", 2)
    with Sketch("Locator half section", offset=bushing_z) as sketch:
        Polygon2D(
            [
                (sx, -0.05),
                (sx + pad_r, -0.05),
                (sx + pad_r, pad_h),
                (sx + pin_r, pad_h),
                (sx + pin_r, pad_h + pin_h),
                (sx, pad_h + pin_h),
            ]
        )
    locator = sketch.revolve(axis=AxisLine(Axis.Y, origin=(sx, 0, bushing_z)))
    body = (body + locator).circular_pattern(locator, count=2, axis=Axis.Y)

    # Retained rounded seam foot and tip; no interpolated slices.
    seam = Parameter("mid_seam_mm", 2.8)
    taper = Parameter("mid_taper_mm", 12.5)
    inset = Parameter("mid_inset_mm", 1.25)
    height = Parameter("mid_key_h_mm", 4)
    end_r = Parameter("mid_key_end_r_mm", 1)
    width = seam - 2 * fit
    tip = width - 2 * inset * cadmath.min(height, taper) / taper
    with Sketch("Seam foot", plane=Plane.XZ, offset=0.05) as foot:
        RoundedRectangle2D(width, size, radius=cadmath.min(end_r, width / 2 - 0.01))
    with Sketch("Seam tip", plane=Plane.XZ, offset=-height - 0.05) as top:
        RoundedRectangle2D(tip, size, radius=cadmath.min(end_r, tip / 2 - 0.01))
    return body + Loft([foot, top])


def _rounded_cross(half, x, z, outer, inner):
    # Corner, radius, incoming and outgoing direction. Construct exact
    # tangent points and 45-degree arc midpoints without numerical freezing.
    corners = [
        ((-x, half), outer, (0, 1), (1, 0)),
        ((x, half), outer, (1, 0), (0, -1)),
        ((x, z), inner, (0, -1), (1, 0)),
        ((half, z), outer, (1, 0), (0, -1)),
        ((half, -z), outer, (0, -1), (-1, 0)),
        ((x, -z), inner, (-1, 0), (0, -1)),
        ((x, -half), outer, (0, -1), (-1, 0)),
        ((-x, -half), outer, (-1, 0), (0, 1)),
        ((-x, -z), inner, (0, 1), (-1, 0)),
        ((-half, -z), outer, (-1, 0), (0, 1)),
        ((-half, z), outer, (0, 1), (1, 0)),
        ((-x, z), inner, (1, 0), (0, 1)),
    ]
    elements = []
    for index, (point, radius, incoming, outgoing) in enumerate(corners):
        start = tuple(point[i] - incoming[i] * radius for i in range(2))
        end = tuple(point[i] + outgoing[i] * radius for i in range(2))
        center = tuple(start[i] + outgoing[i] * radius for i in range(2))
        through = tuple(
            center[i] + (incoming[i] - outgoing[i]) * radius / sqrt(2)
            for i in range(2)
        )
        elements.append(Start(*start) if index == 0 else LineTo(*start))
        elements.append(ArcTo(through=through, end=end))
    elements.append(Close())
    return Path2D(elements)


def _guide(size, wall, fit, rib_x, rib_z, bay_r, rounding, x, z, outer, inner):
    ix = Parameter("mid_ix_mm", rib_x + fit)
    iz = Parameter("mid_iz_mm", rib_z + fit)
    jx = Parameter("mid_jx_mm", rib_x + bay_r)
    jz = Parameter("mid_jz_mm", rib_z + bay_r)
    ir = Parameter("mid_ir_mm", bay_r - fit)
    g = Parameter("mid_g_mm", cadmath.min(rounding, wall / 2 - 0.05))
    oe = Parameter("mid_oe_mm", size / 2 - outer)
    oz = Parameter("mid_oz_mm", z - outer)
    ox = Parameter("mid_ox_mm", x - outer)
    gz = Parameter("mid_gz_mm", iz + g)
    gx = Parameter("mid_gx_mm", ix + g)
    a = (outer - g) / outer
    b = (outer - wall + g) / outer
    tip = Parameter("mid_tip_mm", outer * cadmath.sqrt(a * a - b * b))
    cx = oe + tip
    cz = oe + tip
    ratio = outer / (outer - g)
    tx = oe + tip * ratio
    tz = oz + (gz - oz) * ratio
    ux = ox + (gx - ox) * ratio
    uz = tx
    p0, p1, p2 = (-cx, -iz), (-tx, -tz), (-oe, -z)
    p3, p4, p5 = (-(x + inner), -z), (-x, -(z + inner)), (-x, -oe)
    p6, p7, p8, p9 = (-ux, -uz), (-ix, -cz), (-ix, -jz), (-jx, -iz)
    return Path2D(
        [
            Start(*p0),
            _arc(p0, p1, (-cx, -gz), g, "outer_end"),
            _arc(p1, p2, (-oe, -oz), outer, "outer_round"),
            LineTo(*p3, name="outer_straight"),
            _arc(p3, p4, (-(x + inner), -(z + inner)), inner, "inner_round"),
            LineTo(*p5, name="upright"),
            _arc(p5, p6, (-ox, -oe), outer, "upright_round"),
            _arc(p6, p7, (-gx, -cz), g, "upright_end"),
            LineTo(*p8, name="inner_straight"),
            _arc(p8, p9, (-jx, -jz), ir, "bay_round"),
            Close(name="close"),
        ]
    )


def _arc(start, end, center, radius, name):
    dx = (start[0] + end[0] - 2 * center[0]) / radius
    dy = (start[1] + end[1] - 2 * center[1]) / radius
    norm = cadmath.sqrt(dx * dx + dy * dy)
    through = (center[0] + radius * (dx / norm), center[1] + radius * (dy / norm))
    return ArcTo(through=through, end=end, name=name)


model = center_coupler()
