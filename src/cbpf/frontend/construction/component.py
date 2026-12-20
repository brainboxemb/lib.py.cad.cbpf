"""Temporary component authoring scope and completed definition construction."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from typing import TYPE_CHECKING

from cbpf.frontend.authoring import (
    atomic_registration,
    collect_component,
    register,
    require_copy_source,
)
from cbpf.frontend.construction.sketch import active_sketch
from cbpf.frontend.operations.placement import require_before_pattern
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir.component import ComponentIR, JointIR, OccurrenceIR, PlacementIR
from cbpf.ir.configuration import ConfigurationIR, invalid_configuration
from cbpf.shared.diagnostics import ForgeError

if TYPE_CHECKING:
    from cbpf.frontend.components.component import Component, Occurrence, _Placement


@contextmanager
def component_scope(owner: Component) -> Iterator[dict[int, object]]:
    """Collect temporary roots and register only a successful completed owner."""
    with atomic_registration():
        with collect_component() as roots:
            try:
                yield roots
            finally:
                roots.clear()
        register(owner)


def finish_component(
    owner: Component, objects: tuple[object, ...]
) -> tuple[ComponentIR, ConfigurationIR | None]:
    """Retain the original completed definitions and actions, not frontend roots."""
    from cbpf.frontend.components.component import Assembly, Component, Occurrence

    owner._validate_roots(objects)
    configuration = owner._configuration
    switches = [
        obj._configuration
        for obj in objects
        if isinstance(obj, (Shape3D, Component)) and obj._configuration is not None
    ]
    if switches:
        if any(not config.switches for config in switches) or configuration is not None:
            raise invalid_configuration(
                "Cannot combine automatic switches and manual configurations."
            )
        configuration = ConfigurationIR.automatic(
            tuple(switch for config in switches for switch in config.switches)
        )
    intent = ComponentIR(
        owner._name,
        tuple(
            obj if isinstance(obj, (PlacementIR, JointIR)) else obj.to_ir()
            for obj in objects
            if isinstance(obj, (Shape3D, Component, Occurrence, PlacementIR, JointIR))
        ),
        owner._occurrence_name,
        owner._material,
        owner._appearance,
        assembly=isinstance(owner, Assembly),
        anchors=owner._anchors,
    )
    return intent, configuration


def register_occurrence(
    intent: ComponentIR | OccurrenceIR,
    name: str | None,
    *,
    inherit_pose: bool,
) -> Occurrence:
    """Create and register a linked occurrence of the existing definition."""
    from cbpf.frontend.components.component import Occurrence

    with atomic_registration():
        result = Occurrence(intent, name, inherit_pose=inherit_pose)
        register(result)
    return result


def copy_occurrence(
    source: _Placement,
    intent: ComponentIR | OccurrenceIR,
    name: str | None,
) -> Occurrence:
    """Copy one existing occurrence without cloning its definition."""
    if active_sketch() is not None:
        raise ForgeError(
            "INVALID_OCCURRENCE_SOURCE",
            "Copy occurrences outside a Sketch.",
            "model_definition",
        )
    require_copy_source(source)
    require_before_pattern(intent, "Copy")
    return register_occurrence(intent, name, inherit_pose=True)
