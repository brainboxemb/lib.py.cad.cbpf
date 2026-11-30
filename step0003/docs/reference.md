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
## forge.Model

A collection of geometry objects defining one model.

### `__init__(objects: Shape) -> None`

Create a model containing at least one geometry object.

Args:
    *objects: Geometry objects in declaration order.

Raises:
    ForgeError: The model has no shapes or contains an invalid object.

### `to_ir() -> ModelIR`

Convert each geometry object through its own IR contract.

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

Execute a trusted Python file defining a Model named model.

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

## forge.ir.BoxIR

Immutable box definition in millimeters.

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