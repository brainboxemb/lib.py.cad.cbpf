"""Static assembly composition preserves independent occurrence ownership."""

from pathlib import Path

import pytest

from forge import ForgeError
from forge.forge import Forge

PART = """from forge import Assembly, Box, component, assembly

@component
class Board:
    width_mm = 10

    def build(self):
        return Box(self.width_mm, 4, 2)
"""


def test_named_context_contains_independent_occurrences():
    model = (
        Forge()
        .load_model(
            PART
            + """
with Assembly("Frame") as model:
    first = Board()
    second = first.copy(name="Second")
    second.at(x=20)
"""
        )
        .to_dict()
    )
    (frame,) = model["objects"]
    assert frame["name"] == "Frame"
    assert frame["assembly"] is True
    assert [obj["type"] for obj in frame["objects"]] == [
        "component",
        "occurrence",
        "placement",
    ]
    assert frame["objects"][1]["source"] == 0
    assert frame["objects"][2]["target"] == 1


def test_addition_selects_members_without_spurious_native_groups():
    model = (
        Forge()
        .load_model(
            PART
            + """
unused = Board(name="Unused")
first = Board(name="First")
second = first.copy(name="Second")
third = second.copy(name="Third")
third.at(x=30)
first.at(x=10)
model = first + second + third
"""
        )
        .to_dict()
    )
    assert [obj["type"] for obj in model["objects"]] == [
        "component",
        "occurrence",
        "occurrence",
        "placement",
        "placement",
    ]
    assert model["objects"][0]["occurrence_name"] == "First"
    assert model["objects"][1]["source"] == 0
    assert model["objects"][2]["source"] == 1
    assert model["objects"][3]["target"] == 2
    assert model["objects"][4]["target"] == 0


def test_decorated_assembly_root_binds_only_parent_dimensions():
    model = Forge().load_model(
        PART
        + """
@assembly
class Frame:
    span_mm = 40

    def build(self):
        left = Board()
        right = left.copy()
        left.at(x=-self.span_mm / 2)
        right.at(x=self.span_mm / 2)
        return left + right

model = Frame()
"""
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {"span_mm": 40}
    (frame,) = model.to_dict()["objects"]
    assert frame["name"] == "Frame"
    assert [obj["type"] for obj in frame["objects"]] == [
        "component",
        "occurrence",
        "placement",
        "placement",
    ]


def test_named_subassembly_remains_nested_and_linked():
    model = (
        Forge()
        .load_model(
            PART
            + """
@assembly
class Panels:
    def build(self):
        first = Board()
        return first + first.copy().at(x=20)

@assembly
class Display:
    def build(self):
        panels = Panels()
        duplicate = panels.copy(name="Rear").at(y=40)
        return panels + duplicate

model = Display()
"""
        )
        .to_dict()
    )
    (display,) = model["objects"]
    panels, copy, pose = display["objects"]
    assert display["name"] == "Display"
    assert panels["name"] == "Panels"
    assert display["assembly"] is True
    assert panels["assembly"] is True
    assert len(panels["objects"]) == 3
    assert copy["source"] == 0
    assert pose["target"] == 1


@pytest.mark.parametrize(
    ("body", "code"),
    [
        ("a = Board(); model = a + a", "DUPLICATE_ASSEMBLY_MEMBER"),
        ("model = Board() + Box(1, 2, 3)", "INVALID_ASSEMBLY_MEMBER"),
        ('with Assembly("Bad"):\n    Box(1, 2, 3)', "INVALID_ASSEMBLY_MEMBER"),
        ("a = Board(); b = a.copy(); model = b + Board()", "INVALID_OCCURRENCE_SOURCE"),
        ("model = (Board() + Board()).at(x=10)", "UNNAMED_ASSEMBLY"),
        (
            "@assembly\nclass Bad:\n"
            "    def build(self):\n        a = Board()\n        Board()\n        return a\n"
            "model = Bad()",
            "INVALID_ASSEMBLY_BUILD",
        ),
    ],
)
def test_invalid_assembly_compositions(body, code):
    with pytest.raises(ForgeError) as error:
        Forge().load_model(PART + body)
    assert error.value.code == code


@pytest.mark.parametrize(
    "root",
    [
        "from imported_component_geometry import ImportedStaticFrame\nmodel = ImportedStaticFrame()",
        "from imported_component_geometry import ImportedStaticFrame as Frame\nmodel = Frame()",
        "import imported_component_geometry as geometry\nmodel = geometry.ImportedStaticFrame()",
    ],
)
def test_imported_assembly_roots_share_native_parameter_binding(monkeypatch, root):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "fixtures"))
    model = Forge().load_model(root)
    assert {p.name: p.evaluate() for p in model.parameters} == {"span_mm": 40}
