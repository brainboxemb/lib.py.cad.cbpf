"""Ordinary reusable model geometry: no Forge internals or source preprocessing."""

from forge import Box, cadmath

PITCH_MM = 100
TAPER_LENGTH_MM = 10
TAPER_INSET_MM = 1
LANE_GRID_MM = 2.5
COUNT = 3


def dimensions(length_mm, key_height_mm):
    """Derive reference count, taper and rounded lane from fixed dimensions."""
    count = cadmath.floor(length_mm / PITCH_MM)
    taper_ratio = cadmath.min(key_height_mm, TAPER_LENGTH_MM) / TAPER_LENGTH_MM
    width = 10 - 2 * TAPER_INSET_MM * taper_ratio
    height = cadmath.round(length_mm / 2 / LANE_GRID_MM) * LANE_GRID_MM / 10
    return count, width, height


class ImportedGeometry:
    """Reusable geometry selected by two independent local component roots."""

    length_mm = 250
    key_height_mm = 5
    patterned = True

    def build(self):
        """Return a single box with or without the derived reference count."""
        count, width, height = dimensions(self.length_mm, self.key_height_mm)
        return Box(count * 10 if self.patterned else 10, width, height)
