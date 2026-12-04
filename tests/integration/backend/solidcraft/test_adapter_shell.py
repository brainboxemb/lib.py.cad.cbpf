"""Native shell adapter: neutral history, exact offsets and saved edits.

All model input is typed IR. This module owns native geometry and the shell
operation's persisted parameter behavior, not the public Python language.
"""

import math

import pytest

from forge.ir import BoxIR, CylinderIR, ModelIR, ShapeIR, ShellIR
from forge.ir.parameter import ParameterIR
from forge.ir.scalar import LiteralIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Faces


@pytest.mark.parametrize("kind", ["rect", "round"])
@pytest.mark.verifies(
    "VER-SC-SHELL-NATIVE-WALL-EDIT",
    id="TEST-SC-SHELL-NATIVE-WALL-EDIT",
)
def test_adapter_shell_saved_edits(kind, native_case, native_session, native_query):
    """Verify rectangular and round shell geometry across saved edits.

    Given: A 30 mm tall box (80 x 50) or cylinder (diameter 40), wall 2 mm.
    When: The adapter shells both Z ends, saves, reopens and edits height/wall.
    Then: The initial, reopened and edited closed body have the annular volume.
    """
    output, command = native_case(f"shell_{kind}")
    height = ParameterIR("height_mm", LiteralIR(30), "mm")
    wall = ParameterIR("wall_mm", LiteralIR(2), "mm")
    primitive = CylinderIR(40, height) if kind == "round" else BoxIR(80, 50, height)
    source = ShapeIR(primitive, name="Tube")
    model = ModelIR(
        (ShapeIR(ShellIR(source, wall, (Faces.TOP, Faces.BOTTOM)), name="Tube"),)
    )

    with native_session(output, command) as backend:
        backend.execute(model)
        (body,) = backend.measure()
        assert body.closed and body.name == "Tube"
        assert body.volume_mm3 == pytest.approx(_shell_volume(kind, 30, 2))
        backend.save(output / "model.sc")

    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        (body,) = backend.measure()
        assert body.closed and body.name == "Tube"
        assert body.volume_mm3 == pytest.approx(_shell_volume(kind, 30, 2))

        for name, value in (("height_mm", 36), ("wall_mm", 3)):
            response = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == [], name

        (body,) = backend.measure()
        assert body.closed and body.name == "Tube"
        assert body.volume_mm3 == pytest.approx(_shell_volume(kind, 36, 3))
        backend.save(output / "edited.sc")


@pytest.mark.verifies("VER-SC-SHELL-IMPOSSIBLE", id="TEST-SC-SHELL-IMPOSSIBLE")
def test_adapter_shell_impossible_thickness(native_case, native_session):
    """Reject an impossible wall at the adapter boundary.

    Given: An 80 x 50 x 30 mm box and a requested 40 mm inward wall.
    When: The backend executes this neutral shell intent.
    Then: ForgeError is raised without an earlier successful shell command.
    """
    output, command = native_case("shell_impossible")
    source = ShapeIR(BoxIR(80, 50, 30), name="Tray")
    model = ModelIR((ShapeIR(ShellIR(source, 40, (Faces.TOP,)), name="Tray"),))
    with native_session(output, command) as backend:
        with pytest.raises(ForgeError):
            backend.execute(model)
        assert not any(
            item.to_dict()["command"] == "solid.shell"
            for item in backend.last_commands[:-1]
        )


def _shell_volume(kind, height, thickness):
    # Independent material area: outer section minus inward section.
    area = (
        math.pi * (20**2 - (20 - thickness) ** 2)
        if kind == "round"
        else 80 * 50 - (80 - 2 * thickness) * (50 - 2 * thickness)
    )
    return area * height
