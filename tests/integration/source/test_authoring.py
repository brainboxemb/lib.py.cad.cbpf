"""Public model loading and root collection."""

from pathlib import Path
from textwrap import indent

import pytest

from cbpf import Box, ForgeError
from cbpf.forge import Forge
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.shape import JointCutIR, Shape3DIR


@pytest.mark.parametrize(
    ("source", "count"),
    [
        ("a = Box(1, 2, 3); b = Box(1, 2, 3)", 2),
        ("a = Box(1, 2, 3); b = a.move(x=4)", 1),
        ("a = Box(1, 2, 3); b = Box(2, 3, 4); c = a + b", 1),
        ("a = Box(1, 2, 3); b = a; c = a.move(x=4)", 1),
        ("a = Box(1, 2, 3); b = Box(2, 3, 4).on(a.top)", 2),
        ("Rectangle2D(4, 4).extrude(2)", 1),
        ("(Rectangle2D(4, 4) - Circle2D(d=2)).extrude(2)", 1),
        ("with Sketch() as sketch:\n    Rectangle2D(4, 4)", 1),
        (
            "with Sketch() as sketch:\n    Rectangle2D(4, 4)\nsketch.extrude(2)",
            1,
        ),
        ("Box(1, 2, 3); model = Box(2, 3, 4)", 1),
    ],
)
def test_implicit_roots(tmp_path: Path, source: str, count: int) -> None:
    """Given: A model file with the stated authoring operations.
    When: Load the file through Forge.
    Then: The number of root objects matches the expected count.
    """
    path = tmp_path / "model.py"
    path.write_text("from cbpf import Box, Rectangle2D, Circle2D, Sketch\n" + source)
    assert len(Forge().load_file_model(path).objects) == count


def test_collection_resets_on_error(tmp_path: Path) -> None:
    """Given: A model file that creates a box before raising an error.
    When: Load the failing file, then load a new one-box model.
    Then: The first load raises ForgeError and the new model contains one root.
    """
    path = tmp_path / "model.py"
    path.write_text("from cbpf import Box\nBox(1, 2, 3)\nraise RuntimeError()")
    with pytest.raises(ForgeError):
        Forge().load_file_model(path)
    Box(4, 5, 6)
    path.write_text("from cbpf import Box\nBox(1, 2, 3)")
    assert len(Forge().load_file_model(path).objects) == 1


@pytest.mark.parametrize("mode", ["implicit", "explicit", "linked"])
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-SOURCE", id="TEST-JOINT-CUT-COMPILER")
def test_joint_cut_candidate_compiler_preserves_roots(tmp_path, mode):
    """Given: A joint authoring candidate with ordinary collected model roots.
    When: Compile equivalent memory and file sources.
    Then: Preserve the selected owner, target ordering and shared parameters.
    """
    prefix = """\
from cbpf import Box, Component, Parameter, Rectangle2D, Sketch, cut

witness = Box(2, 2, 2, name="Witness").move(y=20)
"""
    body = """\
height = Parameter("height_mm", 10)
depth = Parameter("depth_mm", 3)
left = Box(5, 5, height, name="Left").move(x=-10)
right = Box(6, 5, height, name="Right").move(x=10)
with Sketch("Cutters") as sketch:
    Rectangle2D(30, 2)
tool = sketch.extrude(depth)
joint = cut(targets=(right, left), tool=tool)
"""
    if mode == "linked":
        source = (
            prefix
            + 'with Component("Part") as part:\n'
            + indent(body, "    ")
            + '\nlinked = part.copy(name="Linked").move(x=60)\n'
        )
    else:
        source = prefix + body
        if mode == "explicit":
            source += "\nmodel = joint\n"
    path = tmp_path / "joint.py"
    path.write_text(source)
    model = Forge().load_model(source)
    assert Forge().load_file_model(path).to_dict() == model.to_dict()
    assert {parameter.name for parameter in model.parameters} == {
        "height_mm",
        "depth_mm",
    }
    if mode == "linked":
        witness, part, linked, placement = model.objects
        assert isinstance(witness, Shape3DIR) and witness.name == "Witness"
        assert isinstance(part, ComponentIR)
        assert isinstance(linked, OccurrenceIR) and linked.source is part
        assert isinstance(placement, PlacementIR) and placement.target is linked
        (root,) = part.objects
    elif mode == "explicit":
        (root,) = model.objects
    else:
        witness, root = model.objects
        assert isinstance(witness, Shape3DIR) and witness.name == "Witness"
    assert isinstance(root, Shape3DIR)
    assert isinstance(root.geometry, JointCutIR)
    assert [target.name for target in root.geometry.targets] == ["Right", "Left"]


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-SOURCE", id="TEST-JOINT-CUT-COMPILER-RESET")
def test_rejected_joint_cut_does_not_leak_compiler_scope():
    """Given: A source selecting a stale consumed body.
    When: Reject the joint cut and load an independent model.
    Then: Report the authored error and preserve fresh root collection.
    """
    source = """\
from cbpf import Box, cut

a = Box(5, 5, 10)
b = Box(6, 5, 10)
tool = Box(1, 2, 3)
a.move(x=20)
joint = cut(targets=(a, b), tool=tool)
"""
    forge = Forge()
    with pytest.raises(ForgeError) as caught:
        forge.load_model(source, filename="joint.py")
    assert caught.value.code == "INVALID_BOOLEAN"
    assert caught.value.location["path"] == "joint.py"
    fresh = forge.load_model("from cbpf import Box\nBox(1, 2, 3)\n")
    (root,) = fresh.objects
    assert isinstance(root, Shape3DIR)
    assert root.to_dict()["geometry"]["length"] == 1


def test_explicit_component_selection(tmp_path: Path):
    """Given: A file with an unrelated body and an explicitly selected component.
    When: Load the file through Forge.
    Then: Return only the selected component definition.
    """
    model = tmp_path / "model.py"
    model.write_text(
        "from cbpf import Box, Component\nBox(1, 1, 1)\n"
        'with Component("Part") as model:\n    Box(1, 2, 3)\n'
    )
    (part,) = Forge().load_file_model(model).objects
    assert isinstance(part, ComponentIR)
