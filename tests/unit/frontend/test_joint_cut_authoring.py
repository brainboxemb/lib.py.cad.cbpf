"""Exercise the joint-cut operation through its public authoring entry point."""

import pytest

from cbpf import (
    Box,
    Faces,
    ForgeError,
    Parameter,
    Plane,
    Rectangle2D,
    Sketch,
    cut,
    feature,
)
from cbpf.frontend.authoring import collect_component, collect_roots, register
from cbpf.ir.model import ModelIR
from cbpf.ir.shape import JointCutIR


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-INTENT", id="TEST-JOINT-CUT-ORDER")
def test_joint_cut_replaces_exact_roots_once():
    """Given: Two bodies, an extrusion tool and an independent witness.
    When: Author a joint cut with reverse-authored target order.
    Then: Consume exactly the selected roots and preserve neutral identity.
    """
    with collect_roots() as roots:
        left = Box(5, 5, 10).move(x=-10)
        witness = Box(2, 2, 2).move(y=20)
        right = Box(5, 5, 10).move(x=10)
        depth = Parameter("depth_mm", 3)
        with Sketch("Cutters") as sketch:
            Rectangle2D(30, 2)
        tool = sketch.extrude(depth)
        result = cut(targets=(right, left), tool=tool)
        assert tuple(roots.values()) == (witness, result)
        intent = result.to_ir().geometry
        assert isinstance(intent, JointCutIR)
        assert intent.targets[0] is right.to_ir()
        assert intent.targets[1] is left.to_ir()
        assert intent.tool is tool.to_ir()
        model = ModelIR((witness.to_ir(), result.to_ir()))
        assert {item.name for item in model.parameters} == {"depth_mm"}


@pytest.mark.parametrize("collected", [False, True])
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-INTENT", id="TEST-JOINT-CUT-IDENTITY")
def test_equal_geometry_keeps_distinct_authored_targets(collected):
    """Given: Equal but separately constructed targets.
    When: Prepare their joint operation with or without a collector.
    Then: Retain both identities without treating equality as reuse.
    """

    def build():
        a = Box(5, 5, 10)
        b = Box(5, 5, 10)
        tool = Box(1, 2, 3)
        assert a.to_ir() == b.to_ir() and a.to_ir() is not b.to_ir()
        result = cut(targets=(a, b), tool=tool)
        intent = result.to_ir().geometry
        assert isinstance(intent, JointCutIR)
        assert intent.targets[0] is a.to_ir()
        assert intent.targets[1] is b.to_ir()
        ModelIR((result.to_ir(),))
        return result

    if collected:
        with collect_roots() as roots:
            result = build()
            assert tuple(roots.values()) == (result,)
    else:
        build()


@pytest.mark.parametrize(
    "defect", ["empty", "single", "repeat", "tool", "list", "wrong-type", "bad-tool"]
)
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-REJECTION", id="TEST-JOINT-CUT-SELECTION")
def test_invalid_joint_selection_keeps_scope(defect):
    """Given: An invalid ordered selection of targets or tool.
    When: Attempt joint-cut authoring.
    Then: Reject it before changing the collected roots.
    """
    with collect_roots() as roots:
        a, b, tool = Box(5, 5, 10), Box(6, 5, 10), Box(1, 2, 3)
        before = tuple(roots.values())
        targets = {
            "empty": (),
            "single": (a,),
            "repeat": (a, a),
            "tool": (a, tool),
            "list": [a, b],
            "wrong-type": (a, object()),
            "bad-tool": (a, b),
        }[defect]
        with pytest.raises(ForgeError) as caught:
            cut(targets=targets, tool=None if defect == "bad-tool" else tool)
        assert caught.value.code == "INVALID_BOOLEAN"
        assert tuple(roots.values()) == before


@pytest.mark.parametrize("defect", ["stale-target", "stale-tool", "untracked"])
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-REJECTION", id="TEST-JOINT-CUT-STALE")
def test_joint_cut_requires_current_roots(defect):
    """Given: A consumed or untracked body in the requested selection.
    When: Prepare the joint cut.
    Then: Refuse the stale identity and preserve all current roots.
    """
    external = Box(3, 4, 5)
    with collect_roots() as roots:
        a, b, tool = Box(5, 5, 10), Box(6, 5, 10), Box(1, 2, 3)
        if defect == "stale-target":
            a.move(x=10)
        elif defect == "stale-tool":
            tool.move(y=20)
        else:
            a = external
        before = tuple(roots.values())
        with pytest.raises(ForgeError, match="current body roots"):
            cut(targets=(a, b), tool=tool)
        assert tuple(roots.values()) == before


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-REJECTION", id="TEST-JOINT-CUT-OWNER")
def test_cross_owner_joint_cut_keeps_both_scopes():
    """Given: One body in the parent and two current component roots.
    When: Select the parent body for the component's joint cut.
    Then: Reject cross-owner consumption without changing either owner.
    """
    with collect_roots() as parent:
        foreign = Box(5, 5, 10)
        with collect_component() as local:
            body, tool = Box(6, 5, 10), Box(1, 2, 3)
            before = tuple(local.values())
            with pytest.raises(ForgeError) as caught:
                cut(targets=(foreign, body), tool=tool)
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(local.values()) == before
        assert tuple(parent.values()) == (foreign,)


@pytest.mark.parametrize("kind", ["configured", "edited"])
@pytest.mark.parametrize("collected", [False, True])
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-REJECTION", id="TEST-JOINT-CUT-METADATA")
def test_joint_cut_keeps_operand_metadata_on_rejection(kind, collected):
    """Given: A configured or independently edited operand.
    When: Select it for a joint cut in or outside a collector.
    Then: Reject the operation without discarding its metadata.
    """

    def build():
        size = Parameter("size_mm", 5)
        body, other, tool = Box(size, 5, 10), Box(6, 5, 10), Box(1, 2, 3)
        if kind == "configured":
            body.configure(active="A", columns=(size,), rows={"A": (5,)})
        else:
            body.set(size_mm=6)
        config, edits = body._configuration, body._parameter_edits
        with pytest.raises(ForgeError) as caught:
            cut(targets=(body, other), tool=tool)
        assert caught.value.code == (
            "INVALID_CONFIGURATION"
            if kind == "configured"
            else "INVALID_PARAMETER_EDIT"
        )
        assert body._configuration is config
        assert body._parameter_edits is edits
        return body, other, tool

    if collected:
        with collect_roots() as roots:
            expected = build()
            assert tuple(roots.values()) == expected
    else:
        build()


@pytest.mark.parametrize("selected", [False, True])
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-REJECTION", id="TEST-JOINT-CUT-ANCESTRY")
def test_joint_cut_rejects_shared_material_ancestry(selected):
    """Given: A source and a copy that shares its material dependency.
    When: Select both or retain the copy independently.
    Then: Reject the exclusive joint operation without consuming roots.
    """
    with collect_roots() as roots:
        a, b, tool = Box(5, 5, 10), Box(6, 5, 10), Box(1, 2, 3)
        copy = a.copy()
        before = tuple(roots.values())
        targets = (a, copy) if selected else (a, b)
        with pytest.raises(ForgeError, match="exclusive material dependencies"):
            cut(targets=targets, tool=tool)
        assert tuple(roots.values()) == before


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-REJECTION", id="TEST-JOINT-CUT-CAPTURE")
def test_joint_cut_cannot_capture_named_feature():
    """Given: An active named feature context and valid joint operands.
    When: Attempt the unsupported joint feature capture.
    Then: Leave the feature unbound and the original roots untouched.
    """
    with collect_roots() as roots:
        a, b, tool = Box(5, 5, 10), Box(6, 5, 10), Box(1, 2, 3)
        before = tuple(roots.values())
        handle = feature("Joint")
        with pytest.raises(ForgeError) as caught:
            with handle:
                cut(targets=(a, b), tool=tool)
        assert caught.value.code == "INVALID_FEATURE"
        assert handle._intent is None
        assert tuple(roots.values()) == before
        with handle:
            extra = Box(1, 1, 1)
        assert handle._configuration_target() is extra.to_ir()


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-REJECTION", id="TEST-JOINT-CUT-ROLLBACK")
def test_joint_cut_rolls_back_failed_registration(monkeypatch):
    """Given: Valid operands and a registration that fails after mutation.
    When: Commit the joint result using the existing transaction.
    Then: Restore the ordered roots and permit the same operands on retry.
    """

    def fail(result, *operands, intent=None):
        register(result, *operands, intent=intent)
        raise RuntimeError("registration failed")

    with collect_roots() as roots:
        a, b, tool = Box(5, 5, 10), Box(6, 5, 10), Box(1, 2, 3)
        before = tuple(roots.values())
        with monkeypatch.context() as patch:
            patch.setattr("cbpf.frontend.shapes.shape3d.register", fail)
            with pytest.raises(RuntimeError, match="registration failed"):
                cut(targets=(a, b), tool=tool)
        assert tuple(roots.values()) == before
        result = cut(targets=(a, b), tool=tool)
        assert tuple(roots.values()) == (result,)


@pytest.mark.parametrize(
    "operation",
    [
        "join",
        "cut",
        "intersect",
        "union",
        "tool",
        "joint-target",
        "joint-tool",
        "move",
        "at",
        "rotate",
        "mirror",
        "copy",
        "rename",
        "material",
        "appearance",
        "linear",
        "rectangular",
        "circular",
        "fillet",
        "chamfer",
        "draft",
        "shell",
        "set",
        "configure",
        "vertices",
        "segments",
        "face",
        "origin",
        "center",
        "top",
        "bottom",
        "left",
        "right",
        "front",
        "back",
    ],
)
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-REJECTION", id="TEST-JOINT-CUT-TERMINAL")
def test_joint_result_is_not_a_scalar_operand(operation):
    """Given: A completed joint result and two unrelated current bodies.
    When: Request a scalar operation, configuration or body reference.
    Then: Reject without replacing roots, assigning metadata or choosing a body.
    """
    with collect_roots() as roots:
        a, b, tool = Box(5, 5, 10), Box(6, 5, 10), Box(1, 2, 3)
        result = cut(targets=(a, b), tool=tool)
        other, extra = Box(1, 2, 3), Box(2, 3, 4)
        size = Parameter("size_mm", 5)
        before = tuple(roots.values())
        intent = result.to_ir()
        actions = {
            "join": lambda: result + other,
            "cut": lambda: result - other,
            "intersect": lambda: result & other,
            "union": lambda: result | other,
            "tool": lambda: other - result,
            "joint-target": lambda: cut(targets=(result, other), tool=extra),
            "joint-tool": lambda: cut(targets=(other, extra), tool=result),
            "move": lambda: result.move(x=1),
            "at": lambda: result.at(x=1),
            "rotate": lambda: result.rotate(z=90),
            "mirror": lambda: result.mirror(Plane.YZ),
            "copy": lambda: result.copy(),
            "rename": lambda: result.rename("Joint"),
            "material": lambda: result.with_material("Steel", density_g_cm3=7.8),
            "appearance": lambda: result.with_appearance("#FF0000"),
            "linear": lambda: result.linear_pattern(count=1, spacing=20),
            "rectangular": lambda: result.rectangular_pattern(count=(2, 2), spacing=20),
            "circular": lambda: result.circular_pattern(count=2),
            "fillet": lambda: result.fillet(1),
            "chamfer": lambda: result.chamfer(1),
            "draft": lambda: result.draft(5, faces=Faces.TOP, neutral_plane=Plane.XY),
            "shell": lambda: result.shell(1),
            "set": lambda: result.set(size_mm=6),
            "configure": lambda: result.configure(
                active="A", columns=(size,), rows={"A": (5,)}
            ),
            "vertices": lambda: result.vertices,
            "segments": lambda: result.segments,
            "face": lambda: result.face(Faces.TOP),
            "origin": lambda: result.origin,
            "center": lambda: result.center,
            "top": lambda: result.top,
            "bottom": lambda: result.bottom,
            "left": lambda: result.left,
            "right": lambda: result.right,
            "front": lambda: result.front,
            "back": lambda: result.back,
        }
        with pytest.raises(ForgeError, match="[Jj]oint material result"):
            actions[operation]()
        assert tuple(roots.values()) == before
        assert result.to_ir() is intent
        assert result._configuration is None
        assert result._parameter_edits == ()
