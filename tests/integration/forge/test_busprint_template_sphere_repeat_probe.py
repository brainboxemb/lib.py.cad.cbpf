"""Consumer-shaped probe of the existing moved-sphere cut repeat."""

from collections import Counter
from math import sqrt

import pytest

# Catalog template blob b644da7de6bf6526584cc1023db58eabfbe6536e; dimensions blob b14fece6b7d278a1e0923cbb2c275871568358ec.
# Inline only the imported nominal constants; replace the four relief cuts
# with one authored cut and its applied rectangular pattern. No product edits.
_SOURCE = "\"\"\"Full drill template and symmetric end templates in the mounting XY frame.\"\"\"\nfrom enum import Enum\n\nfrom cbpf import *\n\n\nclass TemplatePart(Enum):\n    FULL = \"full\"\n    LEFT = \"left\"\n    RIGHT = \"right\"\n\n\n@component\nclass BusPrintDrillTemplate:\n    part = TemplatePart.FULL\n\n    pcb_length_mm = 64\n    pcb_width_mm = 25\n    pcb_thickness_mm = 1.65\n    base_thickness_mm = 2\n    end_extension_mm = 9\n    pcb_hole_inset_mm = 4\n    hole_y_offset_mm = -0.5\n    outer_hole_offset_mm = 3.5\n    outer_hole_pitch_mm = 12\n    guide_diameter_mm = 8\n    guide_extra_height_mm = 3\n    drill_bush_height_mm = 10\n    mounting_bore_mm = 3.4\n    drill_bit_mm = 2.3\n    relief_depth_mm = 0.5\n    inner_relief_diameter_mm = 5\n    outer_relief_allowance_mm = 1.5\n    rj45_length_mm = 18\n    rj45_width_mm = 14\n    rj45_gap_mm = 10\n    rj45_y_offset_mm = 0.5\n    diamond_side_mm = 1.5\n    underside_diamond_side_mm = 2.5\n    underside_diamond_depth_mm = 0.4\n    round_mark_diameter_mm = 1.5\n    round_relief_diameter_mm = 2\n    diamond_inset_mm = 12\n    round_inset_mm = 6\n    crop_boundary_mm = 18\n\n    @property\n    def _half_length(self):\n        return self.pcb_length_mm / 2 + self.end_extension_mm\n\n    @property\n    def _inner_guide_height(self):\n        return self.base_thickness_mm + self.guide_extra_height_mm + self.pcb_thickness_mm\n\n    def build(self):\n        # X: -41                 0                 +41\n        #    | left crop |       |       | right crop |\n        #                -18             +18\n        # Mark stations at +/-29 (diamond), +/-35 (round).\n        # The original mount fixing coordinates are retained.\n        with Sketch(\"Template plate\", plane=Plane.XY) as sketch:\n            Rectangle2D(2 * self._half_length, self.pcb_width_mm)\n        plate = sketch.extrude(self.base_thickness_mm)\n        body = self._add_guides(plate)\n        body = self._drill_guides(body)\n        body = self._cut_connector_openings(body, plate)\n        body = self._cut_alignment_marks(body, plate)\n        body = self._relieve_round_marks(body)\n        return self._crop(body)\n\n    def _add_guides(self, plate):\n        # Both sets of guides start on the original plate top.\n        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm\n        with Sketch(\"PCB fixing guides\", plane=plate.top) as sketch:\n            seed = Circle2D(d=self.guide_diameter_mm).move(\n                x=-inner_x, y=self.hole_y_offset_mm,\n            )\n            sketch.mirror(seed, Axis.Y)\n        body = plate + sketch.extrude(\n            self._inner_guide_height - self.base_thickness_mm,\n        )\n\n        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm\n        with Sketch(\"Wood drilling guides\", plane=plate.top) as sketch:\n            seed = Circle2D(d=self.guide_diameter_mm).move(\n                x=-outer_x, y=-self.outer_hole_pitch_mm / 2,\n            )\n            sketch.rectangular_pattern(\n                seed, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),\n            )\n        return body + sketch.extrude(self.drill_bush_height_mm - self.base_thickness_mm)\n\n    def _drill_guides(self, body):\n        # Counterbores enter from the underside, so the guide remains\n        # narrow over the rest of its height.\n        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm\n        inner = CounterboreHole(\n            d=self.mounting_bore_mm, counterbore_d=self.inner_relief_diameter_mm,\n            counterbore_depth=self.relief_depth_mm, through_all=True,\n        ).at(-inner_x, self.hole_y_offset_mm, 0)\n        body = body + inner\n        body = body.rectangular_pattern(\n            inner, count=(2, 1), spacing=(2 * inner_x, self.outer_hole_pitch_mm),\n        )\n\n        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm\n        outer = CounterboreHole(\n            d=self.drill_bit_mm,\n            counterbore_d=self.drill_bit_mm + self.outer_relief_allowance_mm,\n            counterbore_depth=self.relief_depth_mm, through_all=True,\n        ).at(-outer_x, -self.outer_hole_pitch_mm / 2, 0)\n        body = body + outer\n        return body.rectangular_pattern(\n            outer, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),\n        )\n\n    def _cut_connector_openings(self, body, plate):\n        with Sketch(\"RJ45 openings\", plane=plate.top) as sketch:\n            seed = Rectangle2D(self.rj45_length_mm, self.rj45_width_mm).move(\n                x=(self.rj45_gap_mm + self.rj45_length_mm) / 2,\n                y=self.rj45_y_offset_mm,\n            )\n            sketch.mirror(seed, Axis.Y)\n        return body - sketch.extrude(self.base_thickness_mm, dir=Direction.NEGATIVE)\n\n    def _cut_alignment_marks(self, body, plate):\n        diamond_x = self._half_length - self.diamond_inset_mm\n        round_x = self._half_length - self.round_inset_mm\n        edge_y = self.pcb_width_mm / 2\n\n        # A square turned 45 degrees: four corners on the local axes.\n        r = self.diamond_side_mm * 0.7071067811865476\n        with Sketch(\"Edge alignment marks\", plane=plate.top) as sketch:\n            diamond = Polygon2D([(r, 0), (0, r), (-r, 0), (0, -r)]).move(\n                x=diamond_x, y=edge_y,\n            )\n            reflected = sketch.mirror(diamond, Axis.Y)\n            sketch.mirror(diamond, Axis.X)\n            sketch.mirror(reflected, Axis.X)\n            circle = Circle2D(d=self.round_mark_diameter_mm).move(\n                x=round_x, y=edge_y,\n            )\n            reflected = sketch.mirror(circle, Axis.Y)\n            sketch.mirror(circle, Axis.X)\n            sketch.mirror(reflected, Axis.X)\n        body = body - sketch.extrude(self.base_thickness_mm, dir=Direction.NEGATIVE)\n\n        r = self.underside_diamond_side_mm * 0.7071067811865476\n        with Sketch(\"Underside diamond reliefs\", plane=plate.bottom) as sketch:\n            diamond = Polygon2D([(r, 0), (0, r), (-r, 0), (0, -r)]).move(\n                x=diamond_x, y=edge_y,\n            )\n            reflected = sketch.mirror(diamond, Axis.Y)\n            sketch.mirror(diamond, Axis.X)\n            sketch.mirror(reflected, Axis.X)\n        return body - sketch.extrude(self.underside_diamond_depth_mm, dir=Direction.NEGATIVE)\n\n    def _relieve_round_marks(self, body):\n        x = self._half_length - self.round_inset_mm\n        y = self.pcb_width_mm / 2\n        seed = Sphere(d=self.round_relief_diameter_mm).move(x=-x, y=-y, z=-0.1)\n        body = body - seed\n        return body.rectangular_pattern(seed, count=(2, 2), spacing=(2 * x, 2 * y))\n\n    def _crop(self, body):\n        if self.part is TemplatePart.FULL:\n            return body\n        width = self._half_length - self.crop_boundary_mm\n        # Retain exactly one end; both crop stations are 18 mm from X=0.\n        if self.part is TemplatePart.RIGHT:\n            crop = Box(width, self.pcb_width_mm + 2,\n                       self.drill_bush_height_mm + 2,\n                       anchor=Anchor.BOTTOM_LEFT).move(\n                x=self.crop_boundary_mm, z=-1,\n            )\n        else:\n            crop = Box(width, self.pcb_width_mm + 2,\n                       self.drill_bush_height_mm + 2,\n                       anchor=Anchor.BOTTOM_RIGHT).move(\n                x=-self.crop_boundary_mm, z=-1,\n            )\n        return body & crop\n"


@pytest.mark.parametrize("part", ["FULL", "LEFT", "RIGHT"])
def test_busprint_template_sphere_repeat(
    part, native_case, forge_session, native_query
):
    """Given: The actual full or cropped drill template with prior marks.
    When: Repeat one spherical cut, edit length and reopen the saved model.
    Then: The independent volume, bounds, mark sections and color agree.
    """
    output, command = native_case(f"busprint_template_sphere_repeat_{part.lower()}")
    design = output / "model.sc"
    sides = (-1, 1) if part == "FULL" else ((-1,) if part == "LEFT" else (1,))
    nominal = 4835.884302947845 if part == "FULL" else 1881.9421514739222

    def verify(backend, length):
        (body,) = backend.measure()
        delta = (length - 64) / 2
        assert body.closed
        assert body.volume_mm3 == pytest.approx(
            nominal + len(sides) * delta * 25 * 2, abs=0.01, rel=0
        )
        xmin = -41 - delta if -1 in sides else 18
        xmax = 41 + delta if 1 in sides else -18
        assert body.minimum == pytest.approx((xmin, -12.5, 0), abs=1e-4)
        assert body.maximum == pytest.approx((xmax, 12.5, 10), abs=1e-4)
        rays, expected = [], []
        for sign_x in sides:
            for sign_y in (-1, 1):
                diamond = sign_x * (length / 2 + 9 - 12)
                circle = sign_x * (length / 2 + 9 - 6)
                for x, inward, height in (
                    (diamond, 0.5, None),
                    (diamond, 1.2, 0.4),
                    (circle, 0.5, None),
                    (circle, 0.85, sqrt(1 - 0.85**2) - 0.1),
                ):
                    rays.append(
                        {"origin": [x, sign_y * (12.5 - inward), -2], "dir": [0, 0, 1]}
                    )
                    expected.append(height)
        observed = native_query(
            backend,
            "view.pick",
            {"rays": rays, "bodies": [body.name], "clouds": False},
        )
        assert observed["frame"] == "rays" and not observed.get("warnings")
        for hit, height in zip(observed["hits"], expected, strict=True):
            if height is None:
                assert hit is None
            else:
                assert hit is not None
                assert hit["point"][2] == pytest.approx(height, abs=1e-4)
        appearance = native_query(backend, "appearance.list", {"body": body.name})
        assert appearance["body"]["appearance"]["color"].upper() == "#DC143C"

    with forge_session(output, command) as (forge, backend):
        source = _SOURCE + (
            f'\nmodel = BusPrintDrillTemplate(part=TemplatePart.{part}).with_appearance("#DC143C")\n'
        )
        model = forge.load_model(source, filename="busprint_drill_template.py")
        forge.execute(model)
        commands = Counter(item.to_dict()["command"] for item in backend.last_commands)
        assert commands["solid.sphere"] == 1
        assert commands["solid.pattern.rectangular"] == 3
        verify(backend, 64)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 64)
        for length in (68, 64):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "pcb_length_mm", "expression": length},
            )
            assert edit["errors"] == []
            verify(backend, length)
            forge.save(output / "edited.sc")
            native_query(backend, "doc.open", {"path": str(output / "edited.sc")})
            verify(backend, length)
