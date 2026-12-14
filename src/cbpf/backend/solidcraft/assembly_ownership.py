"""Validate observed native component membership independently of copy replies."""

from typing import Any

from cbpf.backend.core.contracts import (
    ComponentResult,
    OccurrencePatternResult,
    OccurrenceResult,
)
from cbpf.shared.diagnostics import ForgeError


def verify_assembly_ownership(
    snapshot: dict[str, Any],
    components: list[ComponentResult],
    copies: list[OccurrenceResult],
    patterns: tuple[OccurrencePatternResult, ...] = (),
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
    all_ids.extend(
        identity for pattern in patterns for identity in pattern.generated_occurrences
    )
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

    for pattern in patterns:
        if (
            pattern.component not in definitions
            or pattern.source not in definitions[pattern.component]
        ):
            raise _invalid("Occurrence pattern has no realized source definition.")
        if pattern.source not in children.get(pattern.parent, set()):
            raise _invalid("Occurrence pattern has no realized source parent.")
        definitions[pattern.component].update(pattern.generated_occurrences)
        children.setdefault(pattern.parent, set()).update(pattern.generated_occurrences)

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
        if not expected <= observed or (
            (parent in definitions or patterns) and expected != observed
        ):
            raise _invalid("Native parent occurrence membership changed.")


def validate_occurrence_pattern_transition(
    before: dict[str, Any],
    after: dict[str, Any],
    reply: dict[str, Any],
    *,
    component: int,
    source: int,
    count: int,
) -> OccurrencePatternResult:
    """Require a managed feature and exact root occurrence addition delta."""
    feature = reply.get("feature")
    added = reply.get("occurrences")
    if (
        type(feature) is not int
        or feature < 0
        or reply.get("warning")
        or reply.get("warnings")
        or not isinstance(added, list)
        or any(type(identity) is not int or identity <= 0 for identity in added)
        or len(added) != count - 1
        or len(set(added)) != len(added)
    ):
        raise _invalid("Invalid managed occurrence pattern result.")
    original, observed = _pattern_nodes(before), _pattern_nodes(after)
    if (
        original.keys() != observed.keys()
        or 0 not in original
        or component not in original
    ):
        raise _invalid("Occurrence pattern changed the component definitions.")
    if component == 0 or original[component].get("parent") != 0:
        raise _invalid("Occurrence pattern source is not a root definition.")
    generated = set(added)
    original_ids: set[int] = set()
    for identity, node in original.items():
        current = observed[identity]
        if (
            node.get("parent") != current.get("parent")
            or node["bodies"] != current["bodies"]
        ):
            raise _invalid("Occurrence pattern changed definition ownership.")
        for field in ("children", "occurrences"):
            if identity == 0 and field == "occurrences":
                continue
            previous = _occurrence_records(node, field)
            following = _occurrence_records(current, field)
            expected = (
                generated
                if (
                    (identity == 0 and field == "children")
                    or (identity == component and field == "occurrences")
                )
                else set()
            )
            if (
                previous.keys() & expected
                or following.keys() != previous.keys() | expected
                or any(following[key] != value for key, value in previous.items())
            ):
                raise _invalid(
                    "Occurrence pattern changed retained occurrence records."
                )
            if field == "occurrences":
                if original_ids & previous.keys():
                    raise _invalid("Duplicate source occurrence identity.")
                original_ids.update(previous)
    if (
        original_ids & generated
        or source not in _occurrence_records(original[component], "occurrences")
        or source not in _occurrence_records(original[0], "children")
    ):
        raise _invalid("Invalid occurrence pattern source or generated identity.")
    return OccurrencePatternResult(feature, component, source, 0, tuple(added))


def _pattern_nodes(snapshot: dict[str, Any]) -> dict[int, dict[str, Any]]:
    entries = snapshot.get("components")
    if not isinstance(entries, list):
        raise _invalid("Missing component pattern ownership snapshot.")
    nodes: dict[int, dict[str, Any]] = {}
    for entry in entries:
        if (
            not isinstance(entry, dict)
            or type(entry.get("id")) is not int
            or entry["id"] in nodes
            or not isinstance(entry.get("bodies"), list)
            or any(not isinstance(body, str) for body in entry["bodies"])
            or len(set(entry["bodies"])) != len(entry["bodies"])
        ):
            raise _invalid("Invalid component pattern ownership snapshot.")
        nodes[entry["id"]] = entry
    return nodes


def _occurrence_records(node: dict[str, Any], field: str) -> dict[int, dict[str, Any]]:
    identities = _occurrence_ids(node, field)
    entries = node[field]
    return {entry["id"]: entry for entry in entries if entry["id"] in identities}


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


def _invalid(message: str, *, details: dict[str, object] | None = None) -> ForgeError:
    return ForgeError(
        "BACKEND_INVALID_RESPONSE", message, "backend_execution", details=details
    )
