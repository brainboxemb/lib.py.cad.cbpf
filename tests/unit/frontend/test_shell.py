"""Public shell authoring and validation without a backend."""

import pytest

from cbpf import Box, Edges, Faces, ForgeError, Parameter
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-SHELL-FRONTEND-INTENT", id="TEST-SHELL-FRONTEND-INTENT")
def test_shell_preserves_source_and_symbolic_thickness():
    """Preserve shell ownership and symbolic wall intent.

    Given: A named Box and a named wall parameter with two open faces.
    When: The frontend constructs the ShellIR.
    Then: The exact source identity and named parameter are retained.
    """
    source = Box(80, 50, 30, name="Tray")
    result = source.shell(Parameter("wall_mm", 2), open=[Faces.TOP, Faces.BOTTOM])
    model = ModelIR((result.to_ir(),))
    assert model.parameters[0].name == "wall_mm"
    assert result.to_ir().geometry.source is source.to_ir()


@pytest.mark.parametrize(
    "opening", [[], (), [Faces.TOP, Faces.TOP], "top", Faces.INNER_BOTTOM]
)
@pytest.mark.verifies("VER-SHELL-INVALID-OPENING", id="TEST-SHELL-INVALID-OPENING")
def test_invalid_shell_opening(opening):
    """Reject missing, duplicate and untyped openings.

    Given: An invalid opening selector.
    When: The public shell operation is authored.
    Then: ForgeError prevents invalid IR from reaching a backend.
    """
    with pytest.raises(ForgeError):
        Box(80, 50, 30).shell(2, open=opening)


@pytest.mark.parametrize("thickness", [0, -1, True])
@pytest.mark.verifies("VER-SHELL-INVALID-THICKNESS", id="TEST-SHELL-INVALID-THICKNESS")
def test_invalid_shell_thickness(thickness):
    """Reject nonpositive and boolean wall dimensions.

    Given: Zero, negative or boolean wall thickness.
    When: The frontend constructs the shell.
    Then: ForgeError is raised before the model reaches a backend.
    """
    with pytest.raises(ForgeError):
        Box(80, 50, 30).shell(thickness)


@pytest.mark.verifies("VER-SHELL-PAIR-INTENT", id="TEST-SHELL-PAIR-INTENT")
def test_shell_relative_edge_pair_is_explicit():
    """Given: Outer back and top opening rim selectors.
    When: Construct their shared edge without a backend edge index.
    Then: The pair is retained and cannot be used as a cardinal-only group.
    """
    pair = Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP)
    assert pair.kind == "pair"
    assert pair.faces == (Faces.OUTER_BACK, Faces.RIM_TOP)
    with pytest.raises(ForgeError):
        Edges.between(Faces.OUTER_BACK, "rim")
    with pytest.raises(ForgeError):
        Edges.from_faces(Faces.INNER_BOTTOM)
