"""Native commands for authoring one sketch."""

from __future__ import annotations

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.ir.construction_plane import ConstructionPlaneIR


@dataclass(frozen=True)
class SketchCreateCommand(Command):
    """Start an explicitly named sketch."""

    name: str
    plane: str | dict[str, object] | ConstructionPlaneIR | int
    frame: str | None = None
    project_edges: bool | None = None

    def to_dict(self) -> dict[str, object]:
        """Return the native sketch creation request."""
        if isinstance(self.plane, ConstructionPlaneIR):
            raise ValueError("Native construction plane has not been bound.")
        params: dict[str, object] = {"name": self.name, "plane": self.plane}
        if self.frame is not None:
            params["frame"] = self.frame
        if self.project_edges is not None:
            params["project_edges"] = self.project_edges
        return {"command": "sketch.create", "params": params}


class SketchEntityCommand(Command):
    """Command that creates a known number of native sketch curves."""

    @property
    def curve_count(self) -> int:
        """Return the number of expected native curves."""
        raise NotImplementedError

    @property
    def semantic_names(self) -> tuple[str, ...]:
        """Return semantic names for the curves this command creates."""
        return ()

    @property
    def continues_boundary(self) -> bool:
        """Whether this command extends the previous authored boundary."""
        return False

    @property
    def insert_before(self) -> str | None:
        """Return the existing semantic segment preceding which to insert."""
        return None

    @property
    def construction_keys(self) -> tuple[str, ...]:
        """Native response fields identifying auxiliary construction curves."""
        return ()

    @property
    def observes_created_curves(self) -> bool:
        """Whether the native command can return additional auxiliary curves."""
        return False

    @property
    def requires_constrained_boundary(self) -> bool:
        """Require observed boundary curves to be fully constrained."""
        return False

    def finishing_constraints(self, result: dict[str, object]) -> tuple[Command, ...]:
        """Return extra SolidCraft constraints needed to preserve authored intent."""
        return ()

    def fixed_points(self, curves: list[str]) -> tuple[str, ...]:
        """Return observed point references that must retain their coordinates."""
        return ()

    def bind_curves(self, bindings: dict[str, str]) -> SketchEntityCommand:
        """Bind observed curve identities, if required."""
        return self


@dataclass(frozen=True)
class SketchTextCommand(SketchEntityCommand):
    """Create editable lettering with dynamically observed native curves."""

    text: str
    height: float | str
    font: str
    at: tuple[float | str, float | str]

    def to_dict(self) -> dict[str, object]:
        """Emit native text intent, not approximated glyph geometry."""
        return {
            "command": "sketch.text",
            "params": {
                "text": self.text,
                "height": self.height,
                "font": self.font,
                "at": list(self.at),
            },
        }


@dataclass(frozen=True)
class SketchRectangleCommand(SketchEntityCommand):
    """Draw a centered rectangle in the active sketch."""

    curve_count = 4
    center: tuple[float | str, float | str]
    corner: tuple[float | str, float | str]

    @property
    def observes_created_curves(self) -> bool:
        """Observe any native rectangle auxiliary curves from the response."""
        return True

    def to_dict(self) -> dict[str, object]:
        """Return native rectangle coordinates."""
        return {
            "command": "sketch.rectangle.center",
            "params": {"center": list(self.center), "corner": list(self.corner)},
        }


@dataclass(frozen=True)
class SketchCircleCommand(SketchEntityCommand):
    """Draw a circle in the active sketch."""

    curve_count = 1
    center: tuple[float | str, float | str]
    diameter: float | str
    connect: bool | None = None

    def to_dict(self) -> dict[str, object]:
        """Return native circle geometry."""
        params: dict[str, object] = {
            "center": list(self.center),
            "diameter": self.diameter,
        }
        if self.connect is not None:
            params["connect"] = self.connect
        return {"command": "sketch.circle.center", "params": params}


@dataclass(frozen=True)
class SketchRoundedRectangleCommand(SketchEntityCommand):
    """Draw four exact line/arc pairs with a construction diagonal."""

    curve_count = 8
    p0: tuple[float | str, float | str]
    p1: tuple[float | str, float | str]
    radius: float | str

    @property
    def construction_keys(self) -> tuple[str, ...]:
        """Identify the native construction diagonal."""
        return ("diagonal",)

    def finishing_constraints(self, result: dict[str, object]) -> tuple[Command, ...]:
        """Constrain the four freedoms left by literal native corner coordinates."""
        if not all(isinstance(value, (int, float)) for value in self.p0 + self.p1):
            return ()
        centre = result.get("centre")
        sides = result.get("sides")
        if (
            not isinstance(centre, str)
            or not isinstance(sides, dict)
            or not all(isinstance(sides.get(key), str) for key in ("bottom", "right"))
        ):
            raise ValueError("Missing native rounded rectangle constraint references.")
        x0, y0 = (float(value) for value in self.p0)
        x1, y1 = (float(value) for value in self.p1)
        length, width = x1 - x0, y1 - y0
        if isinstance(self.radius, str):
            horizontal: float | str = f"({length} mm - 2 * ({self.radius}))"
            vertical: float | str = f"({width} mm - 2 * ({self.radius}))"
        else:
            horizontal = length - 2 * self.radius
            vertical = width - 2 * self.radius
        return (
            SketchFixPointsCommand((centre,)),
            SketchLengthCommand(sides["bottom"], horizontal),
            SketchLengthCommand(sides["right"], vertical),
        )

    def to_dict(self) -> dict[str, object]:
        """Return native rounded rectangle geometry."""
        return {
            "command": "sketch.rectangle.rounded",
            "params": {"p0": list(self.p0), "p1": list(self.p1), "radius": self.radius},
        }


@dataclass(frozen=True)
class SketchEllipseCommand(SketchEntityCommand):
    """Draw one exact ellipse without auxiliary axes."""

    curve_count = 1
    center: tuple[float | str, float | str]
    major: tuple[float | str, float | str]
    minor_radius: float | str

    def to_dict(self) -> dict[str, object]:
        """Return native ellipse geometry."""
        return {
            "command": "sketch.ellipse",
            "params": {
                "center": list(self.center),
                "major": list(self.major),
                "minor_radius": self.minor_radius,
                "axes": False,
            },
        }


@dataclass(frozen=True)
class SketchRegularPolygonCommand(SketchEntityCommand):
    """Draw equal straight sides around a construction support circle."""

    center: tuple[float | str, float | str]
    diameter: float | str
    sides: int
    center_driven: bool = False
    fixed_radius: float | str | None = None

    @property
    def curve_count(self) -> int:
        """Return the number of material boundary edges."""
        return self.sides

    @property
    def construction_keys(self) -> tuple[str, ...]:
        """Identify the native construction support circle."""
        return ("support_circle",)

    def finishing_constraints(self, result: dict[str, object]) -> tuple[Command, ...]:
        """Preserve the horizontal upper flat during parameter edits."""
        if not self.center_driven:
            return ()
        curves = result.get("curves")
        if not isinstance(curves, list) or len(curves) != self.sides:
            raise ValueError("Missing polygon boundary identities.")
        line = curves[-1]
        if not isinstance(line, str):
            raise ValueError("Missing polygon upper flat identity.")
        return (SketchAlignmentCommand("horizontal", line=line),)

    def to_dict(self) -> dict[str, object]:
        """Return polygon geometry measured across flats."""
        params: dict[str, object] = {
            "center": list(self.center),
            "diameter": self.diameter,
            "sides": self.sides,
        }
        command = "sketch.polygon.circumscribed"
        if self.fixed_radius is not None:
            return {
                "command": "sketch.draw.dimensioned",
                "params": {
                    "command": command,
                    "params": params,
                    "dimensions": {"radius": self.fixed_radius},
                },
            }
        return {"command": command, "params": params}


@dataclass(frozen=True)
class SketchStraightSlotCommand(SketchEntityCommand):
    """Draw a native slot with authored measurement and location dimensions."""

    curve_count = 4
    kind: str
    p0: tuple[float | str, float | str]
    p1: tuple[float | str, float | str]
    width: float | str
    dimensions: dict[str, float | str]
    fixed_endpoint: int | None = None

    @property
    def construction_keys(self) -> tuple[str, ...]:
        """Identify the native centerline separately from the boundary."""
        return ("centre_line",)

    @property
    def requires_constrained_boundary(self) -> bool:
        """Direct point placement must constrain the entire slot boundary."""
        return "length" not in self.dimensions

    def finishing_constraints(self, result: dict[str, object]) -> tuple[Command, ...]:
        """Fix the wholly literal point by its observed sketch identity."""
        if self.fixed_endpoint is None:
            return ()
        if self.kind == "center_point" and self.fixed_endpoint == 0:
            point = result.get("middle")
        else:
            curves = result.get("curves")
            if not isinstance(curves, list) or len(curves) != self.curve_count:
                raise ValueError("Missing slot boundary identities.")
            cap = curves[3 if self.fixed_endpoint == 0 else 1]
            point = f"{cap}.center" if isinstance(cap, str) else None
        if not isinstance(point, str):
            raise ValueError("Missing slot fixed point identity.")
        return (SketchFixPointsCommand((point,)),)

    def to_dict(self) -> dict[str, object]:
        """Draw using placed points or explicit length and location dimensions."""
        first, second = (
            ("center", "end") if self.kind == "center_point" else ("p0", "p1")
        )
        return {
            "command": "sketch.draw.dimensioned",
            "params": {
                "command": f"sketch.slot.{self.kind}",
                "params": {
                    first: list(self.p0),
                    second: list(self.p1),
                    "width": self.width,
                    "connect": False,
                },
                "dimensions": self.dimensions,
                "locate": "length" in self.dimensions,
            },
        }


@dataclass(frozen=True)
class SketchCurvedSlotCommand(SketchEntityCommand):
    """Draw and dimension one native curved slot."""

    curve_count = 4
    kind: str
    points: dict[str, list[float]]
    width: float | str
    dimensions: dict[str, float | str]
    sweep: float | None = None

    @property
    def construction_keys(self) -> tuple[str, ...]:
        """Identify the native centre arc separately from the boundary."""
        return ("centre_arc",)

    def to_dict(self) -> dict[str, object]:
        """Use numeric solver seeds and explicit driving dimensions."""
        params: dict[str, object] = {**self.points, "width": self.width}
        if self.sweep is not None:
            params["sweep"] = self.sweep
        return {
            "command": "sketch.draw.dimensioned",
            "params": {
                "command": f"sketch.slot.{self.kind}",
                "params": params,
                "dimensions": self.dimensions,
                "locate": True,
            },
        }


@dataclass(frozen=True)
class SketchAlignmentCommand(Command):
    """Constrain a line or two points horizontally or vertically."""

    mode: str
    line: str | None = None
    points: tuple[str, str] | None = None
    refuse_redundant: bool = False

    def to_dict(self) -> dict[str, object]:
        """Return the native horizontal/vertical constraint."""
        params: dict[str, object] = {"mode": self.mode}
        if self.line is not None:
            params["line"] = self.line
        elif self.points is not None:
            params["points"] = list(self.points)
        else:
            raise ValueError("Expected a line or two point identities.")
        if self.refuse_redundant:
            params["if_redundant"] = "refuse"
        return {"command": "sketch.constraint.horizontal_vertical", "params": params}


@dataclass(frozen=True)
class SketchPairConstraintCommand(Command):
    """Apply one explicitly selected pair relationship."""

    kind: str
    a: str
    b: str

    def to_dict(self) -> dict[str, object]:
        """Return the explicit SolidCraft relationship command."""
        kind = "coincident" if self.kind == "point_on_curve" else self.kind
        return {
            "command": f"sketch.constraint.{kind}",
            "params": {"a": self.a, "b": self.b, "if_redundant": "refuse"},
        }


@dataclass(frozen=True)
class SketchPolylineCommand(SketchEntityCommand):
    """Draw one entire closed contour with ordered semantic names."""

    points: tuple[tuple[float | str, float | str], ...]
    names: tuple[str, ...]
    closed: bool = True
    continuation: bool = False
    preserve_vertices: bool = False
    connect: bool | None = None
    infer: bool | None = None
    start_ref: str | None = None
    end_ref: str | None = None

    @property
    def curve_count(self) -> int:
        """Return the number of expected native boundary curves."""
        return len(self.points) if self.closed else len(self.points) - 1

    @property
    def semantic_names(self) -> tuple[str, ...]:
        """Return ordered authored names."""
        return self.names

    @property
    def continues_boundary(self) -> bool:
        """Whether this is another straight run in the current contour."""
        return self.continuation

    def fixed_points(self, curves: list[str]) -> tuple[str, ...]:
        """Bind literal vertices to actual native line endpoints before fillets."""
        if not self.preserve_vertices:
            return ()
        refs = [f"{curve}.start" for curve in curves]
        if not self.closed:
            refs.append(f"{curves[-1]}.end")
        return tuple(
            ref
            for ref, point in zip(refs, self.points, strict=True)
            if all(isinstance(value, (int, float)) for value in point)
        )

    def to_dict(self) -> dict[str, object]:
        """Return a single native polyline request."""
        points: list[object] = [list(p) for p in self.points]
        if self.start_ref is not None:
            points[0] = self.start_ref
        if self.end_ref is not None:
            points[-1] = self.end_ref
        params: dict[str, object] = {"points": points, "closed": self.closed}
        if self.connect is not None:
            params["connect"] = self.connect
        if self.infer is not None:
            params["infer"] = self.infer
        return {"command": "sketch.line", "params": params}


@dataclass(frozen=True)
class SketchTangentArcCommand(SketchEntityCommand):
    """Native tangent arc bound to the observed preceding line."""

    curve_count = 1
    preceding: str
    end: tuple[float, float]
    name: str
    curve: str | None = None

    @property
    def semantic_names(self) -> tuple[str, ...]:
        """Return the authored tangent arc name."""
        return (self.name,)

    @property
    def continues_boundary(self) -> bool:
        """Extend the observed open boundary."""
        return True

    def bind_curves(self, bindings: dict[str, str]) -> SketchTangentArcCommand:
        """Resolve the actual native line identity."""
        return replace(self, curve=bindings[self.preceding])

    def to_dict(self) -> dict[str, object]:
        """Serialize the native tangent arc with its observed endpoint."""
        if self.curve is None:
            raise ValueError("Tangent arc requires the observed preceding line.")
        return {
            "command": "sketch.arc.tangent",
            "params": {
                "start": f"{self.curve}.end",
                "curve": self.curve,
                "end": list(self.end),
            },
        }


@dataclass(frozen=True)
class SketchArcCommand(SketchEntityCommand):
    """Draw one exact native circular three-point arc."""

    curve_count = 1
    start: tuple[float | str, float | str]
    end: tuple[float | str, float | str]
    through: tuple[float | str, float | str]
    name: str
    continuation: bool = False
    connect: bool = True
    start_ref: str | None = None
    end_ref: str | None = None

    @property
    def semantic_names(self) -> tuple[str, ...]:
        """Return the authored arc name."""
        return (self.name,)

    @property
    def continues_boundary(self) -> bool:
        """Whether the arc follows an existing contour run."""
        return self.continuation

    def to_dict(self) -> dict[str, object]:
        """Return the exact native arc request."""
        return {
            "command": "sketch.arc.three_point",
            "params": {
                "start": self.start_ref or list(self.start),
                "end": self.end_ref or list(self.end),
                "through": list(self.through),
                "connect": self.connect,
            },
        }


@dataclass(frozen=True)
class SketchFilletCommand(SketchEntityCommand):
    """Round one theoretical corner between observed adjacent curves."""

    curve_count = 1
    incoming: str
    outgoing: str
    name: str
    radius: float | str
    a: str | None = None
    b: str | None = None

    @property
    def semantic_names(self) -> tuple[str, ...]:
        """Return the generated arc's semantic name."""
        return (self.name,)

    @property
    def continues_boundary(self) -> bool:
        """Extend the existing contour rather than create a separate one."""
        return True

    @property
    def insert_before(self) -> str:
        """Insert the new arc immediately before the outgoing segment."""
        return self.outgoing

    def bind_curves(self, bindings: dict[str, str]) -> SketchFilletCommand:
        """Bind both adjacent segments from actual native responses."""
        return replace(self, a=bindings[self.incoming], b=bindings[self.outgoing])

    def to_dict(self) -> dict[str, object]:
        """Return one native independent-radius fillet request."""
        if self.a is None or self.b is None:
            raise ValueError("Fillet requires observed native curves.")
        return {
            "command": "sketch.fillet",
            "params": {"a": self.a, "b": self.b, "radius": self.radius},
        }


@dataclass(frozen=True)
class SketchFixPointsCommand(Command):
    """Hold authored literal vertices before constructing dependent fillets."""

    points: tuple[str, ...]

    def to_dict(self) -> dict[str, object]:
        """Emit native point constraints on observed endpoint references."""
        return {
            "command": "sketch.constraint.fix",
            "params": {"entities": list(self.points), "fixed": True},
        }


@dataclass(frozen=True)
class SketchLengthCommand(Command):
    """Dimension a native straight segment without rescaling its sketch."""

    curve: str
    length: float | str

    def to_dict(self) -> dict[str, object]:
        """Return one driving length constraint."""
        return {
            "command": "sketch.dimension",
            "params": {
                "entities": [self.curve],
                "type": "length",
                "value": self.length,
                "scale_sketch": False,
            },
        }


@dataclass(frozen=True)
class SketchDimensionCommand(Command):
    """Apply one explicit driving dimension to an observed curve."""

    curve: str
    kind: str
    value: float | str

    def to_dict(self) -> dict[str, object]:
        """Do not scale the sketch or demote a redundant driving dimension."""
        return {
            "command": "sketch.dimension",
            "params": {
                "entities": [self.curve],
                "type": self.kind,
                "value": self.value,
                "scale_sketch": False,
            },
        }


@dataclass(frozen=True)
class SketchPointCoordinateCommand(Command):
    """Apply one explicit local coordinate relative to the sketch origin."""

    point: str
    axis: str
    value: float | str

    def to_dict(self) -> dict[str, object]:
        """Use an explicit axis and exact point alias without scaling."""
        if self.axis not in ("x", "y"):
            raise ValueError("Expected local X or Y coordinate axis.")
        return {
            "command": "sketch.dimension",
            "params": {
                "entities": ["origin", self.point],
                "type": "horizontal" if self.axis == "x" else "vertical",
                "value": self.value,
                "scale_sketch": False,
            },
        }


@dataclass(frozen=True)
class SketchProjectCommand(Command):
    """Project one exact earlier sketch curve as linked construction geometry."""

    sketch: int
    curve: str
    kind: str

    def to_dict(self) -> dict[str, object]:
        """Do not rely on the session's link or construction preferences."""
        return {
            "command": "sketch.project",
            "params": {
                "refs": [{"sketch": self.sketch, "curve": self.curve}],
                "projection_link": True,
                "construction": True,
                "strict_occurrence_references": True,
            },
        }


@dataclass(frozen=True)
class SketchFinishCommand(Command):
    """Finish the active sketch without making a solid."""

    def to_dict(self) -> dict[str, object]:
        """Return the native finish request."""
        return {"command": "sketch.finish", "params": {}}
