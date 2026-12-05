"""Native named sheet rule and flange creation commands."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command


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
