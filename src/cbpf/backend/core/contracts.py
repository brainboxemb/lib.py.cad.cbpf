"""Backend execution contracts, independent of concrete CAD runtimes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import TypeAlias
from typing import TYPE_CHECKING

from cbpf.ir.model import ModelIR
from cbpf.ir.pose import Matrix4
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.logging import Logger

if TYPE_CHECKING:
    from pathlib import Path


@dataclass(frozen=True)
class BodyMeasurement:
    """Measured geometry in millimeters, separate from model intent."""

    name: str
    closed: bool
    volume_mm3: float
    minimum: tuple[float, float, float]
    maximum: tuple[float, float, float]


@dataclass(frozen=True)
class ComponentResult:
    """Observed native definition and occurrence identity with owned bodies."""

    component: int
    occurrence: int
    name: str
    bodies: tuple[str, ...]
    grounded: bool
    parent: int = 0
    occurrence_name: str | None = None


@dataclass(frozen=True)
class OccurrenceResult:
    """Observed identity of a linked placement."""

    component: int
    occurrence: int
    source: int
    parent: int = 0
    name: str | None = None


@dataclass(frozen=True)
class PlacementResult:
    """Observed captured occurrence pose in row-major convention."""

    occurrence: int
    transform: Matrix4


@dataclass(frozen=True)
class ExecutionResult:
    """Execution identity and body references from the named backend."""

    execution_id: str
    backend: str  # Identifies real or simulated execution.
    created_bodies: tuple[str, ...]
    simulated: bool = False
    created_sketches: tuple[int | str, ...] = ()
    created_features: tuple[int | str, ...] = ()
    created_components: tuple[ComponentResult, ...] = ()
    created_occurrences: tuple[OccurrenceResult, ...] = ()
    placements: tuple[PlacementResult, ...] = ()


@dataclass(frozen=True)
class DrawingResult:
    """Session-owned drawing handle without native transport identifiers."""

    execution_id: str
    name: str
    artifact_stem: str


ExportSource: TypeAlias = ExecutionResult | DrawingResult


class Backend(ABC):
    """Provide independent operations on an active CAD session."""

    def configure_logging(self, logger: Logger) -> None:
        """Accept an optional execution logger without changing model intent."""

    def write_session_evidence(self, directory: Path) -> None:
        """Persist backend-owned evidence when logging is enabled."""

    @abstractmethod
    def open(self) -> None:
        """Open a new CAD session."""

    @abstractmethod
    def close(self) -> None:
        """Release the CAD session."""

    @abstractmethod
    def execute(self, model: ModelIR) -> ExecutionResult:
        """Execute model intent without implicit queries or file output."""

    def create_drawings(
        self, model: ModelIR, *, name: str | None = None
    ) -> tuple[DrawingResult, ...]:
        """Realize explicitly selected drawing declarations."""
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION", "Drawing creation.", "backend_execution"
        )

    def inspect_drawing(self, drawing: DrawingResult) -> dict[str, object]:
        """Read the actual native drawing state."""
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION", "Drawing inspection.", "backend_execution"
        )

    def export(self, source: ExportSource, path: Path) -> None:
        """Synchronously export an observed result to the specified file."""
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION", "Result export.", "backend_execution"
        )

    @abstractmethod
    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Measure the bodies currently present in the active design."""

    @abstractmethod
    def save(self, path: Path) -> None:
        """Save the active native design to the requested path."""

    @abstractmethod
    def screenshot(
        self, *, view: str, width: int, height: int, grid: bool, axes: bool
    ) -> bytes:
        """Capture a PNG using the supplied caller options."""
