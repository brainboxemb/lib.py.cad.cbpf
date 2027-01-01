"""Pure SolidCraft native response contracts; no session or ledger state."""

import math
from collections.abc import Set
from dataclasses import dataclass, replace
from typing import Any

from cbpf.backend.solidcraft.commands import Command, MoveCommand
from cbpf.backend.solidcraft.commands.align import AlignCommand
from cbpf.backend.solidcraft.commands.cone import ConeCommand
from cbpf.backend.solidcraft.commands.cylinder import CylinderCommand
from cbpf.backend.solidcraft.commands.draft import DraftCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.hole import HoleCommand
from cbpf.backend.solidcraft.commands.loft import LoftCommand
from cbpf.backend.solidcraft.commands.mirror import (
    FeatureMirrorCommand,
    MirrorCommand,
    RemoveCommand,
)
from cbpf.backend.solidcraft.commands.naming import CopyBodyCommand, RenameBodyCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.commands.plastic import PlasticCommand
from cbpf.backend.solidcraft.commands.revolve import RevolveCommand
from cbpf.backend.solidcraft.commands.rotate import RotateCommand
from cbpf.backend.solidcraft.commands.scale import ScaleCommand
from cbpf.backend.solidcraft.commands.sheet_metal import (
    SheetEdgeFlangeCommand,
    SheetFlangeCommand,
    SheetFoldCommand,
    SheetHemCommand,
    SheetPathFlangeCommand,
    SheetPerforateCommand,
    SheetRuleCommand,
)
from cbpf.backend.solidcraft.commands.shell import ShellCommand
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Keep


@dataclass(frozen=True)
class BodyResponse:
    """Immutable standard native body lists; document scope is not owner scope."""

    bodies: tuple[str, ...]
    created: tuple[str, ...]
    changed: tuple[str, ...]
    removed: tuple[str, ...]

    def changes_only(self, *bodies: str | None) -> bool:
        """Check exact ordered changes without creating or removing bodies."""
        return self.changed == bodies and not self.created and not self.removed


@dataclass(frozen=True)
class ValidatedTransition:
    """Proposed local result, pending any required native owner observation."""

    identities: tuple[str, ...]
    consumed: tuple[str, ...]
    feature: int | None
    owner_check: str | None


@dataclass(frozen=True)
class CompletedBodyObservation:
    """Independent document reads surrounding one SolidCraft operation."""

    components: dict[str, Any]
    histories: dict[str, Any]
    measurements: dict[str, Any]


def reconcile_completed_rebuilds(
    response: dict[str, Any],
    before: CompletedBodyObservation,
    after: CompletedBodyObservation,
    *,
    owner: int,
    live: Set[str],
    completed: Set[str],
    target: str | None,
) -> dict[str, Any]:
    """Remove only proven false change reports for completed foreign bodies.

    SolidCraft 0.77 can rebuild an identical earlier body when adding a
    feature. Its command reply compares body records across evaluations,
    while model.body_features attributes effects within one evaluation.
    Require unchanged history, measured geometry and component placement
    before accepting a corrected response. Keep the original reply intact.
    """
    observed = normalize_response(response)
    foreign = set(observed.changed) & completed
    if not foreign:
        return response
    prior = live | completed
    created = set(observed.created)
    local_changes = set(observed.changed) - foreign
    if (
        observed.removed
        or created & prior
        or set(observed.bodies) != prior | created
        or (target is None and (len(created) != 1 or local_changes))
        or (
            target is not None
            and (target not in live or created or local_changes != {target})
        )
    ):
        raise _invalid("Invalid local effects during completed body rebuild.")
    old_owners = observe_fixed_owner(before.components, owner, live, completed)
    new_owners = observe_fixed_owner(after.components, owner, live | created, completed)
    if old_owners[owner] & completed:
        raise _invalid("Completed body belongs to the active component.")
    expected = dict(old_owners)
    expected[owner] |= created
    if new_owners != expected or _component_poses(before.components) != (
        _component_poses(after.components)
    ):
        raise _invalid("Completed body ownership or placement changed.")

    old_history = _rebuild_histories(before.histories, prior)
    new_history = _rebuild_histories(after.histories, prior | created)
    feature = feature_identity(response, "Missing rebuild operation feature.")
    affected = created if target is None else {target}
    if (
        any(feature in ids for ids in old_history.values())
        or any(old_history[name] != new_history[name] for name in prior - affected)
        or any(feature not in new_history[name] for name in affected)
    ):
        raise _invalid("Completed or unrelated body feature history changed.")

    old_measured = _rebuild_measurements(before.measurements)
    new_measured = _rebuild_measurements(after.measurements)
    # This compatibility path is limited to bodies with unambiguous measured
    # identities. Extra occurrence names are also compared, never discarded.
    if (
        not prior <= old_measured.keys()
        or new_measured.keys() != old_measured.keys() | created
        or any(
            old_measured[name] != new_measured[name]
            for name in old_measured.keys() - affected
        )
    ):
        raise _invalid("Completed or unrelated body geometry changed.")
    return {
        **response,
        "changed_bodies": [name for name in observed.changed if name not in foreign],
    }


def requires_owner_observation(command: Command) -> bool:
    """Identify bound operations requiring complete before/after ownership."""
    return (
        (isinstance(command, ExtrudeCommand) and bool(command.targets))
        or isinstance(command, (SplitCommand, ScaleCommand))
        or (isinstance(command, MoveCommand) and command.retained_split)
    )


def validate_transition(
    command: Command,
    response: dict[str, Any],
    *,
    target: str | None,
    tool: str | None,
    live: Set[str],
    completed: Set[str],
    expected_name: str | None,
    native_owner: int | None,
    dependent: str | None = None,
    named_feature: bool = False,
    join_required: bool = False,
    sheet_history: bool = False,
    expected_new_bodies: int = 1,
    fixed_owner_before: dict[int, frozenset[str]] | None = None,
    fixed_owner_after: dict[str, Any] | None = None,
) -> ValidatedTransition:
    """Validate native body/feature effects without queries or ledger mutation."""
    if requires_owner_observation(command):
        incompatible_scope = (
            tool is not None
            or expected_name is not None
            or dependent is not None
            or named_feature
            or join_required
            or sheet_history
            or expected_new_bodies != 1
        )
        transition = None
        if isinstance(command, ExtrudeCommand):
            if target is not None or incompatible_scope:
                raise _invalid("Invalid fixed participant cut scope.")
            transition = _fixed_participant_cut(command, response, live, completed)
            if fixed_owner_before is None or fixed_owner_after is None:
                raise _invalid("Missing fixed participant ownership observations.")
            owner_error = "Invalid fixed participant component owner."
        else:
            assert isinstance(command, (SplitCommand, ScaleCommand, MoveCommand))
            if isinstance(command, SplitCommand):
                scope_error = "Invalid material partition scope."
                owner_error = "Invalid partition component owner."
            elif isinstance(command, ScaleCommand):
                scope_error = "Invalid scale material scope."
                owner_error = "Invalid scale component owner."
            else:
                scope_error = "Invalid retained Split Move scope."
                owner_error = "Invalid retained Split Move component owner."
            if (
                target is None
                or command.body_name != target
                or incompatible_scope
                or fixed_owner_before is None
                or fixed_owner_after is None
            ):
                raise _invalid(scope_error)
        if native_owner is not None and (
            type(native_owner) is not int or native_owner <= 0
        ):
            raise _invalid(owner_error)
        if transition is None:
            assert target is not None
            if isinstance(command, SplitCommand):
                transition = _split_transition(response, target, live, completed)
            else:
                assert isinstance(command, (ScaleCommand, MoveCommand))
                transition = _managed_transform_transition(
                    command, response, target, live, completed
                )
        _verify_fixed_owner_transition(
            0 if native_owner is None else native_owner,
            live,
            completed,
            transition,
            fixed_owner_before,
            fixed_owner_after,
        )
        return transition
    if fixed_owner_before is not None or fixed_owner_after is not None:
        raise _invalid("Unexpected fixed participant ownership observations.")
    if isinstance(command, PatternCommand) and command.complete_set:
        if target is not None or tool is not None or native_owner is not None:
            raise _invalid("Invalid complete-set pattern scope.")
        return _complete_set_repeat(command, response, live, completed)
    if expected_new_bodies != 1 and (
        expected_new_bodies < 1
        or not isinstance(command, ExtrudeCommand)
        or command.operation != "new"
        or target is not None
        or tool is not None
    ):
        raise _invalid("Multiple new bodies require an independent extrusion.")
    observed: BodyResponse | None = None
    identities: tuple[str, ...]
    if isinstance(command, RenameBodyCommand):
        if (
            response.get("body") != target
            or response.get("name") != command.name
            or (command.name in live and command.name != target)
            or command.name in completed
        ):
            raise _invalid("Invalid body rename identity.")
        identities = (command.name,)
    elif command.preserves_target_result:
        observed = normalize_response(response)
        identities = _body_result(observed, None, None, live, False)
        if isinstance(command, CopyBodyCommand) and (
            command.name is not None
            and identities != (command.name,)
            and native_owner is None
        ):
            raise _invalid("Native copy did not preserve requested name.")
    else:
        observed = normalize_response(response)
        identities = _body_result(
            observed,
            target,
            tool,
            live,
            isinstance(command, (AlignCommand, MoveCommand, RotateCommand)),
            dependent=dependent,
            expected_new_bodies=expected_new_bodies,
        )

    feature: int | None = None
    if sheet_history and (
        isinstance(command, HoleCommand)
        or (
            isinstance(command, (CylinderCommand, ExtrudeCommand))
            and command.operation == "cut"
        )
    ):
        if (
            observed is None
            or target is None
            or tool is not None
            or identities != (target,)
            or not observed.changes_only(target)
        ):
            raise _invalid("Physical sheet cut must change only its exact receiver.")
        feature_identity(response, "Missing native sheet cut feature identity.")
    if isinstance(command, AlignCommand):
        assert observed is not None
        if identities != (target,) or not observed.changes_only(target):
            raise _invalid("Alignment must preserve both live bodies.")
        feature = feature_identity(
            response, "Missing native alignment feature identity."
        )
    if isinstance(command, HoleCommand):
        assert observed is not None
        if identities != (target,) or observed.changed != (target,):
            raise _invalid("Hole must retain exactly one target body.")
        identity = feature_identity(response, "Missing native hole feature identity.")
        if not named_feature:
            feature = identity
    if isinstance(command, DraftCommand):
        assert observed is not None
        if (
            target is None
            or tool is not None
            or command.body != target
            or identities != (target,)
            or not observed.changes_only(target)
        ):
            raise _invalid("Draft must change only its exact receiver.")
        feature = feature_identity(response, "Missing Draft feature identity.")
    if isinstance(command, (EdgeModifierCommand, PlasticCommand, ShellCommand)):
        assert observed is not None
        if identities != (target,) or observed.changed != (target,):
            raise _invalid("Modifier must retain exactly one target body.")
        feature = feature_identity(
            response, "Missing native modifier feature identity."
        )
    if isinstance(command, SheetFlangeCommand):
        if target is not None or tool is not None or len(identities) != 1:
            raise _invalid("Sheet creation must create one independent body.")
        feature = feature_identity(response, "Missing native sheet feature identity.")
    if isinstance(
        command,
        (
            SheetFoldCommand,
            SheetEdgeFlangeCommand,
            SheetHemCommand,
            SheetPathFlangeCommand,
        ),
    ):
        assert observed is not None
        if (
            target is None
            or tool is not None
            or identities != (target,)
            or not observed.changes_only(target)
        ):
            raise _invalid("Sheet continuation must change only its exact receiver.")
        feature = feature_identity(response, "Missing native sheet feature identity.")
    if isinstance(command, SheetPerforateCommand):
        assert observed is not None
        if (
            target is None
            or command.body != target
            or target not in live
            or tool is not None
            or identities != (target,)
            or not observed.changes_only()
            or set(observed.bodies) != live | completed
        ):
            raise _invalid("Perforation must preserve the exact body inventory.")
        feature = feature_identity(response, "Missing native sheet feature identity.")
    if isinstance(command, FeatureMirrorCommand):
        assert observed is not None
        changed = () if command.empty_source else (target,)
        if (
            target is None
            or command.body != target
            or target not in live
            or tool is not None
            or identities != (target,)
            or not observed.changes_only(*changed)
            or set(observed.bodies) != live | completed
        ):
            raise _invalid(
                "Feature mirror must preserve its exact receiver and expected effect."
            )
        feature = feature_identity(response, "Missing mirror feature identity.")
    if isinstance(command, PatternCommand):
        if (
            len(identities) != (1 if command.feature_sources else command.count)
            or target not in identities
        ):
            raise _invalid("Native pattern cardinality or identity mismatch.")
        # Preserve the accepted legacy pattern response domain exactly.
        feature = feature_identity(
            response, "Missing native pattern feature identity.", nonnegative=False
        )
    if (
        isinstance(command, (ExtrudeCommand, RevolveCommand, LoftCommand))
        and command.operation != "new"
        and identities != (target,)
    ):
        raise _invalid("Applied sketch feature must preserve its source body.")
    if set(identities).intersection(completed):
        raise _invalid("Operation returned a body owned by another group.")
    expected = command.name if isinstance(command, CopyBodyCommand) else expected_name
    owner_check = None
    if expected is not None and identities != (expected,):
        if native_owner is None:
            raise _invalid("Native body did not preserve requested name.")
        if command.preserves_target_result or target is None:
            if len(identities) != 1:
                raise _invalid("Expected one observed named body.")
            owner_check = identities[0]
        elif identities != (target,):
            raise _invalid("Named operation lost its observed target.")
    if isinstance(command, SheetFlangeCommand) and native_owner is not None:
        owner_check = identities[0]
    if join_required and identities != (target,):
        raise _invalid("Join must preserve the original receiver.")
    if isinstance(command, RemoveCommand):
        assert observed is not None
        if identities or observed.removed != (target,):
            raise _invalid("Remove must consume exactly the mirrored source.")
    if isinstance(
        command, (MirrorCommand, RemoveCommand, CopyBodyCommand, RotateCommand)
    ):
        feature = feature_identity(response, "Invalid native history feature identity.")
    consumed = tuple(
        handle
        for handle in (
            None if command.preserves_target_result else target,
            tool,
        )
        if handle is not None
    )
    return ValidatedTransition(identities, consumed, feature, owner_check)


def validate_sheet_perforation(
    command: SheetPerforateCommand,
    feature: int,
    before: dict[str, Any],
    after: dict[str, Any],
) -> None:
    """Prove an annotation-only feature belongs to the exact observed sheet."""
    fields = []
    for response in (before, after):
        if response.get("body") != command.body:
            raise _invalid("Perforation flat-pattern body mismatch.")
        rows = response.get("perforations")
        if not isinstance(rows, list) or not all(
            isinstance(row, dict)
            and type(row.get("feature")) is int
            and row["feature"] >= 0
            for row in rows
        ):
            raise _invalid("Invalid native perforation fields.")
        by_feature = {row["feature"]: row for row in rows}
        if len(by_feature) != len(rows):
            raise _invalid("Duplicate native perforation feature identity.")
        fields.append(by_feature)
    previous, current = fields
    if feature in previous or current.keys() != previous.keys() | {feature}:
        raise _invalid("Expected exactly one newly observed perforation field.")
    field = current[feature]
    if field.get("pattern") != command.pattern:
        raise _invalid("Native perforation pattern mismatch.")
    for key, expected in zip(
        ("diameter", "pitch", "margin"), command.expected, strict=True
    ):
        value = field.get(key)
        if type(value) not in (int, float) or not math.isclose(
            value, expected, rel_tol=1e-8, abs_tol=1e-8
        ):
            raise _invalid("Native perforation dimensions mismatch.")
    count = field.get("count")
    area = field.get("open_area_mm2")
    if (
        type(count) is not int
        or count < 0
        or type(area) not in (int, float)
        or not math.isclose(
            area,
            count * math.pi * (command.expected[0] / 2) ** 2,
            rel_tol=1e-8,
            abs_tol=1e-8,
        )
    ):
        raise _invalid("Invalid native perforation count or open area.")


def validate_new_sheet_rule(
    command: SheetRuleCommand, response: dict[str, Any]
) -> None:
    """Reject editing an existing document rule in the standalone slice."""
    if command.name.casefold() in _sheet_rule_names(response):
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "A native sheet rule with this name already exists.",
            "backend_translation",
        )


def allocate_component_sheet_rule(
    command: SheetRuleCommand, response: dict[str, Any], owner: int
) -> SheetRuleCommand:
    """Reserve a separate physical rule without mutating another definition."""
    names = _sheet_rule_names(response)
    if command.name.casefold() not in names:
        return command
    base = f"{command.name} (component {owner})"
    if len(base.encode("utf-8")) > 128:
        base = f"CBPF sheet component {owner}"
    candidate = base
    index = 2
    while candidate.casefold() in names:
        candidate = f"CBPF sheet component {owner} ({index})"
        index += 1
    return replace(command, name=candidate)


def validate_sheet_rule(command: SheetRuleCommand, response: dict[str, Any]) -> None:
    """Check the rule's observed identity and evaluated dimensions before use."""
    rule, values = response.get("rule"), response.get("values")
    if (
        not isinstance(rule, dict)
        or rule.get("name") != command.name
        or not isinstance(values, dict)
        or response.get("errors") != []
    ):
        raise _invalid("Invalid native sheet rule identity or rebuild result.")
    for name, expected in zip(
        ("thickness", "bend_radius", "k_factor"), command.expected, strict=True
    ):
        value = values.get(name)
        if (
            not isinstance(value, (int, float))
            or isinstance(value, bool)
            or not math.isclose(value, expected, rel_tol=1e-8, abs_tol=1e-8)
        ):
            raise _invalid("Invalid evaluated native sheet rule value.")


def has_direct_pattern_feature_result(command: Command) -> bool:
    """Identify applied features with a schema-backed feature/name reply."""
    if isinstance(command, (PatternCommand, FeatureMirrorCommand)):
        return bool(command.feature_sources)
    return isinstance(
        command, (CylinderCommand, ConeCommand, ExtrudeCommand, RevolveCommand)
    ) and command.operation in ("cut", "join")


def feature_identity(
    response: dict[str, Any], message: str, *, nonnegative: bool = True
) -> int:
    """Validate a feature handle against the operation's accepted domain."""
    identity = response.get("feature")
    if type(identity) is not int or (nonnegative and identity < 0):
        raise _invalid(message)
    return identity


def normalize_response(response: dict[str, Any]) -> BodyResponse:
    """Validate standard body lists once without fabricating missing evidence."""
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
    return BodyResponse(tuple(bodies), tuple(created), tuple(changed), tuple(removed))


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
    return _body_result(
        normalize_response(response), target, tool, live, move, dependent=dependent
    )


def verify_body_owner(result: dict[str, Any], owner: int, body: str) -> None:
    """Require the sole observed component membership for a fallback body."""
    components = result.get("components")
    if not isinstance(components, list):
        raise _invalid("Missing native component ownership.")
    owners = [
        entry.get("id")
        for entry in components
        if isinstance(entry, dict)
        and isinstance(entry.get("bodies"), list)
        and body in entry["bodies"]
    ]
    if owners != [owner]:
        raise _invalid("Observed body does not belong to its component.")


def observe_fixed_owner(
    snapshot: dict[str, Any], owner: int, live: Set[str], completed: Set[str]
) -> dict[int, frozenset[str]]:
    """Require the exact document inventory and the current local material owner."""
    entries = snapshot.get("components")
    if not isinstance(entries, list):
        raise _invalid("Missing fixed participant ownership inventory.")
    definitions: dict[int, frozenset[str]] = {}
    seen: set[str] = set()
    for entry in entries:
        if (
            not isinstance(entry, dict)
            or type(entry.get("id")) is not int
            or entry["id"] < 0
            or entry["id"] in definitions
            or not isinstance(entry.get("bodies"), list)
        ):
            raise _invalid("Invalid fixed participant ownership inventory.")
        members: set[str] = set()
        for body in entry["bodies"]:
            if not isinstance(body, str) or not body or body in seen:
                raise _invalid("Invalid fixed participant body membership.")
            seen.add(body)
            members.add(body)
        definitions[entry["id"]] = frozenset(members)
    if (
        type(owner) is not int
        or owner < 0
        or not {0, owner} <= definitions.keys()
        or live & completed
        or seen != live | completed
        or not live <= definitions[owner]
    ):
        raise _invalid("Fixed participant owner or inventory mismatch.")
    return definitions


def observe_split_roles(
    command: SplitCommand,
    split: ValidatedTransition,
    origin: tuple[float, float, float],
    normal: tuple[float, float, float],
    observations: dict[str, dict[str, Any]],
) -> tuple[str, str]:
    """Identify both sides from the actual pieces before binding continuations.

    SolidCraft 0.77 retains the initial largest piece's name, not necessarily
    the positive side. Its two-piece split preserves that oriented assignment
    during subsequent plane edits. Inspect only the two validated outputs.
    """
    if set(observations) != set(split.identities):
        raise _invalid("Missing partition side observations.")
    sides: dict[int, str] = {}
    for body, response in observations.items():
        faces = response.get("faces")
        if response.get("body") != body or not isinstance(faces, list) or not faces:
            raise _invalid("Invalid partition face observation.")
        signs: set[int] = set()
        for face in faces:
            point = face.get("point") if isinstance(face, dict) else None
            if (
                not isinstance(point, list)
                or len(point) != 3
                or any(
                    type(value) not in (int, float) or not math.isfinite(value)
                    for value in point
                )
            ):
                raise _invalid("Invalid partition face point.")
            distance = sum(
                (value - start) * axis
                for value, start, axis in zip(point, origin, normal, strict=True)
            )
            # Ignore points on the section plane; never choose by name or size.
            if abs(distance) > 1e-7:
                signs.add(1 if distance > 0 else -1)
        if len(signs) != 1:
            raise _invalid("Ambiguous partition side.")
        (side,) = signs
        if side in sides:
            raise _invalid("Repeated partition side.")
        sides[side] = body
    if set(sides) != {-1, 1}:
        raise _invalid("Missing positive or negative partition side.")
    return _oriented_partition_members(command, split, (sides[1], sides[-1]))


def split_retention_members(
    command: SplitCommand, split: ValidatedTransition, roles: tuple[str, str]
) -> tuple[str, str]:
    """Bind retained and discarded sides only in the proven two-piece scope."""
    if command.keep not in (Keep.POSITIVE, Keep.NEGATIVE) or command.role_outputs:
        raise _invalid("Invalid two-piece retention transition.")
    positive, negative = _oriented_partition_members(command, split, roles)
    return (
        (positive, negative) if command.keep is Keep.POSITIVE else (negative, positive)
    )


def split_role_members(
    command: SplitCommand, split: ValidatedTransition, roles: tuple[str, str]
) -> tuple[str, str]:
    """Bind the positive and negative roles of an explicitly demanded partition."""
    if not command.role_outputs or command.keep is not Keep.BOTH:
        raise _invalid("Expected both explicit Split roles.")
    return _oriented_partition_members(command, split, roles)


def validate_split_retention(
    command: SplitCommand,
    split: ValidatedTransition,
    response: dict[str, Any],
    *,
    roles: tuple[str, str],
    owner: int,
    live: Set[str],
    completed: Set[str],
    before: dict[str, Any],
    after: dict[str, Any],
) -> tuple[ValidatedTransition, int]:
    """Validate managed removal and return only the final retained transition."""
    retained, discarded = split_retention_members(command, split, roles)
    intermediate = (live - set(split.consumed)) | set(split.identities)
    inventory = observe_fixed_owner(before, owner, intermediate, completed)
    observed = normalize_response(response)
    if (
        observed.removed != (discarded,)
        or observed.created
        or observed.changed
        or set(observed.bodies) != (intermediate | completed) - {discarded}
    ):
        raise _invalid("Invalid oriented retention removal effects.")
    removal = feature_identity(response, "Missing managed retention feature identity.")
    if removal == split.feature:
        raise _invalid("Repeated partition feature identity.")
    _verify_fixed_owner_transition(
        owner,
        intermediate,
        completed,
        ValidatedTransition((), (discarded,), removal, None),
        inventory,
        after,
    )
    return ValidatedTransition(
        (retained,), split.consumed, split.feature, None
    ), removal


def _component_poses(snapshot: dict[str, Any]) -> dict[int, tuple[Any, ...]]:
    result = {}
    for entry in snapshot["components"]:
        occurrences, children = entry.get("occurrences"), entry.get("children")
        if (
            not isinstance(occurrences, list)
            or not isinstance(children, list)
            or "parent" not in entry
        ):
            raise _invalid("Missing component placement observations.")
        result[entry["id"]] = (entry["parent"], occurrences, children)
    return result


def _rebuild_histories(
    snapshot: dict[str, Any], expected: Set[str]
) -> dict[str, tuple[int, ...]]:
    rows = snapshot.get("bodies")
    if not isinstance(rows, list):
        raise _invalid("Missing body feature history.")
    result: dict[str, tuple[int, ...]] = {}
    for row in rows:
        if not isinstance(row, dict):
            raise _invalid("Invalid body feature history.")
        name, features = row.get("body"), row.get("features")
        if (
            not isinstance(name, str)
            or name in result
            or not isinstance(features, list)
            or not features
            or any(
                not isinstance(item, dict)
                or type(item.get("id")) is not int
                or item["id"] < 0
                for item in features
            )
        ):
            raise _invalid("Invalid body feature history.")
        ids = tuple(item["id"] for item in features)
        if len(set(ids)) != len(ids):
            raise _invalid("Duplicate body feature history.")
        result[name] = ids
    if result.keys() != expected:
        raise _invalid("Body feature history inventory mismatch.")
    return result


def _rebuild_measurements(snapshot: dict[str, Any]) -> dict[str, dict[str, Any]]:
    rows = snapshot.get("bodies")
    if (
        not isinstance(rows, list)
        or type(snapshot.get("body_count")) is not int
        or snapshot["body_count"] != len(rows)
        or snapshot.get("unmeasured_bodies")
        or snapshot.get("warnings")
    ):
        raise _invalid("Missing complete body measurements.")
    result: dict[str, dict[str, Any]] = {}
    for row in rows:
        if not isinstance(row, dict):
            raise _invalid("Invalid body measurement.")
        name, volume, bounds = row.get("name"), row.get("volume_mm3"), row.get("bbox")
        if (
            not isinstance(name, str)
            or not name
            or name in result
            or row.get("closed") is not True
            or not isinstance(volume, (int, float))
            or isinstance(volume, bool)
            or not math.isfinite(volume)
            or volume <= 0
            or not isinstance(bounds, dict)
            or any(
                not isinstance(bounds.get(key), list)
                or len(bounds[key]) != 3
                or any(
                    type(v) not in (int, float) or not math.isfinite(v)
                    for v in bounds[key]
                )
                for key in ("min", "max")
            )
        ):
            raise _invalid("Invalid closed body measurement.")
        result[name] = row
    return result

def _verify_fixed_owner_transition(
    owner: int,
    live: Set[str],
    completed: Set[str],
    transition: ValidatedTransition,
    before: dict[int, frozenset[str]],
    after: dict[str, Any],
) -> None:
    """Check all retained and generated ownership before the ledger commits."""
    prior = set().union(*before.values())
    if (
        not {0, owner} <= before.keys()
        or prior != live | completed
        or sum(map(len, before.values())) != len(prior)
        or not live <= before[owner]
    ):
        raise _invalid("Invalid prior fixed participant ownership.")
    local = (live - set(transition.consumed)) | set(transition.identities)
    observed = observe_fixed_owner(after, owner, local, completed)
    expected = dict(before)
    expected[owner] = (before[owner] - frozenset(transition.consumed)) | frozenset(
        transition.identities
    )
    if observed != expected:
        raise _invalid("Fixed participant ownership changed outside its result.")


def _sheet_rule_names(response: dict[str, Any]) -> set[str]:
    """Read the actual case-insensitive document rule namespace."""
    rules = response.get("rules")
    if not isinstance(rules, list):
        raise _invalid("Invalid native sheet rule inventory.")
    names: set[str] = set()
    for entry in rules:
        rule = entry.get("rule") if isinstance(entry, dict) else None
        name = rule.get("name") if isinstance(rule, dict) else None
        if not isinstance(name, str) or not name or name.casefold() in names:
            raise _invalid("Invalid native sheet rule inventory.")
        names.add(name.casefold())
    return names


def _managed_transform_transition(
    command: ScaleCommand | MoveCommand,
    response: dict[str, Any],
    target: str,
    live: Set[str],
    completed: Set[str],
) -> ValidatedTransition:
    """Validate an exact receiver, unchanged inventory and managed feature."""
    scale = isinstance(command, ScaleCommand)
    observed = normalize_response(response)
    if (
        target not in live
        or live & completed
        or not (
            observed.changes_only(target)
            or (
                isinstance(command, ScaleCommand)
                and command.identity
                and observed.changes_only()
            )
        )
        or set(observed.bodies) != live | completed
    ):
        raise _invalid(
            "Invalid material scale effects."
            if scale
            else "Invalid retained Split Move effects."
        )
    identity = feature_identity(
        response,
        "Missing managed scale feature identity."
        if scale
        else "Missing managed retained Move identity.",
    )
    return ValidatedTransition((target,), (target,), identity, None)


def _oriented_partition_members(
    command: SplitCommand, split: ValidatedTransition, roles: tuple[str, str]
) -> tuple[str, str]:
    """Require two distinct observed identities with an exact side assignment."""
    if (
        len(split.identities) != 2
        or split.identities[0] != command.body_name
        or len(set(split.identities)) != 2
        or split.consumed != (command.body_name,)
        or split.feature is None
        or len(roles) != 2
        or set(roles) != set(split.identities)
    ):
        raise _invalid("Invalid two-piece oriented partition transition.")
    return roles


def _split_transition(
    response: dict[str, Any], target: str, live: Set[str], completed: Set[str]
) -> ValidatedTransition:
    """Require one retained source and every additional partition identity."""
    observed = normalize_response(response)
    created = set(observed.created)
    if (
        target not in live
        or live & completed
        or not created
        or created.intersection(live | completed)
        or set(observed.changed) != {target}
        or observed.removed
        or set(observed.bodies) != (live | completed) | created
    ):
        raise _invalid("Invalid material partition effects.")
    identity = feature_identity(response, "Missing managed split feature identity.")
    return ValidatedTransition((target, *observed.created), (target,), identity, None)


def _fixed_participant_cut(
    command: ExtrudeCommand,
    response: dict[str, Any],
    live: Set[str],
    completed: Set[str],
) -> ValidatedTransition:
    """Validate one joint material effect on explicitly selected bodies."""
    observed = normalize_response(response)
    members = command.targets
    selected = set(members)
    created = set(observed.created)
    changed = set(observed.changed)
    removed = set(observed.removed)
    if (
        command.operation != "cut"
        or command.target is not None
        or command.body_name is not None
        or command.through_all
        or command.distance is None
        or len(members) < 2
        or len(selected) != len(members)
        or not selected <= live
        or live & completed
        or not changed <= selected
        or not removed <= selected
        or changed.intersection(removed)
        or created.intersection(live | completed)
        or set(observed.bodies) != ((live | completed) - removed) | created
    ):
        raise _invalid("Invalid fixed participant cut effects.")
    identity = feature_identity(response, "Missing fixed participant feature identity.")
    retained = tuple(member for member in members if member not in removed)
    return ValidatedTransition((*retained, *observed.created), members, identity, None)


def _complete_set_repeat(
    command: PatternCommand,
    response: dict[str, Any],
    live: Set[str],
    completed: Set[str],
) -> ValidatedTransition:
    """Validate all retained set members and exactly the additional copies."""
    observed = normalize_response(response)
    members = command.members
    source = set(members)
    created = set(observed.created)
    result = (*members, *observed.created)
    if (
        not members
        or len(source) != len(members)
        or not source <= live
        or source.intersection(completed)
        or len(command.feature_sources) != 1
        or len(command.features) != 1
        or command.count < 2
        or len(created) != len(members) * (command.count - 1)
        or observed.removed
        or not set(observed.changed) <= source
        or created.intersection(live | completed)
        or set(observed.bodies) != live | completed | created
    ):
        raise _invalid("Invalid complete-set pattern effects.")
    identity = feature_identity(response, "Missing complete-set feature identity.")
    return ValidatedTransition(result, members, identity, None)


def _body_result(
    response: BodyResponse,
    target: str | None,
    tool: str | None,
    live: Set[str],
    move: bool,
    *,
    dependent: str | None = None,
    expected_new_bodies: int = 1,
) -> tuple[str, ...]:
    created, changed, removed, bodies = (
        response.created,
        response.changed,
        response.removed,
        response.bodies,
    )
    if target is None:
        if len(created) != expected_new_bodies or changed or removed:
            if expected_new_bodies == 1:
                raise _invalid("Expected exactly one new body.")
            raise _invalid("New body count differs from selected text regions.")
        result = created
    else:
        allowed = {target} if tool is None else {target, tool}
        changed_allowed = {target}
        if dependent is not None:
            if (
                dependent == target
                or dependent not in live
                or tool is not None
                or move
                or removed != (target,)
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
