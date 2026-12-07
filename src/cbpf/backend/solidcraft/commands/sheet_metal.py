"""Native sheet rules, creation and receiver-preserving continuation commands."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.shared.geometry import Edges


@dataclass(frozen=True)
class SheetRuleCommand(Command):
    """Create one explicit named rule before the sheet references it."""

    name: str
    thickness: float | str
    bend_radius: float | str
    k_factor: float | str
    expected: tuple[float, float, float]

    def to_dict(self) -> dict[str, object]:
        """Serialize associative native rule fields, not numeric expectations."""
        return {
            "command": "sheet.manage_rules",
            "params": {
                "name": self.name,
                "thickness": self.thickness,
                "bend_radius": self.bend_radius,
                "k_factor": self.k_factor,
                "active": True,
            },
        }


@dataclass(frozen=True)
class SheetFlangeCommand(Command):
    """Create one native sheet base from its exact completed sketch."""

    rule: str
    body_name: str | None = None
    sketch: int | None = None
    distance: float | str | None = None
    flip: bool = False
    reverse: bool = False
    curves: tuple[str, ...] = ()

    def bind_sketch(
        self, identity: int, curves: tuple[str, ...] = ()
    ) -> "SheetFlangeCommand":
        """Bind the independently observed completed native sketch."""
        if type(identity) is not int or identity < 0:
            raise ValueError("Invalid native sheet sketch identity.")
        if (self.distance is None) != (not curves) or len(set(curves)) != len(curves):
            raise ValueError("Invalid observed contour curve identities.")
        return replace(self, sketch=identity, curves=curves)

    def to_dict(self) -> dict[str, object]:
        """Return the native flange request with no active-rule fallback."""
        if self.sketch is None:
            raise ValueError("Native sheet sketch has not been bound.")
        params: dict[str, object] = {
            "type": "base" if self.distance is None else "contour",
            "sketch": self.sketch,
            "rule": self.rule,
        }
        if self.distance is not None:
            if not self.curves:
                raise ValueError("Contour flange requires observed curves.")
            params["curves"] = list(self.curves)
            params["distance"] = self.distance
            if self.flip:
                params["flip"] = True
            if self.reverse:
                params["reverse"] = True
        if self.body_name is not None:
            params["body_name"] = self.body_name
        return {"command": "sheet.flange", "params": params}


@dataclass(frozen=True)
class SheetFoldCommand(Command):
    """Fold an observed sheet along fixed points or one observed sketch curve."""

    angle: float | str
    position: str
    flip: bool
    fixed: tuple[float, ...] | None = None
    points: tuple[tuple[float, ...], ...] | None = None
    body: str | None = None
    sketch: int | None = None
    curve: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "SheetFoldCommand":
        """Bind exactly one live sheet receiver."""
        if target is None or tool is not None:
            raise ValueError("Expected one fold target.")
        return replace(self, body=target)

    def bind_sketch(self, sketch: int, curve: str) -> "SheetFoldCommand":
        """Bind the actual completed sketch and its one straight curve."""
        if (
            self.points is not None
            or type(sketch) is not int
            or sketch < 0
            or not isinstance(curve, str)
            or not curve
        ):
            raise ValueError("Invalid observed fold line.")
        return replace(self, sketch=sketch, curve=curve)

    def to_dict(self) -> dict[str, object]:
        """Emit native fold; never infer a body or curve name."""
        if self.body is None:
            raise ValueError("Missing fold target.")
        params: dict[str, object] = {
            "body": self.body,
            "angle": self.angle,
            "position": self.position,
            "flip": self.flip,
        }
        if self.points is not None:
            params["points"] = [list(point) for point in self.points]
        else:
            if self.sketch is None or self.curve is None:
                raise ValueError("Missing observed fold line.")
            params.update(sketch=self.sketch, curve=self.curve)
        if self.fixed is not None:
            params["fixed"] = list(self.fixed)
        return {"command": "sheet.fold", "params": params}


@dataclass(frozen=True)
class SheetEdgeFlangeCommand(Command):
    """Add edge flanges without creating or changing the sheet rule."""

    edges: tuple[tuple[float, float, float], ...] | Edges
    height: float | str
    angle: float | str
    height_from: str | None = None
    position: str | None = None
    flip: bool = False
    body: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "SheetEdgeFlangeCommand":
        """Bind exactly the observed sheet body."""
        if target is None or tool is not None:
            raise ValueError("Expected one edge flange target.")
        return replace(self, body=target)

    def to_dict(self) -> dict[str, object]:
        """Keep omitted native defaults omitted."""
        if self.body is None:
            raise ValueError("Missing edge flange target.")
        if isinstance(self.edges, Edges):
            raise ValueError("Native sheet edge selection has not been bound.")
        params: dict[str, object] = {
            "type": "edge",
            "edges": [list(point) for point in self.edges],
            "height": self.height,
            "angle": self.angle,
            "body": self.body,
        }
        if self.height_from is not None:
            params["height_from"] = self.height_from
        if self.position is not None:
            params["position"] = self.position
        if self.flip:
            params["flip"] = True
        return {"command": "sheet.flange", "params": params}


@dataclass(frozen=True)
class SheetHemCommand(Command):
    """Fold back edges of an exact observed sheet."""

    edges: tuple[tuple[float, float, float], ...] | Edges
    length: float | str
    gap: float | str | None = None
    flip: bool = False
    body: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "SheetHemCommand":
        """Bind exactly one live sheet receiver."""
        if target is None or tool is not None:
            raise ValueError("Expected one hem target.")
        return replace(self, body=target)

    def to_dict(self) -> dict[str, object]:
        """Emit native hem and preserve omitted defaults."""
        if self.body is None:
            raise ValueError("Missing hem target.")
        if isinstance(self.edges, Edges):
            raise ValueError("Native sheet edge selection has not been bound.")
        params: dict[str, object] = {
            "body": self.body,
            "edges": [list(point) for point in self.edges],
            "length": self.length,
        }
        if self.gap is not None:
            params["gap"] = self.gap
        if self.flip:
            params["flip"] = True
        return {"command": "sheet.hem", "params": params}


@dataclass(frozen=True)
class SheetPathFlangeCommand(Command):
    """Apply a path flange to observed sheet and sketch identities."""

    edge: tuple[float, float, float]
    radius: float | str | None = None
    body: str | None = None
    sketch: int | None = None
    curves: tuple[str, ...] = ()

    def bind(self, target: str | None, tool: str | None) -> "SheetPathFlangeCommand":
        """Bind exactly one live sheet receiver."""
        if target is None or tool is not None:
            raise ValueError("Expected one path flange target.")
        return replace(self, body=target)

    def bind_sketch(
        self, sketch: int, curves: tuple[str, ...]
    ) -> "SheetPathFlangeCommand":
        """Bind only the actual completed sketch and its unique curves."""
        if (
            type(sketch) is not int
            or sketch < 0
            or not 1 <= len(curves) <= 64
            or any(not isinstance(curve, str) or not curve for curve in curves)
            or len(set(curves)) != len(curves)
        ):
            raise ValueError("Invalid observed path flange curves.")
        return replace(self, sketch=sketch, curves=curves)

    def to_dict(self) -> dict[str, object]:
        """Emit native path flange with no predicted sketch or curve IDs."""
        if self.body is None or self.sketch is None or not self.curves:
            raise ValueError("Missing path flange target or observed path.")
        params: dict[str, object] = {
            "body": self.body,
            "edge": list(self.edge),
            "sketch": self.sketch,
            "curves": list(self.curves),
        }
        if self.radius is not None:
            params["radius"] = self.radius
        return {"command": "sheet.path_flange", "params": params}


@dataclass(frozen=True)
class SheetPerforateCommand(Command):
    """Annotate manufacturing perforations without cutting the solid."""

    diameter: float | str
    pitch: float | str
    expected: tuple[float, float, float]
    margin: float | str | None = None
    pattern: str = "staggered"
    body: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "SheetPerforateCommand":
        """Bind exactly one live sheet receiver."""
        if target is None or tool is not None:
            raise ValueError("Expected one perforation target.")
        return replace(self, body=target)

    def to_dict(self) -> dict[str, object]:
        """Preserve production's native default annotate mode."""
        if self.body is None:
            raise ValueError("Missing perforation target.")
        params: dict[str, object] = {
            "body": self.body,
            "diameter": self.diameter,
            "pitch": self.pitch,
        }
        if self.margin is not None:
            params["margin"] = self.margin
        if self.pattern != "staggered":
            params["pattern"] = self.pattern
        return {"command": "sheet.perforate", "params": params}
