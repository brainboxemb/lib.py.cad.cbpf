"""Immutable authoring properties for reusable component definitions."""

from dataclasses import dataclass

from cbpf.frontend.parameters.compensation import Compensation
from cbpf.ir.presentation import MaterialIR, rgb_color
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True, init=False)
class ComponentProperties:
    """Group physical material, explicit look and opt-in scalar compensation."""

    material: MaterialIR | None
    appearance: str | None
    compensation: Compensation

    def __init__(
        self,
        *,
        material: MaterialIR | None = None,
        appearance: str | None = None,
        compensation: Compensation | None = None,
    ) -> None:
        """Create an immutable complete property profile.

        Args:
            material: Default physical material, or None.
            appearance: Opaque RGB or the existing Red/Blue factory names.
            compensation: Explicit per-side correction policy; None is identity.
        """
        if material is not None and not isinstance(material, MaterialIR):
            raise ForgeError(
                "INVALID_MATERIAL", "Expected a Material value.", "model_definition"
            )
        if compensation is not None and not isinstance(compensation, Compensation):
            raise ForgeError(
                "INVALID_COMPENSATION",
                "Expected a Compensation policy.",
                "model_definition",
            )
        palette = {"red": "#FF0000", "blue": "#0000FF"}
        color = (
            palette.get(appearance.casefold(), appearance)
            if isinstance(appearance, str)
            else appearance
        )
        object.__setattr__(self, "material", material)
        object.__setattr__(
            self, "appearance", rgb_color(color) if color is not None else None
        )
        object.__setattr__(
            self,
            "compensation",
            Compensation() if compensation is None else compensation,
        )
