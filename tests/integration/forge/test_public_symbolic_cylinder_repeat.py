"""Verify public successive moved-cylinder joins with later bore operations."""

import math

import pytest

from cbpf.ir.component import ComponentIR


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-PUBLIC", id="TEST-SHAPE-SYMBOLIC-CYLINDER-PUBLIC"
)
def test_successive_symbolic_cylinder_patterns(
    native_case, forge_session, native_query
):
    """Given: A component with two independently authored spacer grids and six bores.
    When: Generate and change the PCB length and spacer height after reopening.
    Then: Preserve the same receiver, station positions, bore walls and volume.
    """
    output, command = native_case("public_symbolic_cylinder_repeat")
    design = output / "model.sc"
    source = """
from cbpf import Anchor, Box, Component, Cylinder

pcb_length_mm = 64
spacer_height_mm = 2
with Component("Owner") as owner:
    plate = Box(pcb_length_mm + 18, 25, 2, anchor=Anchor.BOTTOM, name="Plate")
    inner_x = pcb_length_mm / 2 - 4
    outer_x = pcb_length_mm / 2 + 4
    inner = Cylinder(d=8, h=spacer_height_mm, anchor=Anchor.BOTTOM).move(
        x=-inner_x, y=-0.5, z=2,
    )
    plate = plate + inner
    plate = plate.rectangular_pattern(
        inner, count=(2, 1), spacing=(2 * inner_x, 12),
    )
    outer = Cylinder(d=7, h=spacer_height_mm, anchor=Anchor.BOTTOM).move(
        x=-outer_x, y=-6, z=2,
    )
    plate = plate + outer
    plate = plate.rectangular_pattern(
        outer, count=(2, 2), spacing=(2 * outer_x, 12),
    )
    plate = plate - Cylinder(d=3.4, h=spacer_height_mm + 2, anchor=Anchor.BOTTOM).move(x=-inner_x, y=-0.5)
    plate = plate - Cylinder(d=3.4, h=spacer_height_mm + 2, anchor=Anchor.BOTTOM).move(x=inner_x, y=-0.5)
    plate = plate - Cylinder(d=3.4, h=spacer_height_mm + 2, anchor=Anchor.BOTTOM).move(x=-outer_x, y=-6)
    plate = plate - Cylinder(d=3.4, h=spacer_height_mm + 2, anchor=Anchor.BOTTOM).move(x=-outer_x, y=6)
    plate = plate - Cylinder(d=3.4, h=spacer_height_mm + 2, anchor=Anchor.BOTTOM).move(x=outer_x, y=-6)
    plate = plate - Cylinder(d=3.4, h=spacer_height_mm + 2, anchor=Anchor.BOTTOM).move(x=outer_x, y=6)
model = owner
"""
    values = {"pcb_length_mm": 64, "spacer_height_mm": 2}
    owner_id = None

    def verify(forge, backend):
        length = values["pcb_length_mm"]
        height = values["spacer_height_mm"]
        tree = native_query(backend, "component.list", {})
        (owner,) = [item for item in tree["components"] if item["id"] == owner_id]
        assert owner["bodies"] == ["Plate"]
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        expected = (
            2 * (length + 18) * 25
            + height * math.pi * (2 * 4**2 + 4 * 3.5**2)
            - 6 * (height + 2) * math.pi * 1.7**2
        )
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-(length + 18) / 2, -12.5, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            ((length + 18) / 2, 12.5, height + 2), abs=1e-5
        )
        stations = [(sign * (length / 2 - 4), -0.5) for sign in (-1, 1)] + [
            (sign * (length / 2 + 4), y) for sign in (-1, 1) for y in (-6, 6)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y + 2.5, 20], "dir": [0, 0, -1]} for x, y in stations
                ],
            },
        )["hits"]
        assert len(hits) == 6
        for hit, (x, y) in zip(hits, stations, strict=True):
            assert hit["point"] == pytest.approx((x, y + 2.5, height + 2), abs=1e-5)
        # Rays from inside each bore measure both the stock and spacer wall.
        rays = [(x, y, z) for x, y in stations for z in (1, 2 + height / 2)]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [{"origin": [x, y, z], "dir": [1, 0, 0]} for x, y, z in rays],
            },
        )["hits"]
        assert len(hits) == 12
        for hit, (x, y, z) in zip(hits, rays, strict=True):
            assert hit["point"] == pytest.approx((x + 1.7, y, z), abs=1e-5)

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="spacer_patterns.py")
        (definition,) = model.objects
        assert isinstance(definition, ComponentIR)
        authored = model.to_dict()
        result = forge.execute(model)
        assert model.to_dict() == authored
        (owner,) = result.created_components
        assert owner.name == "Owner" and owner.bodies == ("Plate",)
        owner_id = owner.component
        commands = [item.to_dict() for item in backend.last_commands]
        joins = [
            row
            for row in commands
            if row["command"] == "solid.cylinder"
            and row["params"]["operation"] == "join"
        ]
        assert len(joins) == 2
        assert all(row["params"]["targets"] == ["Plate"] for row in joins)
        patterns = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        assert len(patterns) == 2
        assert all(len(row["params"]["features"]) == 1 for row in patterns)
        assert patterns[0]["params"]["features"] != patterns[1]["params"]["features"]
        assert not any(
            row["command"] == "solid.combine" and row["params"]["operation"] == "join"
            for row in commands
        )
        verify(forge, backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(fresh, backend)
        for name, value in (
            ("pcb_length_mm", 68),
            ("spacer_height_mm", 3),
            ("pcb_length_mm", 64),
            ("spacer_height_mm", 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            values[name] = value
            verify(fresh, backend)
            fresh.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(fresh, backend)


# Catalog base source 19da0e950846ad2644401e6fe763cc35f42063e0.
# Only the spacer construction is replaced; imported dimensions are inlined
# from b14fece6b7d278a1e0923cbb2c275871568358ec.
_BUSPRINT_SOURCE = """
from cbpf import *


@component
class BusPrintBase:
    pcb_length_mm = 64
    pcb_width_mm = 25
    base_thickness_mm = 2
    spacer_height_mm = 2
    end_extension_mm = 9
    pcb_hole_inset_mm = 4
    hole_y_offset_mm = -0.5
    outer_hole_offset_mm = 3.5
    outer_hole_pitch_mm = 12
    inner_boss_diameter_mm = 8
    outer_boss_diameter_mm = 7
    mounting_bore_mm = 3.4
    rj45_length_mm = 18
    rj45_width_mm = 14
    rj45_gap_mm = 10
    rj45_y_offset_mm = 0.5
    notch_width_mm = 20
    notch_depth_mm = 14

    def build(self):
        # Top view, nominal dimensions, X along the PCB length.
        #   +Y     o       +--- notch ---+       o
        #          |   [RJ45]        [RJ45]      |
        #     -X   o  O                    O  o  +X
        #          +-----------------------------+
        # Outer stations: X +/-35.5, Y +/-6.
        # PCB stations: X +/-28, Y -0.5; wood top is Z=0.
        length = self.pcb_length_mm + 2 * self.end_extension_mm
        plate = Box(length, self.pcb_width_mm, self.base_thickness_mm,
                    anchor=Anchor.BOTTOM)
        body = self._cut_connector_openings(plate)
        body = self._add_spacers(body)
        return self._drill_mounting_holes(body)

    def _cut_connector_openings(self, body):
        # The connector footprints are reflected about the PCB centerline.
        with Sketch("RJ45 openings", plane=body.face(Faces.TOP)) as sketch:
            opening = Rectangle2D(self.rj45_length_mm, self.rj45_width_mm).move(
                x=(self.rj45_gap_mm + self.rj45_length_mm) / 2,
                y=self.rj45_y_offset_mm,
            )
            sketch.mirror(opening, Axis.Y)
        body = body - sketch.extrude(through_all=True)

        # The notch overlaps the connector openings and exits the +Y edge.
        notch = Box(self.notch_width_mm, self.notch_depth_mm + 1,
                    self.base_thickness_mm + 2,
                    anchor=Anchor.FRONT_BOTTOM).move(
            y=self.pcb_width_mm / 2 - self.notch_depth_mm, z=-1,
        )
        return body - notch

    def _add_spacers(self, body):
        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
        inner = Cylinder(
            d=self.inner_boss_diameter_mm, h=self.spacer_height_mm,
            anchor=Anchor.BOTTOM,
        ).move(x=-inner_x, y=self.hole_y_offset_mm, z=self.base_thickness_mm)
        body = body + inner
        body = body.rectangular_pattern(
            inner, count=(2, 1), spacing=(2 * inner_x, self.outer_hole_pitch_mm),
        )
        outer = Cylinder(
            d=self.outer_boss_diameter_mm, h=self.spacer_height_mm,
            anchor=Anchor.BOTTOM,
        ).move(x=-outer_x, y=-self.outer_hole_pitch_mm / 2, z=self.base_thickness_mm)
        body = body + outer
        return body.rectangular_pattern(
            outer, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),
        )

    def _drill_mounting_holes(self, body):
        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
        height = self.base_thickness_mm + self.spacer_height_mm

        inner = Hole(d=self.mounting_bore_mm, through_all=True).at(
            -inner_x, self.hole_y_offset_mm, height,
        )
        body = body + inner
        body = body.rectangular_pattern(
            inner, count=(2, 1), spacing=(2 * inner_x, self.outer_hole_pitch_mm),
        )

        outer = Hole(d=self.mounting_bore_mm, through_all=True).at(
            -outer_x, -self.outer_hole_pitch_mm / 2, height,
        )
        body = body + outer
        return body.rectangular_pattern(
            outer, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),
        )

model = BusPrintBase().with_appearance("#1E90FF")
"""


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-BUSPRINT", id="TEST-SHAPE-SYMBOLIC-CYLINDER-BUSPRINT"
)
def test_busprint_base_symbolic_spacers(native_case, forge_session, native_query):
    """Given: The catalog base with only its spacer construction replaced.
    When: Apply both cylinder patterns and edit PCB length after reopening.
    Then: Preserve the measured cuts, bores, appearance and editable geometry.
    """
    _verify_busprint_base(
        _BUSPRINT_SOURCE,
        "public_busprint_symbolic_spacers",
        native_case,
        forge_session,
        native_query,
    )


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-PATTERN-BUSPRINT", id="TEST-SHAPE-SYMBOLIC-PATTERN-BUSPRINT"
)
def test_busprint_base_ordinary_symbolic_spacers(
    native_case, forge_session, native_query
):
    """Given: The pinned catalog base with ordinary cylinder pattern operands.
    When: Join both patterns, drill the six original bores and edit saved length.
    Then: Preserve the same independently measured geometry and appearance.
    """
    start = _BUSPRINT_SOURCE.index("    def _add_spacers(")
    end = _BUSPRINT_SOURCE.index("    def _drill_mounting_holes(")
    source = (
        _BUSPRINT_SOURCE[:start]
        + """
    def _add_spacers(self, body):
        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
        inner = Cylinder(
            d=self.inner_boss_diameter_mm, h=self.spacer_height_mm,
            anchor=Anchor.BOTTOM,
        ).move(x=-inner_x, y=self.hole_y_offset_mm, z=self.base_thickness_mm)
        inner_posts = inner.rectangular_pattern(
            count=(2, 1), spacing=(2 * inner_x, self.outer_hole_pitch_mm),
        )
        outer = Cylinder(
            d=self.outer_boss_diameter_mm, h=self.spacer_height_mm,
            anchor=Anchor.BOTTOM,
        ).move(x=-outer_x, y=-self.outer_hole_pitch_mm / 2, z=self.base_thickness_mm)
        outer_posts = outer.rectangular_pattern(
            count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),
        )
        return body + inner_posts + outer_posts

"""
        + _BUSPRINT_SOURCE[end:]
    )
    _verify_busprint_base(
        source,
        "public_busprint_ordinary_symbolic_spacers",
        native_case,
        forge_session,
        native_query,
    )


def _verify_busprint_base(source, case, native_case, forge_session, native_query):
    output, command = native_case(case)
    design = output / "busprint.sc"

    def verify(forge, backend, length):
        (body,) = forge.measure()
        assert body.closed
        # Independent catalog area, plus six bosses, minus six through bores.
        expected = (
            2 * ((length + 18) * 25 - 2 * 18 * 14 - 20 * 14 + 2 * 5 * 9)
            + 2 * math.pi * (2 * 4**2 + 4 * 3.5**2)
            - 6 * 4 * math.pi * 1.7**2
        )
        if length == 64:
            assert expected == pytest.approx(3003.0371434285585, abs=1e-8)
        assert body.volume_mm3 == pytest.approx(expected, abs=0.01, rel=0)
        assert body.minimum == pytest.approx((-length / 2 - 9, -12.5, 0), abs=1e-4)
        assert body.maximum == pytest.approx((length / 2 + 9, 12.5, 4), abs=1e-4)
        stations = [(sign * (length / 2 - 4), -0.5) for sign in (-1, 1)] + [
            (sign * (length / 2 + 3.5), y) for sign in (-1, 1) for y in (-6, 6)
        ]
        faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
        bore_faces = [
            face
            for face in faces
            if face.get("cylinder")
            and face["cylinder"]["radius"] == pytest.approx(1.7, abs=1e-4)
        ]
        for x, y in stations:
            walls = [
                face
                for face in bore_faces
                if face["cylinder"]["origin"][:2] == pytest.approx((x, y), abs=1e-4)
            ]
            assert walls, (x, y)
            for face in walls:
                assert tuple(map(abs, face["cylinder"]["axis"])) == pytest.approx(
                    (0, 0, 1), abs=1e-4
                )
            area = sum(face["area"] for face in walls)
            assert area == pytest.approx(2 * math.pi * 1.7 * 4, abs=0.01, rel=1e-7)
            center_z = sum(face["area"] * face["centroid"][2] for face in walls) / area
            assert center_z == pytest.approx(2, abs=1e-4)
        rays = [
            {"origin": [x, y, z], "dir": [0, 0, dz]}
            for x, y in stations
            for z, dz in ((5, -1), (-1, 1))
        ]
        picks = native_query(
            backend, "view.pick", {"bodies": [body.name], "clouds": False, "rays": rays}
        )
        assert picks["frame"] == "rays"
        assert not picks.get("warnings")
        assert picks["hits"] == [None] * 12
        appearance = native_query(backend, "appearance.list", {"body": body.name})
        assert appearance["body"]["appearance"]["color"].upper() == "#1E90FF"

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="busprint_base.py")
        authored = model.to_dict()
        forge.execute(model)
        assert model.to_dict() == authored
        commands = [item.to_dict() for item in backend.last_commands]
        joins = [
            row
            for row in commands
            if row["command"] == "solid.cylinder"
            and row["params"]["operation"] == "join"
        ]
        assert len(joins) == 2
        patterns = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        assert len(patterns) == 4
        assert all(len(row["params"]["features"]) == 1 for row in patterns)
        assert len({tuple(row["params"]["features"]) for row in patterns}) == 4
        assert not any(
            row["command"] == "solid.combine" and row["params"]["operation"] == "join"
            for row in commands
        )
        verify(forge, backend, 64)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(fresh, backend, 64)
        for length in (68, 64):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "pcb_length_mm", "expression": length},
            )
            assert edit["errors"] == [], edit
            verify(fresh, backend, length)
            fresh.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(fresh, backend, length)
