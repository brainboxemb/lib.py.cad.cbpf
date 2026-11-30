"""Backend execution contracts, independent of concrete CAD runtimes."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

from forge.ir.model import ModelIR


@dataclass(frozen=True)
class BodyMeasurement:
    """Measured geometry in millimeters, separate from model intent."""

    name: str
    closed: bool
    volume_mm3: float
    minimum: tuple[float, float, float]
    maximum: tuple[float, float, float]


@dataclass(frozen=True)
class ExecutionResult:
    """Observed backend result and locations of generated artifacts."""

    execution_id: str
    backend: str
    bodies: tuple[BodyMeasurement, ...]
    design: Path
    preview: Path


class Backend(ABC):
    """Execute neutral model intent and return actual measured geometry."""

    @abstractmethod
    def execute(self, model: ModelIR, output: Path) -> ExecutionResult:
        """Execute a model and store the resulting evidence in output."""
