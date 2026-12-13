"""Verify public successive moved-cylinder joins with later bore operations."""

import math

import pytest

from cbpf.ir.component import ComponentIR


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-PUBLIC", id="TEST-SHAPE-SYMBOLIC-CYLINDER-PUBLIC"
)
def test_successive_symbolic_cylinder_patterns(native_case, forge_session, native_query):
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
        stations = [
            (sign * (length / 2 - 4), -0.5) for sign in (-1, 1)
        ] + [
            (sign * (length / 2 + 4), y) for sign in (-1, 1) for y in (-6, 6)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y + 2.5, 20], "dir": [0, 0, -1]}
                    for x, y in stations
                ],
            },
        )["hits"]
        assert len(hits) == 6
        for hit, (x, y) in zip(hits, stations, strict=True):
            assert hit["point"] == pytest.approx((x, y + 2.5, height + 2), abs=1e-5)
        # Rays from inside each bore measure both the stock and spacer wall.
        rays = [
            (x, y, z) for x, y in stations for z in (1, 2 + height / 2)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, z], "dir": [1, 0, 0]} for x, y, z in rays
                ],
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
            row for row in commands
            if row["command"] == "solid.cylinder" and row["params"]["operation"] == "join"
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
