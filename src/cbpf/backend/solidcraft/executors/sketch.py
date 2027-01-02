"""Execute and verify native sketches."""

from __future__ import annotations

import math
from dataclasses import replace

from cbpf.backend.solidcraft.commands.hole import HoleCommand, HolePointCommand
from cbpf.backend.solidcraft.commands.sketch import (
    SketchArcCommand,
    SketchCreateCommand,
    SketchEntityCommand,
    SketchFinishCommand,
    SketchFixPointsCommand,
    SketchPairConstraintCommand,
    SketchProjectCommand,
    SketchTextCommand,
)
from cbpf.backend.solidcraft.commands.sketch_pattern import (
    SketchConstructionCommand,
    SketchPatternCommand,
)
from cbpf.backend.solidcraft.executors.context import (
    ExecutionContext,
    invalid_response,
    native_payload,
)
from cbpf.backend.solidcraft.faces import NativeFace
from cbpf.backend.solidcraft.sketch_dimensions import (
    bind_relationships,
    bind_seed_topology,
    observe_arc_order,
    verify_arc_constraints,
    verify_constraint,
    verify_coordinate_positions,
    verify_dimension,
)
from cbpf.backend.solidcraft.sketch_projection import (
    observe_projection,
    verify_projections,
)
from cbpf.backend.solidcraft.text import observe_text, text_regions
from cbpf.backend.solidcraft.translators import SketchTranslator
from cbpf.backend.solidcraft.translators.datum import (
    CardinalDatumPlan,
    plan_extrusion_datum,
)
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.profile_selection import PatternProfileSelectionIR
from cbpf.ir.shape import Reference
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import cross, dot, sub


class SketchExecutor:
    """Create and verify sketches, point supports and pattern identities."""

    def __init__(self, context: ExecutionContext, translator: SketchTranslator) -> None:
        """Bind the native context and pure sketch translator."""
        self._context = context
        self._sketch_translator = translator

    def create(
        self,
        sketch: SketchIR,
        face: NativeFace | None = None,
        selection: PatternProfileSelectionIR | None = None,
        named_bindings: dict[str, str] | None = None,
        *,
        profile_bindings: dict[tuple[int, str], str] | None = None,
        datum: CardinalDatumPlan | None = None,
        require_single_profile: bool = False,
        allow_independent_text: bool = False,
        projected_sources: tuple[SketchProjectCommand, ...] = (),
    ) -> tuple[int, tuple[tuple[str, ...], ...], float, tuple[tuple[str, ...], ...]]:
        """Realize and validate the native sketch and selected profile identities."""
        session = self._context.session
        if len(projected_sources) != len(sketch.projections):
            raise invalid_response("Missing exact bound projection sources.")
        if (
            datum is None
            and isinstance(sketch.plane, Reference)
            and sketch.plane.is_extrusion_datum
        ):
            datum = plan_extrusion_datum(sketch.plane)
        commands = self._sketch_translator.translate(
            sketch, face, datum, allow_independent_text=allow_independent_text
        )
        create, finish = commands[0], commands[-1]
        if not isinstance(create, SketchCreateCommand):
            raise invalid_response("Expected a sketch creation command.")
        if isinstance(create.plane, ConstructionPlaneIR):
            create = replace(create, plane=self._context.plane_reference(create.plane))
        physical_name = self._context.physical_feature_name(create.name)
        create = replace(create, name=physical_name)
        self._context.record(create)
        created = native_payload(session.call("execute", create.to_dict()))
        identity = created.get("sketch")
        if (
            type(identity) is not int
            or identity < 0
            or created.get("name") != physical_name
        ):
            raise invalid_response("Invalid sketch identity or name.")
        if face is not None and created.get("attachment") != "exact_face":
            raise invalid_response(
                "Native sketch did not attach to exact face history."
            )
        curves: set[str] = set()
        boundaries: list[list[str]] = []
        bindings: dict[str, str] = {}
        reversed_arcs: set[str] = set()
        verify_curves = sketch.open_path is not None
        patterns: list[tuple[str, ...]] = []
        construction: set[str] = set()
        constrained_curves: set[str] = set()
        text_link: str | None = None
        text_command: SketchTextCommand | None = None
        for command in commands[1:-1]:
            if isinstance(command, SketchPatternCommand):
                pattern_curves = self._execute_sketch_pattern(
                    command, boundaries, patterns, curves, construction, identity
                )
                patterns.append(pattern_curves)
                verify_curves = True
                continue
            if not isinstance(command, SketchEntityCommand):
                raise invalid_response("Expected a sketch entity command.")
            if not command.continues_boundary:
                bindings = {}
                boundaries.append([])
            elif not boundaries:
                raise invalid_response("Missing preceding sketch boundary.")
            else:
                verify_curves = True
            try:
                command = command.bind_curves(bindings)
                if sketch.dimensions is not None:
                    command = bind_seed_topology(
                        sketch, command, boundaries, reversed_arcs
                    )
            except KeyError as error:
                raise invalid_response("Missing observed sketch curve.") from error
            self._context.record(command)
            result = native_payload(session.call("execute", command.to_dict()))
            ids = result.get("curves")
            if isinstance(command, SketchTextCommand):
                text_link, observed = observe_text(result)
                text_command = command
                curves.update(observed)
                verify_curves = True
                continue
            expected = command.curve_count
            if (
                not isinstance(ids, list)
                or len(ids) != expected
                or not all(isinstance(item, str) and item for item in ids)
                or len(set(ids)) != expected
                or (curves | construction).intersection(ids)
            ):
                raise invalid_response("Invalid or reused sketch curve identities.")
            created_entities = result.get("created")
            if command.construction_keys or (
                command.observes_created_curves and isinstance(created_entities, dict)
            ):
                auxiliaries = [result.get(key) for key in command.construction_keys]
                if (
                    not all(isinstance(item, str) and item for item in auxiliaries)
                    or len(set(auxiliaries)) != len(auxiliaries)
                    or (curves | construction | set(ids)).intersection(auxiliaries)
                ):
                    raise invalid_response("Invalid auxiliary sketch curve identities.")
                added_curves = (
                    created_entities.get("curves")
                    if isinstance(created_entities, dict)
                    else None
                )
                if (
                    not isinstance(added_curves, list)
                    or not all(isinstance(item, str) and item for item in added_curves)
                    or len(set(added_curves)) != len(added_curves)
                    or not set(ids).union(auxiliaries).issubset(added_curves)
                    or (curves | construction).intersection(added_curves)
                ):
                    raise invalid_response("Invalid native sketch creation evidence.")
                # Native creators can add auxiliary curves. Accept only actual
                # returned identities and independently inspect construction.
                added_construction = set(added_curves) - set(ids)
                construction.update(added_construction)
                verify_curves = verify_curves or bool(added_construction)
            curves.update(ids)
            if sketch.dimensions is not None and isinstance(command, SketchArcCommand):
                inspected = native_payload(
                    session.call(
                        "execute",
                        {"command": "sketch.inspect", "params": {"sketch": identity}},
                    )
                )
                if observe_arc_order(command, ids[0], inspected):
                    reversed_arcs.add(ids[0])
            fixed = command.fixed_points(ids)
            if fixed:
                constraint = SketchFixPointsCommand(fixed)
                self._context.record(constraint)
                constrained = native_payload(
                    session.call("execute", constraint.to_dict())
                )
                if constrained.get("sketch", {}).get("solved") is not True:
                    raise invalid_response(
                        "Native authored vertex constraint did not solve."
                    )
            try:
                constraints = command.finishing_constraints(result)
            except ValueError as error:
                raise invalid_response(str(error)) from error
            for finishing in constraints:
                self._context.record(finishing)
                constrained = native_payload(
                    session.call("execute", finishing.to_dict())
                )
                if constrained.get("sketch", {}).get("solved") is not True:
                    raise invalid_response(
                        "Native profile dimension constraint did not solve."
                    )
            if constraints or command.requires_constrained_boundary:
                constrained_curves.update(ids)
                verify_curves = True
            boundary = boundaries[-1]
            if command.insert_before is not None:
                verify_curves = True
                index = boundary.index(bindings[command.insert_before])
                boundary[index:index] = ids
            else:
                boundary.extend(ids)
            names = command.semantic_names
            if names:
                if len(names) != expected or set(names).intersection(bindings):
                    raise invalid_response("Invalid semantic curve binding.")
                bindings.update(zip(names, ids, strict=True))
                if profile_bindings is not None:
                    profile_bindings.update(
                        ((len(boundaries) - 1, name), curve)
                        for name, curve in zip(names, ids, strict=True)
                    )
                if named_bindings is not None:
                    if set(names).intersection(named_bindings):
                        raise invalid_response("Ambiguous named contour binding.")
                    named_bindings.update(zip(names, ids, strict=True))
                self._context.logger.info(
                    "Sketch %s contour %s bindings: %s",
                    identity,
                    len(boundaries) - 1,
                    bindings,
                )
        observed_projections = tuple(
            observe_projection(command, self._context.execute(command))
            for command in projected_sources
        )
        projected_curves = tuple(item.curve for item in observed_projections)
        if observed_projections:
            if (
                len(set(projected_curves)) != len(projected_curves)
                or len({item.link for item in observed_projections})
                != len(projected_curves)
                or (curves | construction).intersection(projected_curves)
            ):
                raise invalid_response("Reused projected link or curve identity.")
            construction.update(projected_curves)
            verify_curves = True
        if sketch.dimensions is not None:
            anchors, dimensions, bound_constraints = bind_relationships(
                sketch, boundaries, reversed_arcs, projected_curves
            )
            if anchors.points:
                anchored = self._context.execute(anchors)
                if anchored.get("sketch", {}).get("solved") is not True:
                    raise invalid_response("Authored sketch anchors did not solve.")
            constraint_ids: set[str] = set()
            arc_constraints: dict[str, SketchPairConstraintCommand] = {}
            for authored, bound_constraint in zip(
                sketch.dimensions.constraints, bound_constraints, strict=True
            ):
                constraint_id = verify_constraint(
                    self._context.execute(bound_constraint)
                )
                if constraint_id in constraint_ids:
                    raise invalid_response("Reused geometric constraint identity.")
                constraint_ids.add(constraint_id)
                if authored.kind in ("tangent", "point_on_curve"):
                    if not isinstance(bound_constraint, SketchPairConstraintCommand):
                        raise invalid_response("Expected a bound arc constraint pair.")
                    arc_constraints[constraint_id] = bound_constraint
            dimension_names: set[str] = set()
            for dimension, bound_dimension in zip(
                sketch.dimensions.dimensions, dimensions, strict=True
            ):
                name = verify_dimension(
                    dimension, bound_dimension, self._context.execute(bound_dimension)
                )
                if name in dimension_names:
                    raise invalid_response("Reused driving dimension identity.")
                dimension_names.add(name)
            constrained_curves.update(curves)
            verify_curves = True
        self._context.record(finish)
        finished = native_payload(session.call("execute", finish.to_dict()))
        profiles = finished.get("profiles")
        if (
            finished.get("sketch") != identity
            or type(profiles) is not int
            or profiles < 0
        ):
            raise invalid_response("Invalid finished sketch identity or profiles.")
        if sketch.open_path is not None and profiles != 0:
            raise invalid_response("Open chain unexpectedly produced a closed profile.")
        if require_single_profile and profiles != 1:
            raise invalid_response("Expected exactly one native closed profile.")
        normal_sign = 1.0
        if face is not None or datum is not None or verify_curves:
            inspected = native_payload(
                session.call(
                    "execute",
                    {"command": "sketch.inspect", "params": {"sketch": identity}},
                )
            )
            if sketch.dimensions is not None and (
                inspected.get("dof") != 0
                or inspected.get("fully_constrained") is not True
                or inspected.get("failing") != []
            ):
                raise invalid_response("Related sketch must be fully constrained.")
            if sketch.dimensions is not None:
                verify_arc_constraints(arc_constraints, inspected)
                verify_coordinate_positions(
                    sketch.dimensions.dimensions, dimensions, inspected
                )
            verify_projections(observed_projections, inspected)
            if datum is not None:
                datum.validate_frame(inspected.get("plane"))
            if verify_curves:
                fully_constrained = {
                    curve["id"]
                    for curve in inspected["curves"]
                    if curve.get("fully_constrained", False)
                }
                if not constrained_curves <= fully_constrained:
                    raise invalid_response(
                        "Native authored sketch boundary is not fully constrained."
                    )
                observed = {
                    curve["id"]
                    for curve in inspected["curves"]
                    if not curve.get("construction", False)
                }
                if observed != curves - construction or (
                    not profiles and sketch.open_path is None
                ):
                    raise invalid_response(
                        "Sketch did not preserve observed normal curve identities."
                    )
                if sketch.operations or construction:
                    actual_construction = {
                        curve["id"]
                        for curve in inspected["curves"]
                        if curve.get("construction", False)
                    }
                    if actual_construction != construction:
                        raise invalid_response(
                            f"Sketch construction identities differ: expected {sorted(construction)}, "
                            f"observed {sorted(actual_construction)}."
                        )
        if face is not None:
            try:
                plane = inspected["plane"]
                origin = tuple(float(v) for v in plane["origin"])
                x = tuple(float(v) for v in plane["x_dir"])
                y = tuple(float(v) for v in plane["y_dir"])
                if not all(
                    len(v) == 3 and all(math.isfinite(a) for a in v)
                    for v in (origin, x, y)
                ):
                    raise ValueError("Invalid native sketch frame.")
                ox, oy, oz = origin
                xx, xy, xz = x
                yx, yy, yz = y
                normal = cross((xx, xy, xz), (yx, yy, yz))
                normal_sign = dot(normal, face.normal)
                if (
                    not math.isclose(abs(normal_sign), 1, abs_tol=1e-7)
                    or not math.isclose(math.hypot(*x), 1, abs_tol=1e-7)
                    or not math.isclose(math.hypot(*y), 1, abs_tol=1e-7)
                    or abs(dot(sub((ox, oy, oz), face.point), face.normal)) > 1e-6
                    or inspected["id"] != identity
                    or len(inspected["curves"]) != len(curves | construction)
                ):
                    raise ValueError(
                        "Native sketch frame or authored curves differ: "
                        f"origin={origin}, x={x}, y={y}, face={face}, "
                        f"expected_curves={sorted(curves | construction)}, "
                        f"observed_curves={inspected['curves']}."
                    )
            except (KeyError, TypeError, ValueError) as error:
                raise invalid_response(str(error)) from error
        selected: tuple[tuple[str, ...], ...] = ()
        if text_command is not None:
            assert text_link is not None
            selected = text_regions(inspected, text_link, text_command, curves)
        if selection is not None:
            pattern_commands = [
                command
                for command in commands
                if isinstance(command, SketchPatternCommand)
            ]
            grid = pattern_commands[selection.pattern].grid
            instances = patterns[selection.pattern]
            if grid is None:
                raise invalid_response("Missing observed rectangular grid binding.")
            indexed = grid.resolve(instances[0], instances, inspected)
            selected = tuple(
                (indexed[index],) for index in selection.selected_indices(sketch)
            )
            normal_profiles = {
                tuple(profile["curves"])
                for profile in inspected["profiles"]
                if not profile.get("holes")
            }
            if not set(selected) <= normal_profiles:
                raise invalid_response(
                    "Grid selection does not identify exact disk regions."
                )
        return (
            identity,
            tuple(tuple(boundary) for boundary in boundaries),
            normal_sign,
            selected,
        )

    def create_hole_point(
        self, face: NativeFace, hole: HoleCommand, name: str
    ) -> tuple[int, str]:
        """Create one exact face-attached hole point and finish its sketch."""
        session = self._context.session
        name = self._context.physical_feature_name(name)
        create = SketchCreateCommand(
            name,
            {"face": list(face.point), "body": face.body, "index": face.index},
            project_edges=False,
        )
        self._context.record(create)
        created = native_payload(session.call("execute", create.to_dict()))
        identity = created.get("sketch")
        if (
            type(identity) is not int
            or identity < 0
            or created.get("name") != name
            or created.get("attachment") != "exact_face"
        ):
            raise invalid_response("Expected exact native hole support.")
        x, y, _ = hole.position
        point_command = HolePointCommand((x, y))
        self._context.record(point_command)
        response = native_payload(session.call("execute", point_command.to_dict()))
        point = response.get("point")
        if not isinstance(point, str) or not point or not response["sketch"]["solved"]:
            raise invalid_response("Missing solved native hole point.")
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            fixed = SketchFixPointsCommand((point,))
            self._context.record(fixed)
            constrained = native_payload(session.call("execute", fixed.to_dict()))
            if constrained.get("sketch", {}).get("solved") is not True:
                raise invalid_response("Hole point constraint did not solve.")
        finish = SketchFinishCommand()
        self._context.record(finish)
        finished = native_payload(session.call("execute", finish.to_dict()))
        if finished.get("sketch") != identity or finished.get("profiles") != 0:
            raise invalid_response("Expected a finished point-only sketch.")
        return identity, point

    def _execute_sketch_pattern(
        self,
        command: SketchPatternCommand,
        boundaries: list[list[str]],
        patterns: list[tuple[str, ...]],
        curves: set[str],
        construction: set[str],
        sketch_id: int,
    ) -> tuple[str, ...]:
        """Bind actual sources and validate native copy identities."""
        try:
            bound = command.bind_source(boundaries, patterns)
        except (IndexError, ValueError) as error:
            raise invalid_response("Missing observed sketch pattern source.") from error
        self._context.record(bound)
        result = native_payload(self._context.session.call("execute", bound.to_dict()))
        ids = result.get("curves")
        expected = len(bound.entities) * bound.copies
        if (
            not isinstance(ids, list)
            or len(ids) != expected
            or not all(isinstance(item, str) and item for item in ids)
            or len(set(ids)) != expected
            or curves.intersection(ids)
            or result.get("sketch", {}).get("solved") is not True
        ):
            raise invalid_response("Invalid native sketch pattern copies or solve.")
        created = result.get("created")
        if isinstance(created, dict):
            created_ids = created.get("curves")
            if (
                not isinstance(created_ids, list)
                or not all(isinstance(item, str) and item for item in created_ids)
                or len(set(created_ids)) != len(created_ids)
                or not set(ids).issubset(created_ids)
                or (curves | construction).intersection(created_ids)
            ):
                raise invalid_response("Invalid native pattern creation evidence.")
            construction.update(set(created_ids) - set(ids))
        curves.update(ids)
        instances = (*bound.entities, *ids)
        if bound.grid is not None and bound.grid.suppress:
            if len(bound.entities) != 1:
                raise invalid_response("Suppression requires one circle seed.")
            inspected = native_payload(
                self._context.session.call(
                    "execute",
                    {"command": "sketch.inspect", "params": {"sketch": sketch_id}},
                )
            )
            indexed = bound.grid.resolve(bound.entities[0], instances, inspected)
            selected = tuple(indexed[index] for index in bound.grid.suppress)
            if bound.entities[0] in selected:
                raise ForgeError(
                    "PATTERN_SEED_SUPPRESSION_UNSUPPORTED",
                    "Suppressing the original seed affects newly created instances.",
                    "backend_execution",
                )
            toggle = SketchConstructionCommand(selected)
            self._context.record(toggle)
            native_payload(self._context.session.call("execute", toggle.to_dict()))
            construction.update(selected)
        # A mirror result contains only its reflected copies; a repeating
        # pattern result contains the original and the generated copies.
        # This distinction permits mirror-of-mirror without duplicating seeds.
        return tuple(ids) if bound.kind == "sketch.mirror" else instances
