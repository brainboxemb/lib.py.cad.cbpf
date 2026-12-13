"""Research complete Pi consumer replay with ordinary attached tool syntax."""

from collections import Counter

import pytest

from cbpf.ir.component import ComponentIR


# Exact catalog model blob 70e33350c7d9a3e302f5e1d00dc10dbdf9438ebe at c50ac0a5088ec9cc8f72dfde8a67e91937abf239;
# only the mounting-post helper uses the ordinary patterned tool instead.
_SOURCE = "\"\"\"Rounded Raspberry Pi 4 enclosure with the restored connector layout.\"\"\"\nfrom cbpf import *\n\n\n@component\nclass PlasticEnclosurePi:\n    \"\"\"Open case, mounting posts, connector openings, vents and engraving.\"\"\"\n\n    board_width_mm = 85\n    board_depth_mm = 56\n    height_mm = 24\n    wall_mm = 2\n    corner_radius_mm = 5\n\n    CASE_ALLOWANCE_MM = 10\n    RIM_RADIUS_MM = 1\n    POST_OUTER_D_MM = 6\n    POST_BORE_D_MM = 2.5\n    POST_HEIGHT_MM = 4\n    POST_SEED_X_MM = -39\n    POST_SEED_Y_MM = -24.5\n    POST_PITCH_X_MM = 58\n    POST_PITCH_Y_MM = 49\n\n    VENT_WIDTH_MM = 3\n    VENT_LENGTH_MM = 28\n    VENT_PITCH_MM = 7\n    VENT_COUNT = 5\n    VENT_CENTER_X_MM = -8\n    VENT_FIRST_Y_MM = -14\n    LABEL_DEPTH_MM = 0.6\n    LABEL_HEIGHT_MM = 6\n\n    def build(self):\n        \"\"\"Form the case, add the posts and cut the functional openings.\"\"\"\n        enclosure = self._shell()\n        enclosure = self._mounting_posts(enclosure)\n        enclosure = self._front_ports(enclosure)\n        enclosure = self._right_ports(enclosure)\n        enclosure = self._floor_vents(enclosure)\n        return self._engrave_label(enclosure)\n\n    def _shell(self):\n        \"\"\"Round the outer corners, hollow the case and round the rim.\"\"\"\n        enclosure = Box(\n            self.board_width_mm + self.CASE_ALLOWANCE_MM,\n            self.board_depth_mm + self.CASE_ALLOWANCE_MM,\n            self.height_mm,\n            anchor=BOTTOM,\n            name=\"PlasticEnclosurePi\",\n        )\n        enclosure = enclosure.fillet(self.corner_radius_mm, edges=Edges.VERTICAL)\n        enclosure = enclosure.shell(self.wall_mm, open=Faces.TOP)\n        return enclosure.fillet(\n            self.RIM_RADIUS_MM,\n            edges=Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP),\n            tangent_chain=True,\n        )\n\n    def _mounting_posts(self, enclosure):\n        \"\"\"Join one annular post to the floor and repeat its mounting grid.\"\"\"\n        # Top view: fixed PCB mounting centers on the inner floor.\n        #  +----------------------------------+  +Y\n        #  |    o-----------------------o     |\n        #  |    |    POST_PITCH_X_MM    |     |\n        #  |    |                       |     |  POST_PITCH_Y_MM\n        #  |    o-----------------------o     |\n        #  +----^-----------------------------+  -> +X\n        #       seed: (POST_SEED_X_MM, POST_SEED_Y_MM)\n        # Keep the board's retained mounting pattern fixed as the case grows.\n        with Sketch(\"Mounting post\", plane=enclosure.face(Faces.INNER_BOTTOM)) as post:\n            Circle2D(d=self.POST_OUTER_D_MM).move(x=self.POST_SEED_X_MM, y=self.POST_SEED_Y_MM)\n            Circle2D(d=self.POST_BORE_D_MM).move(x=self.POST_SEED_X_MM, y=self.POST_SEED_Y_MM)\n        standoff = post.extrude(self.POST_HEIGHT_MM)\n        posts = standoff.rectangular_pattern(\n            count=(2, 2), spacing=(self.POST_PITCH_X_MM, self.POST_PITCH_Y_MM),\n        )\n        return enclosure + posts\n\n    def _front_ports(self, enclosure):\n        \"\"\"Cut the USB-C and two micro-HDMI openings through the front wall.\"\"\"\n        USB_C_WIDTH_MM = 10\n        HDMI_WIDTH_MM = 8\n        PORT_HEIGHT_MM = 4\n        PORT_CENTER_Z_MM = 9.5\n        USB_C_X_MM = -31.3\n        HDMI_FIRST_X_MM = -16.5\n        HDMI_SECOND_X_MM = -3\n\n        # Front elevation in the attached face sketch:\n        #            USB-C      HDMI 1      HDMI 2\n        #            [----]      [--]        [--]   Z=PORT_CENTER_Z_MM\n        #            ------------------------------------------> X\n        # The centers are fixed by the retained connector layout.\n        with Sketch(\"Pi ports\", plane=enclosure.face(Faces.OUTER_FRONT)) as ports:\n            Rectangle2D(USB_C_WIDTH_MM, PORT_HEIGHT_MM).move(x=USB_C_X_MM, y=PORT_CENTER_Z_MM)\n            Rectangle2D(HDMI_WIDTH_MM, PORT_HEIGHT_MM).move(x=HDMI_FIRST_X_MM, y=PORT_CENTER_Z_MM)\n            Rectangle2D(HDMI_WIDTH_MM, PORT_HEIGHT_MM).move(x=HDMI_SECOND_X_MM, y=PORT_CENTER_Z_MM)\n        # Cut only this wall, not the opposite wall of the case.\n        return enclosure - ports.extrude(-self.wall_mm)\n\n    def _right_ports(self, enclosure):\n        \"\"\"Cut the shared USB and Ethernet opening through the right wall.\"\"\"\n        PORT_WIDTH_MM = 50\n        PORT_HEIGHT_MM = 14\n        PORT_CENTER_Z_MM = 15\n        with Sketch(\"USB and Ethernet\", plane=enclosure.face(Faces.OUTER_RIGHT)) as ports:\n            Rectangle2D(PORT_WIDTH_MM, PORT_HEIGHT_MM).move(y=PORT_CENTER_Z_MM)\n        return enclosure - ports.extrude(-self.wall_mm)\n\n    def _floor_vents(self, enclosure):\n        \"\"\"Pattern five rectangular ventilation openings through the floor.\"\"\"\n        # The underside reverses local Y. The row is centered about Y=0,\n        # and each slot's long direction is X.\n        with Sketch(\"Floor vents\", plane=enclosure.face(Faces.OUTER_BOTTOM)) as vents:\n            seed = Rectangle2D(self.VENT_LENGTH_MM, self.VENT_WIDTH_MM).move(\n                x=self.VENT_CENTER_X_MM, y=self.VENT_FIRST_Y_MM,\n            )\n            vents.linear_pattern(\n                seed,\n                count=self.VENT_COUNT,\n                spacing=self.VENT_PITCH_MM,\n                direction=Axis.Y,\n            )\n        return enclosure - vents.extrude(through_all=True)\n\n    def _engrave_label(self, enclosure):\n        \"\"\"Recess the text into the inner floor from the unique rim plane.\"\"\"\n        # Posts divide the inner floor face; the rim remains a stable\n        # sketch support. Cut through the open cavity and 0.6 mm into the floor.\n        with Sketch(\"Pi 4 engraving\", plane=enclosure.face(Faces.RIM_TOP)) as label:\n            Text2D(\"Pi 4\", height=self.LABEL_HEIGHT_MM, font=\"DejaVu Sans Bold\").move(x=-9, y=18)\n        return enclosure - label.extrude(\n            -(self.height_mm - self.wall_mm + self.LABEL_DEPTH_MM),\n        )\n\n\nPETG = Material(\"PETG\", density_g_cm3=1.27, color=\"#2a8696\")\nmodel = PlasticEnclosurePi.with_material(PETG)()\n"

_NOMINAL = {
    "board_width_mm": 85,
    "board_depth_mm": 56,
    "height_mm": 24,
    "wall_mm": 2,
    "corner_radius_mm": 5,
}
_CHANGED = dict(zip(_NOMINAL, (87, 58, 26, 2.2, 6), strict=True))
_VOLUMES = (
    23844.172022030103,
    24283.313614683684,
    24846.455207337298,
    26106.986172252247,
    28518.17412900899,
    28407.87668549596,
)


def test_full_pi_ordinary_pattern_consumer(native_case, forge_session, native_query):
    """Given: The restored complete Pi enclosure with only its post syntax changed.
    When: Build, save/reopen and reproduce the catalog cumulative parameter edits.
    Then: Independent catalog volumes, bounds, inputs, PETG and commands agree.
    """
    output, command = native_case("full_pi_ordinary_pattern_consumer")
    design = output / "model.sc"

    def verify(backend, values, volume):
        (body,) = backend.measure()
        assert body.closed and body.name == "PlasticEnclosurePi"
        assert body.volume_mm3 == pytest.approx(volume, abs=0.05, rel=0)
        x = (values["board_width_mm"] + 10) / 2
        y = (values["board_depth_mm"] + 10) / 2
        assert body.minimum == pytest.approx((-x, -y, 0), abs=1e-4)
        assert body.maximum == pytest.approx((x, y, values["height_mm"]), abs=1e-4)
        rows = native_query(backend, "parameters.list", {"user_only": True})["parameters"]
        assert {row["name"] for row in rows} == set(_NOMINAL)
        for row in rows:
            assert row["unit"] == "mm"
            assert row["value"] == pytest.approx(values[row["name"]], abs=1e-8)
        mass = native_query(backend, "assembly.mass_properties", {"every_placement": True})
        (measured,) = [
            body for occurrence in mass["occurrences"] for body in occurrence["bodies"]
        ]
        assert measured["name"] == body.name
        assert measured["material"] == "PETG"
        assert measured["density_g_cm3"] == pytest.approx(1.27, abs=1e-9)
        assert measured["volume_mm3"] == pytest.approx(body.volume_mm3, abs=0.01)
        assert measured["mass_kg"] == pytest.approx(body.volume_mm3 * 1.27 / 1e6, abs=1e-9)
        appearance = native_query(backend, "appearance.list", {"body": body.name})
        assert appearance["body"]["appearance"]["color"].upper() == "#2A8696"

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(_SOURCE, filename="plastic_enclosure_pi.py")
        (definition,) = model.objects
        assert isinstance(definition, ComponentIR)
        result = forge.execute(model)
        (component,) = result.created_components
        assert component.bodies == ("PlasticEnclosurePi",)
        commands = Counter(item.to_dict()["command"] for item in backend.last_commands)
        for name, count in {
            "solid.box": 1, "solid.fillet": 2, "solid.shell": 1,
            "plastic.boss": 0, "solid.extrude": 5, "sketch.pattern.rectangular": 1,
            "sketch.text": 1, "material.create": 1, "material.assign": 1,
            "solid.pattern.rectangular": 1, "solid.combine": 0,
        }.items():
            assert commands[name] == count, (name, commands)
        verify(backend, _NOMINAL, _VOLUMES[0])
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        values = _NOMINAL.copy()
        verify(backend, values, _VOLUMES[0])
        for (name, value), volume in zip(_CHANGED.items(), _VOLUMES[1:], strict=True):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            values[name] = value
            verify(backend, values, volume)
            forge.save(output / "edited.sc")
            native_query(backend, "doc.open", {"path": str(output / "edited.sc")})
            verify(backend, values, volume)
        edit = native_query(backend, "parameters.change", {"changes": _NOMINAL})
        assert edit["errors"] == []
        verify(backend, _NOMINAL, _VOLUMES[0])
        native_query(backend, "doc.open", {"path": str(design)})
        edit = native_query(backend, "parameters.change", {"changes": _CHANGED})
        assert edit["errors"] == []
        verify(backend, _CHANGED, _VOLUMES[-1])
