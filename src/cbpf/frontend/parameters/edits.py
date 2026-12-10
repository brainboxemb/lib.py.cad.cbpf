"""Convert authored set calls to neutral, ordered parameter edit batches."""

from cbpf.frontend.authoring import require_final_parameter_edit
from cbpf.frontend.parameters.expressions import Expression, Scalar
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.scalar import LiteralIR


def parameter_edit(target: object, changes: dict[str, Scalar]) -> ParameterEditIR:
    """Preserve exact symbolic values without native calls or Python mutation."""
    require_final_parameter_edit(target)
    return ParameterEditIR(
        tuple(
            (name, value.ir if isinstance(value, Expression) else LiteralIR(value))
            for name, value in changes.items()
        )
    )
