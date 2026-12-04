"""Backend-only lowering of symbolic shell thickness and native face binding."""

from forge.backend.solidcraft.commands.shell import ShellCommand
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.ir import BoxIR, ModelIR, ShapeIR, ShellIR
from forge.ir.parameter import ParameterIR
from forge.ir.scalar import LiteralIR
from forge.shared.geometry import Faces


def test_shell_binds_symbolic_thickness():
    """Preserve native wall expression when binding selected face identities.

    Given: Neutral ShellIR with a named wall parameter and two cardinal openings.
    When: The adapter translates and binds the actual body and face names.
    Then: The native command uses the parameter name instead of its literal value.
    """
    wall = ParameterIR("wall_mm", LiteralIR(2), "mm")
    source = ShapeIR(BoxIR(80, 50, 30), name="Tray")
    model = ModelIR(
        (ShapeIR(ShellIR(source, wall, (Faces.TOP, Faces.BOTTOM)), name="Tray"),)
    )

    command = ShapeTranslator().translate(model)[-1].command

    assert isinstance(command, ShellCommand)
    bound = command.bind("Tray", None).bind_faces(("top", "bottom"))
    assert bound.to_dict()["params"]["thickness"] == "wall_mm"
