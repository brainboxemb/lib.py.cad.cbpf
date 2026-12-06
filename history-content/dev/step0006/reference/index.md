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
## forge.backend.solidcraft.Connector

Transport only; no model, command or protocol interpretation.

### `open() -> None`

Open the transport.

### `send(line: str) -> None`

Send one serialized message.

### `receive() -> str`

Receive one serialized message or raise a transport error.

### `close() -> None`

Release transport resources.

## forge.backend.solidcraft.SolidCraftBackend

Own a persistent native session and its supported operations.

### `__init__(command: tuple[str, ...], workspace: Path | None, connector: Connector | None) -> None`

Configure the executable and native filesystem permission boundary.

### `open() -> None`

Start a new native design session if not already active.

### `close() -> None`

Release the session without saving or changing the design.

### `execute(model: ModelIR) -> ExecutionResult`

Translate and execute geometry; return actual native identities.

### `measure() -> tuple[BodyMeasurement, ...]`

Query actual geometry without altering the active design.

### `save(path: Path) -> None`

Save the native design only when explicitly requested.

### `screenshot(view: str, width: int, height: int, grid: bool, axes: bool) -> bytes`

Request a PNG using the supplied options; do not write files.

- `trace: tuple[dict[str, Any], ...]`
- `stderr: str`
- `last_commands: tuple[Command, ...]`
## forge.backend.solidcraft.SolidCraftConnector

Own the native subprocess, stdio and bounded response wait.

### `__init__(command: tuple[str, ...], workspace: Path, timeout: float) -> None`

Configure native process startup and response timeout.

### `open() -> None`

Start the native process.

### `send(line: str) -> None`

Send one line to the active native process.

### `receive() -> str`

Read a response within the configured timeout.

### `close() -> None`

Close stdin and stop the process within a bounded interval.

## forge.backend.solidcraft.StubConnector

Replay independently authored request/response exchanges exactly.

### `__init__(exchanges: list[dict[str, Any]]) -> None`

Copy the expected wire messages without inspecting CAD intent.

### `open() -> None`

Start a fresh scripted session.

### `send(line: str) -> None`

Check the serialized request against the next fixture.

### `receive() -> str`

Return the next scripted response line.

### `close() -> None`

Release the session and reject incomplete fixture consumption.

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

## forge.frontend.shapes.shape.Shape

A geometry object with shared placement and composition operations.

### `__init__(intent: ShapeIR) -> None`

Own one immutable backend-neutral shape definition.

### `__add__(other: Shape) -> Shape`

Create a composite Shape by Boolean union.

### `__or__(other: Shape) -> Shape`

Alias for Boolean union (+).

### `__sub__(other: Shape) -> Shape`

Subtract the right shape from the left shape.

### `__and__(other: Shape) -> Shape`

Keep the geometry shared by both shapes.

### `move(x: float, y: float, z: float) -> Shape`

Return a new Shape at a relative XYZ displacement in mm.

Args:
    x: Relative displacement along X.
    y: Relative displacement along Y.
    z: Relative displacement along Z.

Returns:
    A translated shape without modifying the original.

### `to_ir() -> ShapeIR`

Return the immutable intent; no second tree is built.

## forge.ir.BooleanIR

Composite geometry with an ordered target and tool Shape.

### `to_dict() -> dict[str, object]`

Preserve the authored dependency tree.

### `__init__(left: ShapeIR, right: ShapeIR, operation: Literal['join', 'cut', 'intersect']) -> None`



- `left: ShapeIR`
- `right: ShapeIR`
- `operation: Literal['join', 'cut', 'intersect']`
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
## forge.ir.ShapeIR

One primitive or composite geometry with local XYZ position.

### `translated(x: float, y: float, z: float) -> ShapeIR`

Return the same geometry at a relative displacement.

### `to_dict() -> dict[str, object]`

Return inspectable geometry and local placement.

### `__init__(geometry: BoxIR | BooleanIR, position: tuple[float, float, float]) -> None`



- `geometry: BoxIR | BooleanIR`
- `position: tuple[float, float, float]`
