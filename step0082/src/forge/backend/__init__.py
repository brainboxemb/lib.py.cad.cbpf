"""Backend execution contracts, independent of concrete CAD runtimes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import TYPE_CHECKING

from forge.ir.model import ModelIR
from forge.ir.pose import Matrix4
from forge.shared.logging import Logger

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
