"""Original Hinge source authoring without a native CAD runtime."""

from pathlib import Path

import pytest

from cbpf.compilation.compiler import compile_model_source
from cbpf.ir.component import ComponentIR, JointIR, OccurrenceIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor_frame import AnchorFrame

EXAMPLE = Path(__file__).resolve().parents[3] / "examples/hinge/model.py"


@pytest.mark.parametrize("linked", [False, True])
@pytest.mark.verifies("VER-OCCURRENCE-REVOLUTE-SOURCE", id="TEST-HINGE-SOURCE")
def test_hinge_source(linked):
    """Given: The original leaf geometry and named component-local frames.
    When: Compile independent leaves or a fresh linked moving leaf.
    Then: Preserve the exact physical endpoints and neutral revolute intent.
    """
    source = EXAMPLE.read_text()
    if linked:
        source = source.replace(
            'HingeLeaf(name="LeafA")', 'HingeLeaf.instance(name="LeafA")'
        ).replace('HingeLeaf(name="LeafB")', 'HingeLeaf.instance(name="LeafB")')
    model = compile_model_source(source, "hinge.py")
    parent, child, joint = model.objects
    assert isinstance(parent, ComponentIR)
    assert isinstance(child, OccurrenceIR if linked else ComponentIR)
    assert isinstance(joint, JointIR)
    assert joint.parent is parent and joint.child is child
    if linked:
        assert child.source is parent
    assert joint.parent_anchor == joint.child_anchor == "hinge_axis"
    assert joint.value == 60 and joint.limits == (0, 180) and not joint.flip
    assert dict(parent.anchors)["hinge_axis"].to_dict() == {
        "origin": [0, 33, 4],
        "z": [-1, 0, 0],
        "x": [0, 0, -1],
    }
    assert model.to_dict()["objects"][-1] == {
        "type": "joint",
        "kind": "revolute",
        "parent": 0,
        "child": 1,
        "parent_anchor": "hinge_axis",
        "child_anchor": "hinge_axis",
        "name": "Hinge",
        "value": 60,
        "flip": False,
        "limits": [0, 180],
    }


@pytest.mark.parametrize(
    ("old", "new"),
    [
        ("value=60", "value=181"),
        ("z=(-1, 0, 0)", "z=(0, 0, 0)"),
        ('parent="hinge_axis"', 'parent="missing"'),
        ('kind="revolute"', 'kind="rigid"'),
        ("model = leaf_a + leaf_b", "model = leaf_b"),
        ("model = leaf_a + leaf_b", "leaf_b.move(x=5)\nmodel = leaf_a + leaf_b"),
        (
            'HingeLeaf(name="LeafB").attach(',
            'HingeLeaf(name="LeafB").move(x=2).attach(',
        ),
    ],
)
@pytest.mark.verifies("VER-OCCURRENCE-REVOLUTE-SOURCE", id="TEST-HINGE-INVALID")
def test_hinge_invalid_source(old, new):
    """Given: An invalid modification of the representative hinge.
    When: Compile without a native runtime.
    Then: Reject the unsupported or ambiguous intent before execution.
    """
    with pytest.raises(ForgeError) as caught:
        compile_model_source(EXAMPLE.read_text().replace(old, new), "invalid.py")
    assert caught.value.code == "INVALID_JOINT"


@pytest.mark.parametrize("linked", [False, True])
@pytest.mark.verifies("VER-OCCURRENCE-REVOLUTE-SOURCE", id="TEST-HINGE-EXPLICIT")
def test_hinge_explicit_frames(linked):
    """Given: The original leaf geometry with explicit component-local frames.
    When: Author the same revolute relation without naming the frame.
    Then: Preserve the literal axes, unlimited range and requested mating orientation.
    """
    source = EXAMPLE.read_text()
    if linked:
        source = source.replace("HingeLeaf(name=", "HingeLeaf.instance(name=")
    frame = "AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))"
    source = source.replace('parent="hinge_axis"', f"parent={frame}")
    source = source.replace('child="hinge_axis"', f"child={frame}")
    source = source.replace("limits=(0, 180)", "limits=None, flip=True")
    model = compile_model_source(source, "explicit_hinge.py")
    parent, child, joint = model.objects
    assert isinstance(joint, JointIR)
    assert joint.parent is parent and joint.child is child
    assert (
        joint.parent_anchor
        == joint.child_anchor
        == AnchorFrame((0, 33, 4), (-1, 0, 0), (0, 0, -1))
    )
    assert joint.limits is None and joint.flip
    assert model.parameters == ()


@pytest.mark.parametrize(
    ("old", "new"),
    [
        ("value=60", "value=True"),
        ("value=60", "value=float('inf')"),
        ("limits=(0, 180)", "limits=(180, 0)"),
        ("limits=(0, 180)", "limits=(0, float('nan'))"),
        ("z=(-1, 0, 0)", "z=(2, 0, 0)"),
        ("x=(0, 0, -1)", "x=(1, 0, 0)"),
        ("origin=(0, 33, 4)", "origin=(0, True, 4)"),
        ('name="Hinge"', 'name=" "'),
    ],
)
@pytest.mark.verifies("VER-OCCURRENCE-REVOLUTE-SOURCE", id="TEST-HINGE-BAD-FRAME")
def test_hinge_rejects_bad_frame_or_angle(old, new):
    """Given: A malformed frame, angle or limits in the original Hinge.
    When: Load the source without a backend.
    Then: Reject invalid intent before generating native commands.
    """
    with pytest.raises(ForgeError) as caught:
        compile_model_source(EXAMPLE.read_text().replace(old, new), "invalid.py")
    assert caught.value.code == "INVALID_JOINT"
