"""Reject cycles in the final neutral parameter graph before execution."""

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.scalar import LiteralIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-PARAM-SET-CYCLE", id="TEST-PARAM-SET-CYCLE")
def test_cyclic_batch_rejected_before_backend():
    """Reject a mutually dependent final parameter graph.

    Given: Two independent parameters.
    When: A batch makes each depend on the other.
    Then: Reject the final expression graph, not its intermediate values."""
    length = ParameterIR("length_mm", LiteralIR(250), "mm")
    width = ParameterIR("width_mm", LiteralIR(27), "mm")
    edit = ParameterEditIR((("length_mm", width), ("width_mm", length)))
    with pytest.raises(ForgeError, match="Cyclic parameter edit"):
        ModelIR((Shape3DIR(BoxIR(length, width, 4)),), parameter_edits=(edit,))
