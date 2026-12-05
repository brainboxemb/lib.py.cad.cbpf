"""Public construction of immutable, geometry-independent material values."""

from forge.ir.presentation import MaterialIR


def Material(
    name: str, *, density_g_cm3: float, color: str | None = None
) -> MaterialIR:
    """Create a reusable physical material definition.

    Args:
        name: Design-owned material name.
        density_g_cm3: Positive density in grams per cubic centimeter.
        color: Optional opaque RGB default look.

    Returns:
        An immutable neutral material value, not a CAD parameter.
    """
    return MaterialIR(name, density_g_cm3, color)
