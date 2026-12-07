"""Generic M8 rail, native fabrication order, original 27/18 reference section."""
from math import pi

from cbpf import Circle2D, Plane, Polygon2D, Sketch, SlotCenterToCenter2D, component, num

PROFILE_WIDTH_MM = 27.0
PROFILE_HEIGHT_MM = 18.0
THICKNESS_MM = 1.25
OPENING_MM = 15.0
BEND_RADIUS_MM = 1.25
K_FACTOR = 0.40


@component
class MountingRailM8:
    """Reusable native sheet rail, with fabrication-first geometry."""

    # Current supported minimum length: 100 mm (one complete repeat).
    # TODO: support lengths down to 50 mm and derive all fitting openings
    # from length alone; CBPF #175 / #594 track independent sheet patterns
    # and optional feature suppression before folds:
    # https://github.com/brainboxemb/lib.py.cad.cbpf/issues/175
    # https://github.com/brainboxemb/lib.py.cad.cbpf/issues/594
    # Until then, explicitly choose repeat_count so full repeats fit.
    length_mm = 250
    repeat_count = 2
    repeat_pitch_mm = 100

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

        # One 100 mm product repeat, starting at Y=12.5:
        #       O     longitudinal slot     O     transverse slot
        # The four disjoint profiles share one physical sheet cut.
        with Sketch("Repeat openings", plane=Plane.XY, offset=THICKNESS_MM) as openings:
            Circle2D(d=12.5).move(y=12.5)
            SlotCenterToCenter2D((0, 35.7), (0, 39.3), 6.4)
            Circle2D(d=12.5).move(y=62.5)
            SlotCenterToCenter2D((-3.3, 87.5), (3.3, 87.5), 8.4)
        cutter = openings.extrude(-2 * THICKNESS_MM)
        rail = rail - cutter
        rail = rail.rectangular_pattern(
            cutter, count=(1, self.repeat_count),
            spacing=(25, self.repeat_pitch_mm), plane=Plane.XY,
        )

        # Lip folds first; then the sides. Use a fixed material pick between
        # the first round opening and slot, inside even the 100 mm blank.
        # The numeric line is a fold datum, not a length parameter.
        for x_mm in (-outer_fold_mm, outer_fold_mm, -inner_fold_mm, inner_fold_mm):
            rail = rail.fold(
                line=((num(x_mm), 0, 0), (num(x_mm), 250, 0)),
                angle=90, fixed=(0, 25, 0), flip=False,
            )
        return rail
