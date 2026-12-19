"""Backend-neutral model root."""

from dataclasses import InitVar, dataclass, field

from cbpf.ir.automatic_patterns import automatic_pattern_configuration
from cbpf.ir.component import (
    ComponentIR,
    JointIR,
    OwnerObject,
    PlacementIR,
    owner_dict,
    validate_owner,
)
from cbpf.ir.configuration import ConfigurationIR
from cbpf.ir.drawing import DrawingIR, invalid_drawing
from cbpf.ir.exploded_view import ExplodedViewIR, validate_exploded_views
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import (
    ParameterEditIR,
    invalid_edit,
    resolve_parameter_edits,
)
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.shape import Shape3DIR


@dataclass(frozen=True)
class ModelIR:
    """Ordered immutable collection of model geometry and placement actions."""

    objects: tuple[OwnerObject, ...]

    configuration: ConfigurationIR | None = None

    drawings: tuple[DrawingIR, ...] = ()

    parameter_edits: tuple[ParameterEditIR, ...] = ()

    exploded_views: tuple[ExplodedViewIR, ...] = ()
    active_exploded_view: str | None = None

    _resolve_automatic_patterns: InitVar[bool] = True

    parameters: tuple[ParameterIR, ...] = field(init=False, default=())
    parameter_edit_values: tuple[tuple[tuple[str, float], ...], ...] = field(
        init=False, default=(), repr=False, compare=False
    )

    def __post_init__(self, _resolve_automatic_patterns: bool) -> None:
        """Validate local identities recursively before execution."""
        validate_owner(self.objects)
        validate_exploded_views(
            self.objects, self.exploded_views, self.active_exploded_view
        )
        sources: dict[str, ParameterIR] = {}
        parameters = resolve_parameters(self.objects, sources=sources)
        object.__setattr__(self, "parameters", parameters)
        if _resolve_automatic_patterns:
            config = automatic_pattern_configuration(self.objects, self.configuration)
            object.__setattr__(self, "configuration", config)
        if self.configuration is not None:
            self.configuration.validate(self.objects, sources)
        if self.parameter_edits:
            roots = tuple(
                obj
                for obj in self.objects
                if not isinstance(obj, (PlacementIR, JointIR))
            )
            if len(roots) != 1 or not isinstance(roots[0], (Shape3DIR, ComponentIR)):
                raise invalid_edit("Set parameters on one final body or component.")
            if self.configuration is not None and not self.configuration.switches:
                raise invalid_edit("Combining configuration rows and set is deferred.")
            parameters, values = resolve_parameter_edits(
                self.objects, self.parameter_edits
            )
            object.__setattr__(self, "parameters", parameters)
            object.__setattr__(self, "parameter_edit_values", values)
        names: set[str] = set()
        stems: set[str] = set()
        for drawing in self.drawings:
            if not isinstance(drawing, DrawingIR) or not any(
                drawing.target is obj for obj in self.objects
            ):
                raise invalid_drawing("Drawing target must be an exact final root.")
            if drawing.name in names or drawing.artifact_stem in stems:
                raise invalid_drawing("Duplicate drawing name or artifact path.")
            names.add(drawing.name)
            stems.add(drawing.artifact_stem)

    @classmethod
    def for_local_plan(cls, objects: tuple[OwnerObject, ...]) -> "ModelIR":
        """Project validated geometry without deriving document-level switches."""
        return cls(objects, _resolve_automatic_patterns=False)

    def to_dict(self) -> dict[str, object]:
        """Return inspection data with owner-local references."""
        result: dict[str, object] = {
            "type": "model",
            "objects": owner_dict(self.objects),
        }
        if self.parameters:
            result["parameters"] = [
                parameter.to_dict() for parameter in self.parameters
            ]
        if self.configuration is not None:
            result["configuration"] = self.configuration.to_dict(self.objects)
        if self.parameter_edits:
            result["parameter_edits"] = [
                edit.to_dict() for edit in self.parameter_edits
            ]
        if self.drawings:
            indices = {id(obj): index for index, obj in enumerate(self.objects)}
            result["drawings"] = [
                drawing.to_dict(indices[id(drawing.target)])
                for drawing in self.drawings
            ]
        if self.exploded_views:
            result["exploded_views"] = [
                view.to_dict(self.objects) for view in self.exploded_views
            ]
            result["active_exploded_view"] = self.active_exploded_view
        return result
