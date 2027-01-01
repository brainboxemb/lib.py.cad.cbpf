"""Translate independent section and guide roles to SolidCraft."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.backend.solidcraft.commands.profile_path import ProfilePathCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.section_feature import SectionFeaturePlan
from cbpf.ir.profile_path import CoilIR, PipeIR, SweepIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class ProfilePathPlan(SectionFeaturePlan):
    """Keep guide curves separate from the closed section."""

    feature: SweepIR | PipeIR | CoilIR

    def sketch_dependencies(self) -> tuple[SketchIR, ...]:
        """Return only actual closed profiles."""
        f = self.feature
        return () if isinstance(f, PipeIR) or f.source is None else (f.source,)

    def guide(self) -> SketchIR | None:
        """Return the open path when required."""
        return None if isinstance(self.feature, CoilIR) else self.feature.path

    @property
    def kind(self) -> str:
        """Identify the operation without evaluating any parameters."""
        if isinstance(self.feature, SweepIR):
            return "sweep"
        return "pipe" if isinstance(self.feature, PipeIR) else "coil"

    def command_for(self, operation: str, name: str | None) -> ProfilePathCommand:
        """Translate the authored quantities without deriving the third."""
        f = self.feature
        params: dict[str, object] = {"operation": operation}
        if name is not None:
            params["body_name"] = name
        if isinstance(f, SweepIR):
            params["scale"] = native_scalar(f.scale, "")
        elif isinstance(f, PipeIR):
            params["diameter"] = native_scalar(f.d)
            if f.wall is not None:
                params["wall"] = native_scalar(f.wall)
        else:
            for key, value in (
                ("diameter", f.d),
                ("section_size", f.section_d),
                ("height", f.height),
                ("pitch", f.pitch),
            ):
                if value is not None:
                    params[key] = native_scalar(value)
            if f.turns is not None:
                params["revolutions"] = native_scalar(f.turns, "")
        return ProfilePathCommand(self.kind, params)

    def validate_command(self, command: Command) -> None:
        """Reject a mismatched feature before creating sketches."""
        if not isinstance(command, ProfilePathCommand) or command.kind != self.kind:
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Expected a matching section command.",
                "backend_execution",
            )

    def bind_sketches(
        self, command: Command, identities: tuple[int, ...]
    ) -> ProfilePathCommand:
        """Use one observed profile or the built-in section."""
        self.validate_command(command)
        assert isinstance(command, ProfilePathCommand)
        if len(identities) != len(self.sketch_dependencies()):
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Unexpected profile count.",
                "backend_execution",
            )
        return (
            replace(command, params={**command.params, "sketch": identities[0]})
            if identities
            else command
        )
