"""Backend-neutral named scalar declarations."""

from dataclasses import dataclass

from forge.ir.scalar import ScalarIR
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class ParameterIR(ScalarIR):
    """A named declaration with an optional authored unit intent.

    None means infer the unit at the geometry use site; an empty string
    means explicitly unitless. Dependencies remain typed expression nodes.
    """

    name: str
    expression: ScalarIR
    unit: str | None = None

    def __post_init__(self) -> None:
        """Reject invalid public names and unsupported unit declarations."""
        if not self.name.isidentifier() or self.name.startswith("_"):
            raise ForgeError("INVALID_PARAMETER_NAME", self.name, "model_definition")
        if self.unit not in (None, "", "mm", "cm", "m", "in", "ft", "deg", "rad"):
            raise ForgeError(
                "INVALID_PARAMETER_UNIT", str(self.unit), "model_definition"
            )

    def evaluate(self) -> float:
        """Evaluate the declaration in its authored numeric convention."""
        return self.expression.evaluate()

    def to_dict(self) -> dict[str, object]:
        """Return a structured declaration and its expression."""
        return {
            "type": "parameter",
            "name": self.name,
            "unit": self.unit,
            "expression": self.expression.to_dict(),
        }
