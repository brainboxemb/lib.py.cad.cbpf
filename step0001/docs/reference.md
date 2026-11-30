# API reference

## forge.Box

A rectangular solid intent, centered in XY with its base at Z=0.

Dimensions are in millimeters. Construction does not execute geometry.

### `__init__(length: float, width: float, height: float) -> None`

Create a box intent.

Args:
    length: Positive dimension along X.
    width: Positive dimension along Y.
    height: Positive dimension along Z.

Raises:
    TypeError: A dimension is not an int or float, or is a bool.
    ValueError: A dimension is not finite and strictly positive.

### `to_ir() -> BoxIR`

Return the immutable backend-independent box definition.

## forge.engine.ForgeEngine

Load CAD model files independently of any backend.

### `load_model(path: Path) -> BoxIR`

Execute a trusted Python file defining a single Box named model.

Args:
    path: Path to the Python model script.

Returns:
    The backend-independent IR of the model.

Raises:
    ValueError: The file does not define a model.
    TypeError: The model is not a Box.
    OSError: The file cannot be read.

## forge.ir.BoxIR

Immutable box definition in millimeters.

Attributes:
    length: Positive X dimension.
    width: Positive Y dimension.
    height: Positive Z dimension.

### `__init__(length: float, width: float, height: float) -> None`



- `length: float`
- `width: float`
- `height: float`