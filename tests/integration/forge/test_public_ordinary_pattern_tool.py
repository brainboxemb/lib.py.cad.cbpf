"""Exercise the ordinary public pattern tool inside a component."""

import math

import pytest

from cbpf.ir.component import ComponentIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, ShapeIR


@pytest.mark.verifies(
    "VER-SHAPE-PATTERN-TOOL-PUBLIC", id="TEST-SHAPE-PATTERN-TOOL-PUBLIC"
)
@pytest.mark.parametrize("operator", ["+", "|", "-"])
def test_public_ordinary_pattern_tool(operator, native_case, forge_session, native_query):
    """Given: An ordinary public rectangular pattern of cylindrical tools.
    When: Combine it with a named component-local plate and edit after reopen.
    Then: Only the plate belongs to the component and the geometry is editable.
    """
    cut = operator == "-"
    output, command = native_case(f"public_pattern_tool_{ord(operator)}")
    design = output / "model.sc"
    height, start = (5, 3) if cut else (8, 4)
    source = f"""
from cbpf import Anchor, Box, Component, Cylinder, Parameter

count = Parameter("tool_count", 3)
pitch = Parameter("pitch_mm", 10)
height = Parameter("height_mm", {height})

with Component("Owner") as owner:
    plate = Box(60, 40, 5, anchor=Anchor.BOTTOM, name="Plate")
    seed = Cylinder(d=4, h=height, anchor=Anchor.BOTTOM).move(-20, -5, {start})
    tools = seed.rectangular_pattern(count=(count, 2), spacing=(pitch, 12))
    result = plate {operator} tools

model = owner
"""
    owner_id = None
    values = {"tool_count": 3, "pitch_mm": 10, "height_mm": height}

    def verify(backend):
        tree = native_query(backend, "component.list", {})
        (owner,) = [item for item in tree["components"] if item["id"] == owner_id]
        assert owner["bodies"] == ["Plate"]
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        n, pitch, h = values["tool_count"], values["pitch_mm"], values["height_mm"]
        expected = 12000 + 2 * n * 4 * math.pi * (-2 if cut else h - 1)
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-30, -20, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (30, 20, 5 if cut else start + h), abs=1e-5
        )
        points = [
            (-20 + i * pitch, -5 + j * 12 + offset)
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
                "rays": [
                    {"origin": [x, y, 30], "dir": [0, 0, -1]}
                    for x, y in points
                ],
            },
        )["hits"]
        assert len(hits) == len(points)
        expected_z = 3 if cut else start + h
        assert [hit["point"][2] for hit in hits] == pytest.approx(
            [expected_z, 5] * (2 * n), abs=1e-5
        )

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="ordinary_pattern_tool.py")
        (definition,) = model.objects
        assert isinstance(definition, ComponentIR)
        (body,) = definition.objects
        assert isinstance(body, ShapeIR)
        assert isinstance(body.geometry, BooleanIR)
        assert body.geometry.operation == ("cut" if cut else "join")
        pattern = body.geometry.right.geometry
        assert isinstance(pattern, BodyPatternIR)
        assert not pattern.has_feature_source
        result = forge.execute(model)
        (owner,) = result.created_components
        assert owner.name == "Owner" and owner.bodies == ("Plate",)
        owner_id = owner.component
        verify(backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for name, value in (
            ("tool_count", 4),
            ("pitch_mm", 12),
            ("height_mm", height + 1),
            ("tool_count", 1),
            ("tool_count", 3),
            ("pitch_mm", 10),
            ("height_mm", height),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            values[name] = value
            verify(backend)
            forge.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
