"""Translate shell thickness and resolve SolidCraft face identities without CAD."""

import pytest

from cbpf.backend.solidcraft.commands.shell import ShellCommand
from cbpf.backend.solidcraft.faces import select_face
from cbpf.backend.solidcraft.shell_faces import observe_shell_faces, shell_face_name
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ModelIR, Shape3DIR, ShellIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyCopyIR, BodyMoveIR, BodyRotateIR, BooleanIR, Face
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces


@pytest.mark.verifies("VER-SC-SHELL-WIRE-BINDING", id="TEST-SC-SHELL-WIRE-BINDING")
def test_shell_binds_symbolic_thickness():
    """Retain the wall parameter when binding the shell command.

    Given: ShellIR with wall_mm and top and bottom openings.
    When: Translate and bind the command to Tray and the two face names.
    Then: The solid.shell command retains wall_mm, both names and inward direction.
    """
    wall = ParameterIR("wall_mm", LiteralIR(2), "mm")
    source = Shape3DIR(BoxIR(80, 50, 30), name="Tray")
    model = ModelIR(
        (Shape3DIR(ShellIR(source, wall, (Faces.TOP, Faces.BOTTOM)), name="Tray"),)
    )

    command = ShapeTranslator().translate(model)[-1].command

    assert isinstance(command, ShellCommand)
    bound = command.bind("Tray", None).bind_faces(("top", "bottom"))
    assert bound.to_dict() == {
        "command": "solid.shell",
        "params": {
            "body": "Tray",
            "faces": ["top", "bottom"],
            "thickness": "wall_mm",
            "direction": "inside",
            "tangent_chain": False,
        },
    }


@pytest.mark.parametrize("names", [(), ("top",), ("top", "top")])
@pytest.mark.verifies("VER-SC-SHELL-INVALID-BINDINGS", id="TEST-SC-SHELL-INVALID-FACES")
def test_shell_rejects_missing_or_duplicate_bound_faces(names):
    """Given: A shell intent with two distinct openings.
    When: Bind missing, incomplete or duplicate SolidCraft face names.
    Then: ValueError rejects the binding before command serialization.
    """
    source = Shape3DIR(BoxIR(80, 50, 30))
    command = ShellCommand(2, (Face(source, Faces.TOP), Face(source, Faces.BOTTOM)))
    with pytest.raises(ValueError, match="distinct exact shell faces"):
        command.bind("Tray", None).bind_faces(names)


@pytest.mark.verifies(
    "VER-SC-SHELL-INVALID-BINDINGS",
    id="TEST-SC-SHELL-INCOMPLETE-BINDING",
)
def test_shell_requires_target_and_exact_face_bindings():
    """Given: A shell command with one neutral opening.
    When: Serialize without target or without exact face name.
    Then: ValueError rejects a missing body or face binding.
    """
    source = Shape3DIR(BoxIR(80, 50, 30))
    command = ShellCommand(2, (Face(source, Faces.TOP),))
    with pytest.raises(ValueError, match="Expected one shell target"):
        command.bind(None, None)
    with pytest.raises(ValueError, match="Missing shell body or face bindings"):
        command.bind("Tray", None).to_dict()
    with pytest.raises(ValueError, match="Missing shell body or face bindings"):
        command.bind_faces(("top",)).to_dict()


@pytest.mark.verifies("VER-SC-SHELL-LINEAGE", id="TEST-SC-SHELL-LINEAGE")
def test_shell_lineage_distinguishes_floor_rim_and_stale_faces():
    """Given: Exact source and generated planes with a distractor parallel plane.
    When: Bind shell-relative selectors using observed feature and plane identity.
    Then: Floor, exterior and rim names resolve; a unique split descendant
          survives, while missing or ambiguous identities are rejected.
    """
    source = Shape3DIR(BoxIR(80, 50, 30))
    shell = ShellIR(source, 2, (Faces.TOP,))
    owner = Shape3DIR(shell)
    before = {
        "body": "Tray",
        "faces": [
            _face(0, "F1:bottom", -1, -15),
            _face(1, "F1:top", 1, 15),
        ],
    }
    after = {
        "body": "Tray",
        "faces": [
            _face(0, "F1:bottom", -1, -15),
            _face(1, "F2:floor", 1, -13),
            _face(2, "F1:top", 1, 15),
            _face(3, "F3:unrelated", 1, -13),
        ],
    }
    names = {id(shell): observe_shell_faces(shell, "Tray", before, after, 2)}
    for selector, expected in (
        (Faces.INNER_BOTTOM, "F2:floor"),
        (Faces.OUTER_BOTTOM, "F1:bottom"),
        (Faces.RIM_TOP, "F1:top"),
    ):
        reference = Face(owner, selector)
        assert shell_face_name(reference, names) == expected
        bound = select_face(reference, "Tray", after, exact_name=expected)
        assert bound.name == expected
    for selector in (Faces.INNER_TOP, Faces.OUTER_TOP, Faces.RIM_BOTTOM):
        with pytest.raises(ForgeError) as caught:
            shell_face_name(Face(owner, selector), names)
        assert caught.value.code == "FACE_NOT_FOUND"
    reference = Face(owner, Faces.INNER_BOTTOM)
    stale = {"body": "Tray", "faces": [after["faces"][-1]]}
    with pytest.raises(ForgeError) as caught:
        select_face(reference, "Tray", stale, exact_name="F2:floor")
    assert caught.value.code == "FACE_NOT_FOUND"
    survivor = _face(5, "F2:floor#[F4:side]", 1, -13)
    split = {"body": "Tray", "faces": [survivor]}
    bound = select_face(reference, "Tray", split, exact_name="F2:floor")
    assert bound.name == survivor["name"]
    split["faces"].append(_face(6, "F2:floor#[F4:other]", 1, -13))
    with pytest.raises(ForgeError) as caught:
        select_face(reference, "Tray", split, exact_name="F2:floor")
    assert caught.value.code == "AMBIGUOUS_FACE"
    after["faces"].append(_face(4, "F2:split_floor", 1, -13))
    names = {id(shell): observe_shell_faces(shell, "Tray", before, after, 2)}
    with pytest.raises(ForgeError) as caught:
        shell_face_name(reference, names)
    assert caught.value.code == "AMBIGUOUS_FACE"


def test_shell_face_provenance_preserves_native_history_boundaries():
    """Given: An observed shell and same-receiver and independent transformations.
    When: Resolve the shell-relative SolidCraft face name.
    Then: Follow the move but reject copied or unqualified rotated ancestry.
    """
    source = Shape3DIR(BoxIR(80, 50, 30))
    shell = ShellIR(source, 2, (Faces.TOP,))
    owner = Shape3DIR(shell)
    observed = {id(shell): {Faces.INNER_BOTTOM: ("F2:floor",)}}
    moved = Shape3DIR(BodyMoveIR(owner, (5, 0, 0)))
    assert shell_face_name(Face(moved, Faces.INNER_BOTTOM), observed) == "F2:floor"
    for geometry in (BodyCopyIR(owner), BodyRotateIR(owner, (0, 0, 90))):
        with pytest.raises(ForgeError) as caught:
            shell_face_name(Face(Shape3DIR(geometry), Faces.INNER_BOTTOM), observed)
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"


def test_shell_lineage_follows_only_the_exact_receiver():
    """Resolve the observed shell without following a Boolean tool.

    Given: One observed shell and an equal but independently authored shell.
    When: Query a Move after a receiver join, a tool join and the equal shell.
    Then: Retain the original shell name only on its receiver history.
    """
    base = Shape3DIR(BoxIR(80, 50, 30))
    shell = ShellIR(base, 2, (Faces.TOP,))
    owner = Shape3DIR(shell)
    observed = {id(shell): {Faces.INNER_BOTTOM: ("F2:floor",)}}
    tool = Shape3DIR(BoxIR(5, 5, 5))
    joined = Shape3DIR(BooleanIR(owner, tool, "join"))
    moved = Shape3DIR(BodyMoveIR(joined, (5, 0, 0)))
    assert shell_face_name(Face(moved, Faces.INNER_BOTTOM), observed) == "F2:floor"

    other = Shape3DIR(ShellIR(base, 2, (Faces.TOP,)))
    assert other == owner and other.geometry is not shell
    for result in (Shape3DIR(BooleanIR(tool, owner, "join")), other):
        with pytest.raises(ForgeError) as caught:
            shell_face_name(Face(result, Faces.INNER_BOTTOM), observed)
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"


def _face(index, name, normal, z):
    return {
        "index": index,
        "name": name,
        "plane_normal": [0, 0, normal],
        "point": [0, 0, z],
        "exact": True,
    }
