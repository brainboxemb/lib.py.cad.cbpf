"""Honeycomb Grille: mounting flange and tapered upper housing."""

from cbpf import *


@component
class HoneycombGrille:
    """Two chamfered squares with a straight and a tapered extrusion."""

    size_mm = 100
    flange_chamfer_mm = 10
    flange_thickness_mm = 3
    upper_chamfer_mm = 30
    upper_height_mm = 12
    upper_taper_deg = -30

    def build(self):
        """Draw the two profiles and apply the upper extrusion to the flange."""
        with Sketch("Mounting flange", plane=Plane.XY) as profile:
            self._chamfered_square(self.flange_chamfer_mm)
        flange = profile.extrude(self.flange_thickness_mm)

        with Sketch("Upper housing", plane=flange.top) as profile:
            self._chamfered_square(self.upper_chamfer_mm)
        housing = profile.extrude(
            self.upper_height_mm, taper_deg=self.upper_taper_deg
        )
        return (flange + housing).with_appearance("#FFD21A")

    def _chamfered_square(self, chamfer):
        """Draw the eight straight segments of a square with equal corner setbacks."""
        h = half(self.size_mm)
        flat = self.size_mm - 2 * chamfer
        Path2D([
            Start(-h + chamfer, -h),
            Right(flat),
            LineBy(chamfer, chamfer),
            Up(flat),
            LineBy(-chamfer, chamfer),
            Left(flat),
            LineBy(-chamfer, -chamfer),
            Down(flat),
            Close(),
        ])
