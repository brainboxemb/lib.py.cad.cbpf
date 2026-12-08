"""Native M8 sheet rail: all complete physical openings follow one length."""
from math import pi

from cbpf import Axis, Circle2D, Plane, Polygon2D, Sketch, SlotCenterToCenter2D, cadmath, component, num

from MountingRailM8 import (
    PROFILE_WIDTH_MM, PROFILE_HEIGHT_MM, THICKNESS_MM, OPENING_MM,
    BEND_RADIUS_MM, K_FACTOR,
)


@component
class MountingRailLengthDriven:
    """Reusable length-driven rail, with a fixed start and fabrication-first geometry."""

    length_mm = 250

    def build(self):
        # Develop the neutral axis for the four 90-degree folds.
        bend_allowance_mm = pi / 2 * (BEND_RADIUS_MM + K_FACTOR * THICKNESS_MM)
        projection_mm = BEND_RADIUS_MM + THICKNESS_MM - bend_allowance_mm / 2
        back_span_mm = PROFILE_WIDTH_MM - 2 * projection_mm
        side_span_mm = PROFILE_HEIGHT_MM - 2 * projection_mm
        lip_span_mm = (PROFILE_WIDTH_MM - OPENING_MM) / 2 - projection_mm
        flat_half_mm = (back_span_mm + 2 * side_span_mm + 2 * lip_span_mm) / 2
        inner_fold_mm = back_span_mm / 2
        outer_fold_mm = inner_fold_mm + side_span_mm

        # Flat XY blank; +Y is the product-pattern direction.
        with Sketch("Flat rail blank", plane=Plane.XY) as blank:
            Polygon2D([
                (-flat_half_mm, 0), (flat_half_mm, 0),
                (flat_half_mm, self.length_mm), (-flat_half_mm, self.length_mm),
            ])
        rail = blank.sheet_metal(
            thickness=THICKNESS_MM,
            bend_radius=BEND_RADIUS_MM,
            k_factor=K_FACTOR,
            rule_name="Mounting Rail M8 Rule",
        )

        # Complete profiles: the far end of each original opening is the
        # inclusion threshold. Round openings repeat every 50 mm; the
        # longitudinal and transverse slots each repeat every 100 mm.
        round_count = cadmath.floor((self.length_mm - 18.75) / 50) + 1
        longitudinal_count = cadmath.floor((self.length_mm - 42.5) / 100) + 1
        transverse_count = cadmath.max(
            1, cadmath.floor((self.length_mm - 91.7) / 100) + 1,
        )
        with Sketch("Round and longitudinal openings", plane=Plane.XY,
                    offset=THICKNESS_MM) as openings:
            round_seed = Circle2D(d=12.5).move(y=12.5)
            openings.linear_pattern(round_seed, count=round_count, spacing=50,
                                    direction=Axis.Y, alignment="start")
            longitudinal_seed = SlotCenterToCenter2D((0, 35.7), (0, 39.3), 6.4)
            openings.linear_pattern(longitudinal_seed, count=longitudinal_count,
                                    spacing=100, direction=Axis.Y, alignment="start")
        rail = rail - openings.extrude(-2 * THICKNESS_MM)

        # The third original opening can be absent, rather than count=0.
        # Its underlying native pattern stays positive; the exact applied
        # cut is explicitly suppressed below the transverse end threshold.
        with Sketch("Optional transverse openings", plane=Plane.XY,
                    offset=THICKNESS_MM) as transverse:
            seed = SlotCenterToCenter2D((-3.3, 87.5), (3.3, 87.5), 8.4)
            transverse.linear_pattern(seed, count=transverse_count, spacing=100,
                                      direction=Axis.Y, alignment="start")
        cutter = transverse.extrude(-2 * THICKNESS_MM)
        rail = rail - cutter

        # Lip folds first; then the sides. Use a fixed material pick between
        # the first round opening and slot, inside even the 50 mm blank.
        # The numeric line is a fold datum, not a length parameter.
        for x_mm in (-outer_fold_mm, outer_fold_mm, -inner_fold_mm, inner_fold_mm):
            rail = rail.fold(
                line=((num(x_mm), 0, 0), (num(x_mm), 250, 0)),
                angle=90, fixed=(0, 25, 0), flip=False,
            )
        return rail.feature_suppress_when(cutter, self.length_mm, below=91.7)
