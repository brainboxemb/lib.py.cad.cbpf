"""Lower neutral ordered loft sections to one native command plan."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.backend.solidcraft.commands.loft import LoftCommand
from cbpf.backend.solidcraft.translators.section_feature import SectionFeaturePlan
from cbpf.ir.loft import LoftIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class LoftPlan(SectionFeaturePlan):
    """Two ordered sketch dependencies and one native solid command."""

    sections: tuple[SketchIR, SketchIR]
    command: LoftCommand

    def sketch_dependencies(self) -> tuple[SketchIR, ...]:
        """Return both original loft sections in authored order."""
        return self.sections

    def command_for(self, operation: str, name: str | None) -> LoftCommand:
        """Retain the native command fields and requested material operation."""
        return replace(self.command, operation=operation, body_name=name)

    def validate_command(self, command: Command) -> None:
        """Keep the original invalid command diagnostic before native effects."""
        if not isinstance(command, LoftCommand):
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Expected a loft command.",
                "backend_execution",
            )

    def bind_sketches(
        self, command: Command, identities: tuple[int, ...]
    ) -> LoftCommand:
        """Bind the exact observed ordered sections."""
        self.validate_command(command)
        assert isinstance(command, LoftCommand)
        if len(identities) != 2:
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Expected two loft sections.",
                "backend_execution",
            )
        return command.bind_sections((identities[0], identities[1]))


def translate_loft(intent: LoftIR) -> LoftPlan:
    """Preserve both immutable sections without sampling geometry."""
    return LoftPlan(intent.sections, LoftCommand())
