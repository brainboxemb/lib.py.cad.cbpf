"""Neutral drawing presentation values and final-design occurrence intent."""

from __future__ import annotations

import math
import re
from dataclasses import asdict, dataclass
from typing import TypeAlias

from cbpf.ir.component import ComponentIR, OccurrenceIR
from cbpf.shared.diagnostics import ForgeError

XY: TypeAlias = tuple[float, float]
XYZ: TypeAlias = tuple[float, float, float]
VIEWS = ("front", "top", "right", "iso")
PROPERTIES = (
    "project",
    "part_number",
    "revision",
    "author",
    "organization",
    "description",
    "license",
)


@dataclass(frozen=True, init=False)
class DrawingView:
    """Paper position, scale and display override for one standard view."""

    at: XY | None = None
    scale: str | None = None
    visual_style: str | None = None
    tangent_edges: bool | None = None

    def __init__(
        self,
        at: XY | None = None,
        scale: str | None = None,
        visual_style: str | None = None,
        tangent_edges: bool | None = None,
    ) -> None:
        """Initialize and validate the immutable drawing value."""
        object.__setattr__(self, "at", at)
        object.__setattr__(self, "scale", scale)
        object.__setattr__(self, "visual_style", visual_style)
        object.__setattr__(self, "tangent_edges", tangent_edges)
        self.__post_init__()

    def __post_init__(self) -> None:
        """Validate the production-supported view settings."""
        if self.at is not None:
            object.__setattr__(self, "at", _xy(self.at))
        if self.scale is not None:
            object.__setattr__(self, "scale", _text(self.scale, "view scale"))
        if self.visual_style not in (None, "shaded"):
            raise invalid_drawing("The supported explicit view style is shaded.")
        if self.tangent_edges is not None and type(self.tangent_edges) is not bool:
            raise invalid_drawing("Tangent edges must be a bool or None.")


@dataclass(frozen=True, init=False)
class DrawingNote:
    """Native sheet note positioned in paper millimeters."""

    content: str
    at: XY
    cap_mm: float = 3.5
    align: str = "left"

    def __init__(
        self,
        content: str,
        at: XY,
        cap_mm: float = 3.5,
        align: str = "left",
    ) -> None:
        """Initialize and validate the immutable drawing value."""
        object.__setattr__(self, "content", content)
        object.__setattr__(self, "at", at)
        object.__setattr__(self, "cap_mm", cap_mm)
        object.__setattr__(self, "align", align)
        self.__post_init__()

    def __post_init__(self) -> None:
        """Normalize and validate a note."""
        object.__setattr__(self, "content", _text(self.content, "note content"))
        object.__setattr__(self, "at", _xy(self.at))
        cap = _number(self.cap_mm)
        if not 0.5 <= cap <= 100 or self.align not in ("left", "centre", "right"):
            raise invalid_drawing("Invalid note cap height or alignment.")
        object.__setattr__(self, "cap_mm", cap)


@dataclass(frozen=True, init=False)
class DrawingRevision:
    """One native revision row, optionally hidden on the sheet."""

    revision: str | None = None
    description: str | None = None
    designer: str | None = None
    checker: str | None = None
    date: str | None = None
    hidden: bool = False

    def __init__(
        self,
        revision: str | None = None,
        description: str | None = None,
        designer: str | None = None,
        checker: str | None = None,
        date: str | None = None,
        hidden: bool = False,
    ) -> None:
        """Initialize and validate the immutable drawing value."""
        object.__setattr__(self, "revision", revision)
        object.__setattr__(self, "description", description)
        object.__setattr__(self, "designer", designer)
        object.__setattr__(self, "checker", checker)
        object.__setattr__(self, "date", date)
        object.__setattr__(self, "hidden", hidden)
        self.__post_init__()

    def __post_init__(self) -> None:
        """Require at least one nonempty revision field."""
        fields = ("revision", "description", "designer", "checker", "date")
        for field in fields:
            value = getattr(self, field)
            if value is not None:
                object.__setattr__(self, field, _text(value, field))
        if not any(getattr(self, field) is not None for field in fields):
            raise invalid_drawing("A revision needs at least one text field.")
        if type(self.hidden) is not bool:
            raise invalid_drawing("Revision hidden must be a bool.")


@dataclass(frozen=True, init=False)
class DrawingDimension:
    """Associative native dimension selected by model-space picks."""

    view: str
    kind: str
    a: XYZ | None = None
    b: XYZ | None = None
    edge: XYZ | None = None
    direction: str = "aligned"
    diameter: bool | None = None
    offset_mm: float = 10.0
    override_text: str | None = None
    decimals: int = 2
    line_through_mm: XY | None = None

    def __init__(
        self,
        view: str,
        kind: str,
        a: XYZ | None = None,
        b: XYZ | None = None,
        edge: XYZ | None = None,
        direction: str = "aligned",
        diameter: bool | None = None,
        offset_mm: float = 10.0,
        override_text: str | None = None,
        decimals: int = 2,
        line_through_mm: XY | None = None,
    ) -> None:
        """Initialize and validate the immutable drawing value."""
        object.__setattr__(self, "view", view)
        object.__setattr__(self, "kind", kind)
        object.__setattr__(self, "a", a)
        object.__setattr__(self, "b", b)
        object.__setattr__(self, "edge", edge)
        object.__setattr__(self, "direction", direction)
        object.__setattr__(self, "diameter", diameter)
        object.__setattr__(self, "offset_mm", offset_mm)
        object.__setattr__(self, "override_text", override_text)
        object.__setattr__(self, "decimals", decimals)
        object.__setattr__(self, "line_through_mm", line_through_mm)
        self.__post_init__()

    @staticmethod
    def linear(
        view: str,
        a: XYZ,
        b: XYZ,
        *,
        direction: str = "aligned",
        offset_mm: float = 10,
        override_text: str | None = None,
        decimals: int = 2,
        line_through_mm: XY | None = None,
    ) -> DrawingDimension:
        """Dimension two model points in the selected drawing view."""
        return DrawingDimension(
            view,
            "linear",
            a,
            b,
            direction=direction,
            offset_mm=offset_mm,
            override_text=override_text,
            decimals=decimals,
            line_through_mm=line_through_mm,
        )

    @staticmethod
    def faces(
        view: str,
        a: XYZ,
        b: XYZ,
        *,
        direction: str = "aligned",
        offset_mm: float = 10,
        override_text: str | None = None,
        decimals: int = 2,
        line_through_mm: XY | None = None,
    ) -> DrawingDimension:
        """Dimension two parallel planar faces selected by model picks."""
        return DrawingDimension(
            view,
            "faces",
            a,
            b,
            direction=direction,
            offset_mm=offset_mm,
            override_text=override_text,
            decimals=decimals,
            line_through_mm=line_through_mm,
        )

    @staticmethod
    def radial(
        view: str,
        edge: XYZ,
        *,
        diameter: bool | None = None,
        offset_mm: float = 10,
        override_text: str | None = None,
        decimals: int = 2,
        line_through_mm: XY | None = None,
    ) -> DrawingDimension:
        """Dimension a circular edge seen face-on."""
        return DrawingDimension(
            view,
            "radial",
            edge=edge,
            diameter=diameter,
            offset_mm=offset_mm,
            override_text=override_text,
            decimals=decimals,
            line_through_mm=line_through_mm,
        )

    def __post_init__(self) -> None:
        """Reject invalid dimension kinds, picks and layout options."""
        if self.view not in VIEWS:
            raise invalid_drawing("Unknown dimension view.")
        if self.kind in ("linear", "faces"):
            if self.a is None or self.b is None or self.edge is not None:
                raise invalid_drawing("Linear and face dimensions need two picks.")
            if self.direction not in ("aligned", "horizontal", "vertical"):
                raise invalid_drawing("Unknown dimension direction.")
            if self.diameter is not None:
                raise invalid_drawing("Only radial dimensions support diameter.")
            object.__setattr__(self, "a", _xyz(self.a))
            object.__setattr__(self, "b", _xyz(self.b))
        elif self.kind == "radial":
            if self.edge is None or self.a is not None or self.b is not None:
                raise invalid_drawing("Radial dimensions need one edge pick.")
            if self.diameter is not None and type(self.diameter) is not bool:
                raise invalid_drawing("Diameter must be a bool or None.")
            object.__setattr__(self, "edge", _xyz(self.edge))
        else:
            raise invalid_drawing("Unknown dimension kind.")
        object.__setattr__(self, "offset_mm", _number(self.offset_mm))
        if type(self.decimals) is not int or not 0 <= self.decimals <= 6:
            raise invalid_drawing("Dimension decimals must be 0..6.")
        if self.override_text is not None:
            object.__setattr__(
                self, "override_text", _text(self.override_text, "dimension text")
            )
        if self.line_through_mm is not None:
            object.__setattr__(self, "line_through_mm", _xy(self.line_through_mm))


@dataclass(frozen=True)
class DrawingIR:
    """One final-design drawing targeting an exact root occurrence."""

    target: ComponentIR | OccurrenceIR
    name: str
    template: str = "iso-a4-part"
    sheet_name: str = "Sheet 1"
    scale: str | None = None
    gap_mm: float = 20
    views: tuple[tuple[str, DrawingView], ...] = ()
    properties: tuple[tuple[str, str], ...] = ()
    title_block: tuple[tuple[str, str | None], ...] = ()
    title_block_style: str | None = None
    revision: DrawingRevision | None = None
    notes: tuple[DrawingNote, ...] = ()
    dimensions: tuple[DrawingDimension, ...] = ()
    tangent_edges: bool | None = None

    def __post_init__(self) -> None:
        """Normalize the drawing declaration without native identities."""
        if not isinstance(self.target, (ComponentIR, OccurrenceIR)):
            raise invalid_drawing("A drawing needs an exact component occurrence.")
        for field in ("name", "template", "sheet_name"):
            object.__setattr__(self, field, _text(getattr(self, field), field))
        if not self.artifact_stem:
            raise invalid_drawing("Drawing name has no safe filename.")
        if self.scale is not None:
            object.__setattr__(self, "scale", _text(self.scale, "scale"))
        if self.tangent_edges is not None and type(self.tangent_edges) is not bool:
            raise invalid_drawing("Tangent edges must be a bool or None.")
        gap = _number(self.gap_mm)
        if not 0 <= gap <= 1000:
            raise invalid_drawing("Drawing gap_mm must be 0..1000.")
        object.__setattr__(self, "gap_mm", gap)
        for key, value in self.views:
            if key not in VIEWS or not isinstance(value, DrawingView):
                raise invalid_drawing(
                    "Expected standard view names and DrawingView values."
                )
        _unique(tuple(key for key, _ in self.views))
        properties = tuple((key, _text(value, key)) for key, value in self.properties)
        if any(key not in PROPERTIES for key, _ in properties):
            raise invalid_drawing("Unknown drawing property.")
        _unique(tuple(key for key, _ in properties))
        object.__setattr__(self, "properties", properties)
        cells = tuple(
            (
                _text(key, "title block cell"),
                None if value is None else _text(value, key),
            )
            for key, value in self.title_block
        )
        _unique(tuple(key for key, _ in cells))
        object.__setattr__(self, "title_block", cells)
        if self.title_block_style not in (None, "built-in", "compact", "iso-7200"):
            raise invalid_drawing("Unknown title block style.")
        if self.revision is not None and not isinstance(self.revision, DrawingRevision):
            raise invalid_drawing("Expected a DrawingRevision.")
        if not all(isinstance(note, DrawingNote) for note in self.notes):
            raise invalid_drawing("Expected DrawingNote values.")
        if not all(isinstance(dim, DrawingDimension) for dim in self.dimensions):
            raise invalid_drawing("Expected DrawingDimension values.")

    @property
    def artifact_stem(self) -> str:
        """Return the production-compatible safe artifact basename."""
        return re.sub(r"[^A-Za-z0-9._-]+", "-", self.name).strip("-.")

    def to_dict(self, target_index: int) -> dict[str, object]:
        """Serialize the exact final-root index, not a native occurrence ID."""
        return {
            "target": target_index,
            "name": self.name,
            "template": self.template,
            "sheet_name": self.sheet_name,
            "scale": self.scale,
            "gap_mm": self.gap_mm,
            "views": {
                key: _value_dict(
                    {
                        field: item
                        for field, item in asdict(value).items()
                        if field != "tangent_edges" or item is not None
                    }
                )
                for key, value in self.views
            },
            **(
                {"tangent_edges": self.tangent_edges}
                if self.tangent_edges is not None
                else {}
            ),
            "properties": dict(self.properties),
            "title_block": dict(self.title_block),
            "title_block_style": self.title_block_style,
            "revision": asdict(self.revision) if self.revision is not None else None,
            "notes": [_value_dict(asdict(note)) for note in self.notes],
            "dimensions": [_value_dict(asdict(dim)) for dim in self.dimensions],
        }


def invalid_drawing(message: str) -> ForgeError:
    """Return a consistent authoring diagnostic for invalid drawing intent."""
    return ForgeError("INVALID_DRAWING", message, "model_definition")


def _value_dict(fields: dict[str, object]) -> dict[str, object]:
    return {
        key: list(value) if isinstance(value, tuple) else value
        for key, value in fields.items()
    }


def _text(value: str, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise invalid_drawing(f"{field} must be nonempty text.")
    return value.strip()


def _number(value: float) -> float:
    if type(value) not in (int, float) or not math.isfinite(value):
        raise invalid_drawing("Expected a finite numeric drawing coordinate.")
    return float(value)


def _xy(value: XY) -> XY:
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise invalid_drawing("Expected an XY paper coordinate.")
    return _number(value[0]), _number(value[1])


def _xyz(value: XYZ) -> XYZ:
    if not isinstance(value, (tuple, list)) or len(value) != 3:
        raise invalid_drawing("Expected an XYZ model pick.")
    return _number(value[0]), _number(value[1]), _number(value[2])


def _unique(keys: tuple[str, ...]) -> None:
    if len(set(keys)) != len(keys):
        raise invalid_drawing("Duplicate drawing metadata key.")
