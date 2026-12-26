"""Static assembly composition preserves independent occurrence ownership."""

from pathlib import Path

import pytest

from cbpf import ForgeError
from cbpf.forge import Forge
from cbpf.ir.pose import OwnerPoses
from cbpf.ir.scalar import scalar_value

PART = """from cbpf import Assembly, Box, component, assembly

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


def test_symbolic_relative_alignment_keeps_semantic_paths():
    source = """
from cbpf import Anchor, Assembly, Box, Component, Parameter
height = Parameter("height_mm", 10)
with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, height)
    with Component("Part") as part:
        Box(20, 10, 6)
    part.align(group.child("Base").datum(Anchor.TOP), part.datum(Anchor.BOTTOM))
"""
    model = Forge().load_model(source)
    (group,) = model.objects
    action = group.objects[-1]
    pose = OwnerPoses.from_objects(group.objects).pose_of(action.target)
    assert scalar_value(pose.position[2]) == pytest.approx(8)
    assert action.xyz is None
    assert {p.name: p.evaluate() for p in model.parameters} == {"height_mm": 10}
    result = model.to_dict()["objects"][0]["objects"][-1]
    assert result["operation"] == "align"
    assert "xyz" not in result and "rotation" not in result
    assert result["relative"] == {
        "mode": "align",
        "support": {"path": [0, 0], "body": 0, "anchor": "top"},
        "child": {"path": [1], "body": 0, "anchor": "bottom"},
    }


def test_literal_alignment_preserves_tangential_pose():
    source = """
from cbpf import Anchor, Box, Component
with Component("Base") as base:
    Box(60, 40, 10)
with Component("Part") as part:
    Box(20, 10, 6)
part.at(x=50, y=8, rotation=(0, 0, 90))
part.align(base.datum(Anchor.TOP), part.datum(Anchor.BOTTOM))
model = base + part
"""
    model = Forge().load_model(source)
    action = model.objects[-1]
    pose = OwnerPoses.from_objects(model.objects).pose_of(action.target)
    assert pose.position == pytest.approx([50, 8, 8])
    assert pose.rotation == ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    serialized = model.to_dict()["objects"][-1]
    assert serialized["operation"] == "align"
    assert "xyz" not in serialized and "rotation" not in serialized


def test_on_side_mates_frames_with_local_offsets():
    source = """
from cbpf import Anchor, Box, Component
with Component("Base") as base:
    Box(60, 40, 10)
with Component("Part") as part:
    Box(20, 10, 6)
part.on(base.datum(Anchor.RIGHT), x=8, y=4)
model = base + part
"""
    model = Forge().load_model(source)
    action = model.objects[-1]
    pose = OwnerPoses.from_objects(model.objects).pose_of(action.target)
    assert pose.position == pytest.approx([33, 8, 4])
    serialized = model.to_dict()["objects"][-1]
    assert serialized["operation"] == "on"
    assert serialized["relative"]["mode"] == "on"
    assert "xyz" not in serialized and "rotation" not in serialized


@pytest.mark.parametrize(
    "tail",
    [
        "part.align(base.datum(Anchor.RIGHT), part.datum(Anchor.BOTTOM))",
        "part.align(base.datum(Anchor.TOP), base.datum(Anchor.BOTTOM))",
        "part.datum(Anchor.CENTER)",
        "part.datum(Anchor.TOP, body='Missing')",
        "part.on(base.datum(Anchor.TOP)); model = part",
    ],
)
def test_invalid_relative_placement_does_not_guess(tail):
    source = """
from cbpf import Anchor, Box, Component
with Component("Base") as base:
    Box(60, 40, 10)
with Component("Part") as part:
    Box(20, 10, 6)
"""
    with pytest.raises(
        ForgeError,
        match="datum|Datum|support|Support|Alignment|distinct occurrence roots",
    ):
        Forge().load_model(source + tail)


def test_multibody_datum_requires_explicit_local_body_name():
    source = """
from cbpf import Anchor, Box, Component
with Component("Base") as base:
    Box(60, 40, 10, name="First")
    Box(20, 10, 6, name="Second")
base.datum(Anchor.TOP, body="Second")
base.datum(Anchor.TOP)
"""
    with pytest.raises(ForgeError, match="found 2"):
        Forge().load_model(source)


def test_selected_assembly_preserves_authoring_not_selection_order():
    """Given: Authored occurrences, copy and placement actions and an unused root.
    When: Select assembly members in reverse order.
    Then: Retain the original chronology and exclude the unused root.
    """
    model = (
        Forge()
        .load_model(
            PART
            + """
first = Board(name="First")
second = first.copy(name="Second")
first.at(x=10)
second.at(x=20)
unused = Board(name="Unused")
unused.at(x=100)
model = second + first
"""
        )
        .to_dict()
    )
    objects = model["objects"]
    assert [item["type"] for item in objects] == [
        "component",
        "occurrence",
        "placement",
        "placement",
    ]
    assert objects[0]["occurrence_name"] == "First"
    assert objects[1]["source"] == 0
    assert [objects[2]["target"], objects[3]["target"]] == [0, 1]
    assert [objects[2]["xyz"], objects[3]["xyz"]] == [[10, 0, 0], [20, 0, 0]]
