"""Index the existing static history once, without re-reading snapshot tags."""

import json
import re
from html.parser import HTMLParser
from pathlib import Path

from forge_dev_tools.archive import PARKED_STEPS
from forge_dev_tools.pages.content.markdown import table_cell
from forge_dev_tools.pages.history_publish import (
    _INDEX,
    _OVERVIEW,
    _blob,
    _tree_entry,
    _tree_id,
    _write_blob,
)
from forge_dev_tools.pages.publish import (
    _replace_lane_entries,
    _split_history,
    _tree_entries,
    _write_tree,
)

_STEP = re.compile(rb"step[0-9]{4}")
_HEADER = ["Step", "Scope", "Qualification", "Passed", "Failed/errors", "Skipped"]


class _Tables(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: list[list[list[str]]] = []
        self.table: list[list[str]] | None = None
        self.row: list[str] | None = None
        self.cell: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "table":
            if self.table is not None:
                raise ValueError("Nested tables in history overview")
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in {"th", "td"} and self.row is not None:
            self.cell = []

    def handle_data(self, data: str) -> None:
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag in {"th", "td"} and self.cell is not None and self.row is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.row is not None and self.table is not None:
            self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            self.tables.append(self.table)
            self.table = None


def overview_rows(html: str) -> dict[str, str]:
    """Recover displayed rows from the exact published history overview."""
    parser = _Tables()
    parser.feed(html)
    parser.close()
    tables = [table for table in parser.tables if table and table[0] == _HEADER]
    if len(tables) != 1:
        raise ValueError("Expected one canonical historical overview table")
    rows: dict[str, str] = {}
    seen: set[str] = set()
    for row in tables[0][1:]:
        if len(row) != 6 or not _STEP.fullmatch(row[0].encode()):
            raise ValueError("Invalid historical overview row")
        step = row[0]
        if step in seen:
            raise ValueError(f"Duplicate historical overview row: {step}")
        seen.add(step)
        if step in PARKED_STEPS:
            if row[1:] != ["—", "Parked (not accepted)", "—", "—", "—"]:
                raise ValueError("Invalid parked history row")
            continue
        rows[step] = " | ".join(table_cell(value) for value in row[1:])
    return rows


def bootstrap_index(repo: Path, parent: str, lane: str) -> str:
    """Compose an index-only migration; all existing HTML remains unchanged."""
    if lane not in {"main", "dev"}:
        raise ValueError("Invalid history lane")
    previous = _tree_entries(repo, parent)
    current, history = _split_history(repo, parent, previous, lane)
    old = _tree_entries(repo, _tree_id(history[b"history"]))
    aliases = _tree_entries(repo, _tree_id(history[b"steps"]))
    if _INDEX in old:
        # Bootstrap is an explicitly one-time operation, never a rewrite.
        return _write_tree(repo, previous)
    if _OVERVIEW not in old or _OVERVIEW not in aliases:
        raise ValueError("Missing historical overview or compatibility redirect")
    rows = overview_rows(_blob(repo, old[_OVERVIEW]).decode("utf-8"))
    steps = {name.decode() for name in old if _STEP.fullmatch(name)}
    redirects = {name.decode() for name in aliases if _STEP.fullmatch(name)}
    if steps != set(rows) or steps != redirects:
        raise ValueError("Historical overview and published trees disagree")
    records = {
        step: {
            "step": step,
            "row": row,
            "legacy": True,
            "history_tree": _tree_id(old[step.encode()]),
            "redirect_tree": _tree_id(aliases[step.encode()]),
        }
        for step, row in rows.items()
    }
    old[_INDEX] = _write_blob(
        repo, _INDEX, (json.dumps(records, sort_keys=True) + "\n").encode()
    )
    history[b"history"] = _tree_entry(b"history", _write_tree(repo, old))
    combined = _write_tree(repo, {**current, **history})
    return _write_tree(repo, _replace_lane_entries(repo, previous, combined, lane))
