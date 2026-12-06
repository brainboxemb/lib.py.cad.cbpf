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
## forge.backend.stub.StubBackend

Simulate supported execution and retain a session-local operation trace.

### `__init__() -> None`

Create an inactive backend without runtime dependencies.

### `open() -> None`

Begin a fresh simulated session once.

### `close() -> None`

Release the session without discarding the trace.

### `execute(model: ModelIR) -> ExecutionResult`

Record a single box and return simulated, session-local identities.

### `measure() -> tuple[BodyMeasurement, ...]`

Reject measurement rather than inventing geometry.

### `save(path: Path) -> None`

Reject native design output.

### `screenshot(view: str, width: int, height: int, grid: bool, axes: bool) -> bytes`

Reject image output.

- `trace: tuple[dict[str, object], ...]`
## forge.forge.Forge

Load model intent and control an optional configured CAD backend.

### `__init__() -> None`

Create a backend-free Forge instance.

### `configure_backend(backend: Backend) -> None`

Select a backend without opening its runtime.

Args:
    backend: Backend implementation to use for subsequent operations.

Raises:
    ForgeError: A backend session is already active.

### `open() -> None`

Start the configured backend once; no backend is also valid.

### `close() -> None`

Close the active backend, if any.

### `load_model(path: Path) -> ModelIR`

Execute a trusted Python file defining a Shape named model.

Args:
    path: Path to the Python model script.

Returns:
    The backend-independent model representation.

Raises:
    ForgeError: The script cannot be loaded or has no valid model.

### `execute(model: ModelIR) -> ExecutionResult`

Execute model intent without implicit output or measurement.

### `measure() -> tuple[BodyMeasurement, ...]`

Measure geometry in the active design.

### `save(path: Path | str) -> None`

Save the active native design to an explicitly chosen path.

### `screenshot(path: Path | str, view: str, width: int, height: int, grid: bool, axes: bool) -> None`

Capture an image with caller-selected settings and destination.

## forge.frontend.shapes.shape.BooleanShape

A Boolean Join of two geometry operands in declaration order.

### `__init__(left: Shape, right: Shape) -> None`

Store the two operands without evaluating geometry.

### `to_ir() -> BooleanIR`

Preserve the operand tree in backend-neutral IR.

## forge.frontend.shapes.shape.Shape

A geometry object that can express its backend-neutral intent.

### `__add__(other: Shape) -> BooleanShape`

Create Boolean Join intent; no backend is executed.

### `__or__(other: Shape) -> BooleanShape`

Alias for Boolean Join (+).

### `move(x: float, y: float, z: float) -> TranslationShape`

Translate this geometry intent by relative XYZ offsets in mm.

Args:
    x: Relative displacement along X.
    y: Relative displacement along Y.
    z: Relative displacement along Z.

Returns:
    A translated shape without modifying the original.

Raises:
    ForgeError: An offset is not a finite number.

### `to_ir() -> ShapeIR`

Return the geometry definition.

## forge.frontend.shapes.shape.TranslationShape

A relative translation of a shape or composite geometry intent.

### `__init__(shape: Shape, x: float, y: float, z: float) -> None`

Store validated translation intent without evaluating geometry.

### `to_ir() -> TranslationIR`

Return the immutable translation and its operand.

## forge.ir.BooleanIR

Ordered binary Boolean intent (Join in this snapshot).

Attributes:
    left: First operand.
    right: Second operand.
    operation: Boolean operation, limited to join in S4.

### `to_dict() -> dict[str, object]`

Return the ordered nested operation for inspection.

### `__init__(left: ShapeIR, right: ShapeIR, operation: Literal['join']) -> None`



- `left: ShapeIR`
- `right: ShapeIR`
- `operation: Literal['join']`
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
## forge.ir.TranslationIR

Translate a geometry operand by finite relative offsets in millimeters.

Attributes:
    shape: Geometry being translated.
    x: Relative X displacement.
    y: Relative Y displacement.
    z: Relative Z displacement.

### `to_dict() -> dict[str, object]`

Return the translation and its nested operand for inspection.

### `__init__(shape: ShapeIR, x: float, y: float, z: float) -> None`



- `shape: ShapeIR`
- `x: float`
- `y: float`
- `z: float`
