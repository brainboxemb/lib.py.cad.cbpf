"""Exercise the public symbolically moved ordinary pattern tool."""

import math

import pytest

from cbpf.ir.component import ComponentIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, Shape3DIR


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-PATTERN-PUBLIC", id="TEST-SHAPE-SYMBOLIC-PATTERN-PUBLIC"
)
@pytest.mark.parametrize("operator", ["+", "|", "-"])
def test_public_symbolic_pattern_tool(
    operator, native_case, forge_session, native_query, verify_parameter_edits
):
    """Given: An ordinary public rectangular pattern of symbolically moved cylinders.
    When: Combine it with a named component-local plate and edit after reopen.
    Then: Only the plate belongs to the component and the geometry is editable.
    """
    cut = operator == "-"
    output, command = native_case(f"public_symbolic_pattern_tool_{ord(operator)}")
    design = output / "model.sc"
    height, start = (5, 3) if cut else (8, 4)
    source = f"""
from cbpf import Anchor, Box, Component, Cylinder, Parameter

length_mm = 60
inset_mm = 10
count = Parameter("tool_count", 1)
pitch = Parameter("pitch_mm", 10)
height = Parameter("height_mm", {height})

with Component("Owner") as owner:
    plate = Box(length_mm, 40, 5, anchor=Anchor.BOTTOM, name="Plate")
    seed = Cylinder(d=4, h=height, anchor=Anchor.BOTTOM).move(
        x=-length_mm / 2 + inset_mm, y=-5, z={start},
    )
    tools = seed.rectangular_pattern(count=(count, 2), spacing=(pitch, 12))
    result = plate {operator} tools

model = owner
"""
    owner_id = None
    values = {
        "tool_count": 1,
        "pitch_mm": 10,
        "height_mm": height,
        "length_mm": 60,
        "inset_mm": 10,
    }

    def verify(backend):
        tree = native_query(backend, "component.list", {})
        (owner,) = [item for item in tree["components"] if item["id"] == owner_id]
        assert owner["bodies"] == ["Plate"]
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        n, pitch, h = values["tool_count"], values["pitch_mm"], values["height_mm"]
        length, inset = values["length_mm"], values["inset_mm"]
        expected = 200 * length + 2 * n * 4 * math.pi * (-2 if cut else h - 1)
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length / 2, -20, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (length / 2, 20, 5 if cut else start + h), abs=1e-5
        )
        points = [
            (-length / 2 + inset + i * pitch, -5 + j * 12 + offset)
            for i in range(n)
            for j in range(2)
            for offset in (0, 3)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [{"origin": [x, y, 30], "dir": [0, 0, -1]} for x, y in points],
            },
        )["hits"]
        assert len(hits) == len(points)
        expected_z = 3 if cut else start + h
        assert [hit["point"][2] for hit in hits] == pytest.approx(
            [expected_z, 5] * (2 * n), abs=1e-5
        )

    with forge_session(output, command, role="build") as (forge, backend):
        model = forge.load_model(source, filename="ordinary_pattern_tool.py")
        (definition,) = model.objects
        assert isinstance(definition, ComponentIR)
        (body,) = definition.objects
        assert isinstance(body, Shape3DIR)
        assert isinstance(body.geometry, BooleanIR)
        assert body.geometry.operation == ("cut" if cut else "join")
        pattern = body.geometry.right.geometry
        assert isinstance(pattern, BodyPatternIR)
        assert not pattern.has_feature_source
        authored = model.to_dict()
        result = forge.execute(model)
        assert model.to_dict() == authored
        commands = [item.to_dict() for item in backend.last_commands]
        (seed,) = [row for row in commands if row["command"] == "solid.cylinder"]
        assert seed["params"]["operation"] == ("cut" if cut else "join")
        assert "length_mm" in seed["params"]["base"][0]
        assert "inset_mm" in seed["params"]["base"][0]
        (repeat,) = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        assert len(repeat["params"]["features"]) == 1
        assert not any(
            row["command"] in {"solid.combine", "solid.move"} for row in commands
        )
        (owner,) = result.created_components
        assert owner.name == "Owner" and owner.bodies == ("Plate",)
        owner_id = owner.component
        verify(backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        verify_parameter_edits(
            backend,
            design,
            values,
            verify,
            (
                [
                    ("tool_count", 4),
                    ("length_mm", 66),
                    ("inset_mm", 12),
                    ("pitch_mm", 12),
                    ("height_mm", height + 1),
                ],
                [("tool_count", 1)],
                [("tool_count", 3)],
                [
                    ("length_mm", 60),
                    ("inset_mm", 10),
                    ("pitch_mm", 10),
                    ("height_mm", height),
                ],
            ),
            save=forge.save,
        )
