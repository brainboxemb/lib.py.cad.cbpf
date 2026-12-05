"""Validate observed native component membership independently of copy replies."""

from typing import Any

from forge.backend.core.contracts import ComponentResult, OccurrenceResult
from forge.shared.diagnostics import ForgeError


def verify_assembly_ownership(
    snapshot: dict[str, Any],
    components: list[ComponentResult],
    copies: list[OccurrenceResult],
) -> None:
    """Require exact owned bodies, definition IDs and parent occurrence links."""
    entries = snapshot.get("components")
    if not isinstance(entries, list):
        raise _invalid("Missing native component ownership.")
    nodes: dict[int, dict[str, Any]] = {}
    owners: dict[str, list[int]] = {}
    for entry in entries:
        if (
            not isinstance(entry, dict)
            or type(entry.get("id")) is not int
            or entry["id"] in nodes
            or not isinstance(entry.get("bodies"), list)
            or any(not isinstance(body, str) for body in entry["bodies"])
        ):
            raise _invalid("Invalid native component ownership entry.")
        identity = entry["id"]
        nodes[identity] = entry
        for body in entry["bodies"]:
            owners.setdefault(body, []).append(identity)

    definitions = {part.component: {part.occurrence} for part in components}
    all_ids = [part.occurrence for part in components]
    all_ids.extend(copy.occurrence for copy in copies)
    if len(definitions) != len(components) or len(set(all_ids)) != len(all_ids):
        raise _invalid("Duplicate realized component or occurrence identity.")
    children: dict[int, set[int]] = {part.component: set() for part in components}
    for part in components:
        children.setdefault(part.parent, set()).add(part.occurrence)
    for copy in copies:
        if copy.component not in definitions:
            raise _invalid("Linked occurrence has no realized definition.")
        definitions[copy.component].add(copy.occurrence)
        children.setdefault(copy.parent, set()).add(copy.occurrence)

    for part in components:
        node = nodes.get(part.component)
        if (
            node is None
            or node.get("parent") != part.parent
            or sorted(node["bodies"]) != sorted(part.bodies)
            or any(owners[body] != [part.component] for body in part.bodies)
        ):
            raise _invalid(
                f"Native component body membership changed for {part.name!r}.",
                details={
                    "component": part.component,
                    "expected_parent": part.parent,
                    "expected_bodies": list(part.bodies),
                    "observed_parent": None if node is None else node.get("parent"),
                    "observed_bodies": None if node is None else node["bodies"],
                    "observed_body_owners": {
                        body: owners.get(body, []) for body in part.bodies
                    },
                },
            )
        if _occurrence_ids(node, "occurrences") != definitions[part.component]:
            raise _invalid("Native definition occurrence membership changed.")

    for parent, expected in children.items():
        node = nodes.get(parent)
        if node is None:
            raise _invalid("Missing native parent component.")
        observed = _occurrence_ids(node, "children")
        if not expected <= observed or (parent in definitions and expected != observed):
            raise _invalid("Native parent occurrence membership changed.")


def _occurrence_ids(node: dict[str, Any], field: str) -> set[int]:
    entries = node.get(field)
    if not isinstance(entries, list) or any(
        not isinstance(item, dict) or type(item.get("id")) is not int
        for item in entries
    ):
        raise _invalid("Invalid native occurrence membership.")
    identities = {item["id"] for item in entries}
    if len(identities) != len(entries):
        raise _invalid("Duplicate native occurrence membership.")
    return identities


def _invalid(
    message: str, *, details: dict[str, object] | None = None
) -> ForgeError:
    return ForgeError(
        "BACKEND_INVALID_RESPONSE", message, "backend_execution", details=details
    )
