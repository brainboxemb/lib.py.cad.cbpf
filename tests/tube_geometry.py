"""Independent hollow-section volume oracle used by native integration."""

import math


def tube_volume(case, width, depth, wall, height):
    """Compute wall volume from dimensions, not backend or Forge output."""
    if case == "tube_rect":
        return (width * depth - (width - 2 * wall) * (depth - 2 * wall)) * height
    # Independent Simpson quadrature of the ellipse circumference. Its inward
    # parallel area follows A - P*t + pi*t^2 below the min curvature radius.
    a, b = width / 2, depth / 2
    count = 4096
    step = (math.pi / 2) / count
    values = [
        math.hypot(a * math.sin(i * step), b * math.cos(i * step))
        for i in range(count + 1)
    ]
    perimeter = (
        4
        * step
        / 3
        * (values[0] + values[-1] + 4 * sum(values[1:-1:2]) + 2 * sum(values[2:-1:2]))
    )
    return (perimeter * wall - math.pi * wall**2) * height
