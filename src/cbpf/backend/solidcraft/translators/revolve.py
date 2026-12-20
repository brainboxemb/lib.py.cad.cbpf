"""Translate neutral native revolve intent without a planar kernel."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.backend.solidcraft.commands.revolve import RevolveCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.section_feature import SectionFeaturePlan
from cbpf.ir.revolve import RevolveIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class RevolvePlan(SectionFeaturePlan):
    """One exact sketch dependency and one native revolve."""

    sketch: SketchIR
    command: RevolveCommand

    def sketch_dependencies(self) -> tuple[SketchIR, ...]:
        """Return the original revolution profile."""
        return (self.sketch,)

    def named_source_index(self) -> int:
        """The qualified revolution retains one named profile source."""
        return 0

    def command_for(self, operation: str, name: str | None) -> RevolveCommand:
        """Retain the native command fields and requested material operation."""
        return replace(self.command, operation=operation, body_name=name)

    def validate_command(self, command: Command) -> None:
        """Keep the original invalid command diagnostic before native effects."""
        if not isinstance(command, RevolveCommand):
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Expected a revolve command.",
                "backend_execution",
            )

    def bind_sketches(
        self, command: Command, identities: tuple[int, ...]
    ) -> RevolveCommand:
        """Bind the exact observed profile."""
        self.validate_command(command)
        assert isinstance(command, RevolveCommand)
        if len(identities) != 1:
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Expected one revolve profile.",
                "backend_execution",
            )
        return command.bind_sketch(identities[0])


def translate_revolve(intent: RevolveIR) -> RevolvePlan:
    """Retain owner-local axis expressions and native angle units."""
    return RevolvePlan(
        intent.source,
        RevolveCommand(
            tuple(native_scalar(value) for value in intent.axis.origin),
            intent.axis.direction,
            native_scalar(intent.angle, "deg"),
            intent.sym,
        ),
    )
