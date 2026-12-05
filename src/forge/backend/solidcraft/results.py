"""Pure SolidCraft native response contracts; no session or ledger state."""

from collections.abc import Set
from typing import Any

from forge.shared.diagnostics import ForgeError


def result_bodies(
    response: dict[str, Any],
    target: str | None,
    tool: str | None,
    live: Set[str],
    move: bool,
    *,
    dependent: str | None = None,
) -> tuple[str, ...]:
    """Validate observed body lists and preserve the existing effect contract."""
    created = response.get("created_bodies")
    changed = response.get("changed_bodies")
    removed = response.get("removed_bodies")
    bodies = response.get("bodies")
    if (
        not isinstance(created, list)
        or not isinstance(changed, list)
        or not isinstance(removed, list)
        or not isinstance(bodies, list)
        or not all(
            all(isinstance(name, str) and name for name in names)
            and len(set(names)) == len(names)
            for names in (created, changed, removed, bodies)
        )
    ):
        raise _invalid("Missing body identity lists.")
    if target is None:
        if len(created) != 1 or changed or removed:
            raise _invalid("Expected exactly one new body.")
        result = tuple(created)
    else:
        allowed = {target} if tool is None else {target, tool}
        changed_allowed = {target}
        if dependent is not None:
            if (
                dependent == target
                or dependent not in live
                or tool is not None
                or move
                or removed != [target]
                or created
            ):
                raise _invalid("Invalid dependent mirror removal.")
            changed_allowed.add(dependent)
        if (
            not set(changed) <= changed_allowed
            or not set(removed) <= allowed
            or (tool is not None and tool not in removed)
            or set(changed).intersection(removed)
        ):
            raise _invalid(
                "Operation did not consume only its tool and update its target."
            )
        retained = () if target in removed else (target,)
        result = (*retained, *created)
        if move and (created or target in removed):
            raise _invalid("Move must preserve body identity.")
    if (
        set(created).intersection(live)
        or not set(result) <= set(bodies)
        or set(removed).intersection(bodies)
        or not (live - set(removed)) <= set(bodies)
    ):
        raise _invalid("Inconsistent observed body identities.")
    return result


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
