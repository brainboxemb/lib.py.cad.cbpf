---
title: "Developer Reference"
---

# API reference

## forge.Box

A rectangular solid intent, centered at the origin in X, Y and Z.

Dimensions are in millimeters. Construction does not execute geometry.

### `__init__(length: float, width: float, height: float) -> None`

Create a box intent.

Args:
    length: Positive dimension along X.
    width: Positive dimension along Y.
    height: Positive dimension along Z.

Raises:
    ForgeError: A dimension is not a finite positive number.

### `to_ir() -> BoxIR`

Return the immutable backend-independent box definition.

## forge.ForgeError

A failure with a stable code and optional model source location.

### `__init__(code: str, message: str, phase: str, details: dict[str, object] | None) -> None`

Initialize an actionable diagnostic.

Args:
    code: Stable machine-readable error code.
    message: Human-readable explanation.
    phase: Phase where the failure occurred.
    details: Additional structured context.

### `locate(path: Path, line: int | None, column: int | None) -> None`

Attach a known source location without overwriting existing context.

### `to_dict() -> dict[str, object]`

Return the diagnostic for structured consumers.

### `render() -> str`

Return a concise human-readable diagnostic.

- `location: dict[str, object] | None`
## forge.forge.Forge

Load CAD model files independently of concrete geometry or backend.

### `load_model(path: Path) -> ModelIR`

Execute a trusted Python file defining a Shape named model.

Args:
    path: Path to the Python model script.

Returns:
    The backend-independent model representation.

Raises:
    ForgeError: The script cannot be loaded or has no valid model.

## forge.ir.BoxIR

Immutable box centered on the XYZ origin, in millimeters.

Attributes:
    length: Positive X dimension.
    width: Positive Y dimension.
    height: Positive Z dimension.

### `to_dict() -> dict[str, object]`

Return the box inspection representation.

### `__init__(length: float, width: float, height: float) -> None`



- `length: float`
- `width: float`
- `height: float`
## forge.ir.ModelIR

Ordered immutable collection of model geometry.

Attributes:
    objects: Geometry definitions in declaration order.

### `to_dict() -> dict[str, object]`

Return inspection data without concrete geometry dispatch.

### `__init__(objects: tuple[ShapeIR, ...]) -> None`



- `objects: tuple[ShapeIR, ...]`
