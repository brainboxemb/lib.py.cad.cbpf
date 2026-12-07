"""Realize, inspect and export observed native drawing identities."""

from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from typing import Any

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.ir.drawing import XYZ, DrawingIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class DrawingCommand(Command):
    """One typed native drawing action, independent of the transport."""

    operation: str
    params: dict[str, Any]

    def to_dict(self) -> dict[str, object]:
        """Return the native execute-tool payload."""
        return {"command": self.operation, "params": self.params}


DrawingCall = Callable[[DrawingCommand], dict[str, Any]]


@dataclass(frozen=True)
class NativeDrawing:
    """Observed native drawing and sheet identities, private to the adapter."""

    drawing: str
    sheet: str


def create_native_drawing(
    intent: DrawingIR, component: int, occurrence: int, call: DrawingCall
) -> NativeDrawing:
    """Create one sheet with native occurrence-bound standard views."""
    created = call(
        DrawingCommand(
            "drawing.create",
            {
                "name": intent.name,
                "template": intent.template,
                "first_sheet_name": intent.sheet_name,
                **(
                    {"tangent_edges": "show" if intent.tangent_edges else "hide"}
                    if intent.tangent_edges is not None
                    else {}
                ),
            },
        )
    )
    with _close_drawing(call):
        drawing = _id(created.get("id"))
        sheet = _select(created.get("sheets"), "name", intent.sheet_name)
        source = _select(created.get("sources"), "path", None)
        settings: dict[str, Any] = {
            "sheet": sheet,
            "orientation": "landscape",
            "documents": {"source": source, "component": component},
        }
        if intent.title_block_style is not None:
            settings["title_block"] = intent.title_block_style
        if intent.title_block:
            settings["title_block_overrides"] = dict(intent.title_block)
        call(DrawingCommand("drawing.sheet.set", settings))
        if intent.properties:
            call(
                DrawingCommand(
                    "drawing.properties.set",
                    {
                        "values": dict(intent.properties),
                    },
                )
            )
        if intent.revision is not None:
            call(
                DrawingCommand(
                    "drawing.revision.add",
                    {
                        "set": {
                            key: value
                            for key, value in asdict(intent.revision).items()
                            if value is not None
                        },
                    },
                )
            )
        standard: dict[str, Any] = {
            "sheet": sheet,
            "iso": True,
            "gap_mm": intent.gap_mm,
        }
        if intent.scale is not None:
            standard["scale"] = intent.scale
        observed = call(DrawingCommand("drawing.view.standard", standard))
        views = {
            name: _id(observed.get(key))
            for name, key in (
                ("front", "view"),
                ("top", "top"),
                ("right", "right"),
                ("iso", "iso"),
            )
        }
        if len(set(views.values())) != 4:
            raise _invalid("Standard views do not have distinct IDs.")
        for name in ("front", "iso"):
            call(
                DrawingCommand(
                    "drawing.view.edit",
                    {
                        "view": views[name],
                        "set": {"source": {"occurrences": [[occurrence]]}},
                    },
                )
            )
        for name, view in intent.views:
            changes: dict[str, Any] = {}
            if view.at is not None:
                changes["place"] = {"at": list(view.at)}
            if view.scale is not None:
                changes["scale"] = view.scale
            if view.visual_style is not None:
                changes["visual_style"] = view.visual_style
            if view.tangent_edges is not None:
                changes["tangent_edges"] = "show" if view.tangent_edges else "hide"
            if name in ("top", "right") and (
                view.scale is not None or view.visual_style is not None
            ):
                changes["linked"] = False
            if changes:
                call(
                    DrawingCommand(
                        "drawing.view.edit",
                        {
                            "view": views[name],
                            "set": changes,
                        },
                    )
                )
        for view_id in views.values():
            view_result = call(
                DrawingCommand("drawing.view.inspect", {"view": view_id})
            )
            bodies = view_result.get("bodies")
            if not isinstance(bodies, list):
                raise _invalid("Missing drawing view body observation.")
            drawn = [body for body in bodies if body.get("drawn")]
            if not drawn or any(
                not body.get("path") or body["path"][0] != occurrence for body in drawn
            ):
                raise _invalid("Drawing view contains a different occurrence.")
        for dimension in intent.dimensions:
            kind: dict[str, Any]
            if dimension.kind in ("linear", "faces"):
                kind = {
                    dimension.kind: {
                        "a": _pick(dimension.a, occurrence),
                        "b": _pick(dimension.b, occurrence),
                        "direction": dimension.direction,
                    }
                }
            else:
                radial: dict[str, Any] = {"edge": _pick(dimension.edge, occurrence)}
                if dimension.diameter is not None:
                    radial["diameter"] = dimension.diameter
                kind = {"radial": radial}
            args: dict[str, Any] = {
                "view": views[dimension.view],
                "kind": kind,
                "decimals": dimension.decimals,
            }
            if dimension.line_through_mm is None:
                args["offset_mm"] = dimension.offset_mm
            else:
                args["line_through_mm"] = list(dimension.line_through_mm)
            if dimension.override_text is not None:
                args["override_text"] = dimension.override_text
            result = call(DrawingCommand("drawing.dimension.add", args))
            dimension_id = _id(result.get("dimension"))
            measured = call(
                DrawingCommand(
                    "drawing.dimension.inspect",
                    {
                        "dimension": dimension_id,
                    },
                )
            )
            allowed = ("ok", "overridden") if dimension.override_text else ("ok",)
            if measured.get("status") not in allowed:
                raise _invalid("Native drawing dimension is not measurable.")
        for note in intent.notes:
            observed_note = call(
                DrawingCommand(
                    "drawing.note.add",
                    {
                        "anchor": {"sheet": sheet},
                        "at": list(note.at),
                        "content": note.content,
                        "cap_mm": note.cap_mm,
                        "align": note.align,
                    },
                )
            )
            _id(observed_note.get("note"))
        result = call(DrawingCommand("drawing.inspect", {}))
        _validate_sheet(result, drawing, sheet)
        return NativeDrawing(drawing, sheet)


def inspect_native_drawing(
    native: NativeDrawing, call: DrawingCall
) -> dict[str, object]:
    """Inspect an existing drawing, closing it before returning."""
    opened = call(DrawingCommand("drawing.open", {"drawing": native.drawing}))
    with _close_drawing(call):
        _validate_sheet(opened, native.drawing, native.sheet)
        return dict(opened)


def export_native_drawing(
    native: NativeDrawing,
    path: str | None,
    format: str,
    call: DrawingCall,
    *,
    write: Callable[[DrawingCommand], bytes] | None = None,
) -> bytes | None:
    """Export the observed native sheet with the same open/close lifecycle.

    A standalone export supplies its authorized path. An embedded export
    supplies a host artifact writer instead, without a guest physical path.
    """
    if (path is None) == (write is None):
        raise ValueError("Supply exactly one drawing export destination.")
    opened = call(DrawingCommand("drawing.open", {"drawing": native.drawing}))
    with _close_drawing(call):
        _validate_sheet(opened, native.drawing, native.sheet)
        params: dict[str, Any] = {"sheet": native.sheet, "format": format}
        if path is not None:
            params["path"] = path
        if format == "png":
            params["dpi"] = 144
        command = DrawingCommand("drawing.export", params)
        if write is not None:
            return write(command)
        call(command)
    return None


@contextmanager
def _close_drawing(call: DrawingCall) -> Iterator[None]:
    try:
        yield
    except BaseException as error:
        try:
            call(DrawingCommand("drawing.close", {}))
        except Exception as cleanup:
            error.add_note(str(cleanup))
        raise
    else:
        call(DrawingCommand("drawing.close", {}))


def _id(value: object) -> str:
    if not isinstance(value, str) or not value:
        raise _invalid("Missing native drawing identity.")
    return value


def _select(rows: object, key: str, value: object) -> str:
    if not isinstance(rows, list):
        raise _invalid("Missing native drawing identity list.")
    matches = [row for row in rows if isinstance(row, dict) and row.get(key) == value]
    if len(matches) != 1:
        raise _invalid("Missing or ambiguous native drawing identity.")
    return _id(matches[0].get("id"))


def _validate_sheet(result: dict[str, Any], drawing: str, sheet: str) -> None:
    if result.get("id") != drawing:
        raise _invalid("Unexpected native drawing identity.")
    sheets = result.get("sheets")
    if _select(sheets, "id", sheet) != sheet:
        raise _invalid("Unexpected native sheet identity.")


def _pick(point: XYZ | None, occurrence: int) -> dict[str, Any]:
    if point is None:
        raise _invalid("Missing dimension pick.")
    return {"point": list(point), "path": [occurrence]}


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
