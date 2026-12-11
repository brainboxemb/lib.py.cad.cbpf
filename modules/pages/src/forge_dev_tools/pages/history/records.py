"""Validate and append history records independently of page projection."""

import re

from forge_dev_tools.archive import INVESTIGATIONS, PARKED_STEPS

_SHA = re.compile(r"[0-9a-f]{40}")
_STEP = re.compile(r"step[0-9]{4}")


def investigation_row(step: str) -> str:
    """Describe archived research without asserting software qualification."""
    status = INVESTIGATIONS[step].status.capitalize()
    return f"{status} closure | Not qualified | — | — | —"


def append_record(
    records: dict[str, dict[str, str]],
    record: dict[str, str],
    *,
    contiguous: bool = False,
) -> dict[str, dict[str, str]]:
    """Append an immutable overview row, or accept an identical retry."""
    step = record["step"]
    if (
        set(record) != {"step", "snapshot", "source", "evidence", "row"}
        or not _STEP.fullmatch(step)
        or step in PARKED_STEPS
        or not all(
            _SHA.fullmatch(record[key]) for key in ("snapshot", "source", "evidence")
        )
        or not record["row"]
        or "\n" in record["row"]
    ):
        raise ValueError("Invalid history record")
    if step in INVESTIGATIONS and (
        record["source"] != INVESTIGATIONS[step].source
        or record["row"] != investigation_row(step)
    ):
        raise ValueError("Investigation history must not claim qualification")
    if step in records:
        if records[step] != record:
            raise ValueError(f"Existing history identity differs: {step}")
        return records
    if records and step <= max(records):
        raise ValueError("History update must append a new accepted step")
    if contiguous and records:
        number = int(max(records)[4:]) + 1
        while f"step{number:04d}" in PARKED_STEPS:
            number += 1
        if step != f"step{number:04d}":
            raise ValueError("Development history has a missing accepted step")
    return {**records, step: dict(record)}


def fill_records(
    records: dict[str, dict[str, str]], additions: list[dict[str, str]]
) -> dict[str, dict[str, str]]:
    """Fill stable history gaps without changing any published record."""
    updated = dict(records)
    for record in additions:
        append_record({}, record)
        step = record["step"]
        if step in updated and updated[step] != record:
            raise ValueError(f"Existing history identity differs: {step}")
        updated[step] = dict(record)
    return records if updated == records else updated
