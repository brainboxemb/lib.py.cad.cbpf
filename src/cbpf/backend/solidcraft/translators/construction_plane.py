"""Lower reusable plane intent without evaluating symbolic angles."""

from cbpf.backend.solidcraft.commands.construction_plane import ConstructionPlaneCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.shared.geometry.plane import standard_frame


def plane_commands(
    plane: ConstructionPlaneIR, name: str
) -> tuple[ConstructionPlaneCommand, ...]:
    """Use one native operation per nonzero or symbolic owner-axis rotation."""
    x, y, z = (native_scalar(value) for value in plane.origin)
    origin = (x, y, z)
    frame = standard_frame(plane.base)
    base: dict[str, object] | None = {
        "origin": list(origin),
        "x_dir": list(frame.x),
        "y_dir": list(frame.y),
    }
    commands: list[ConstructionPlaneCommand] = []
    axes = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for angles in plane.rotations:
        for axis, angle in zip(axes, angles, strict=True):
            if angle != 0:
                commands.append(
                    ConstructionPlaneCommand(
                        f"{name}_{len(commands) + 1}",
                        base,
                        origin,
                        axis,
                        native_scalar(angle, "deg"),
                    )
                )
                base = None  # Bind only an observed preceding plane.
    if not commands:
        commands.append(ConstructionPlaneCommand(name, base, origin))
    return tuple(commands)
