"""Actual sheet bracket source and semantic selector intent."""

from pathlib import Path

import pytest

from cbpf.forge import Forge
from cbpf.ir.shape import ShapeIR
from cbpf.ir.sheet_metal import SheetBaseIR, SheetEdgeFlangeIR, SheetHemIR

FIXTURE = Path(__file__).resolve().parents[2] / "fixtures" / "s122_bracket.py.txt"


@pytest.mark.parametrize("semantic", [False, True], ids=["fixed", "semantic"])
def test_actual_bracket_selection_intent(tmp_path, semantic):
    """Given: The original catalog bracket with three continuation stages.
    When: Load the fixed or equivalent cardinal selector source.
    Then: Retain the same receiver history and exact ordered selection intent.
    """
    source = FIXTURE.read_text(encoding="utf-8")
    if semantic:
        source = (
            source.replace(
                "from cbpf import Polygon2D, Sketch",
                "from cbpf import Anchor, Edges, Polygon2D, Sketch",
            )
            .replace(
                "edges=[(60, 0, 2), (60, 60, 2)]",
                "edges=Edges.from_anchor(Anchor.TOP + Anchor.FRONT)"
                " + Edges.from_anchor(Anchor.TOP + Anchor.BACK)",
            )
            .replace(
                "edges=[(120, 30, 2)]",
                "edges=Anchor.TOP + Anchor.RIGHT",
            )
            .replace(
                "edges=[(0, 30, 2)]",
                "edges=Anchor.TOP + Anchor.LEFT",
            )
        )
    path = tmp_path / "model.py"
    path.write_text(source, encoding="utf-8")
    model = Forge().load_file_model(path)
    (root,) = model.objects
    assert isinstance(root, ShapeIR)
    hem = root.geometry
    assert isinstance(hem, SheetHemIR)
    end = hem.source.geometry
    assert isinstance(end, SheetEdgeFlangeIR)
    long = end.source.geometry
    assert isinstance(long, SheetEdgeFlangeIR)
    assert isinstance(long.source.geometry, SheetBaseIR)
    if semantic:
        expected = (
            {
                "kind": "union",
                "faces": [],
                "points": [],
                "members": [
                    {"kind": "pair", "faces": ["top", "front"], "points": []},
                    {"kind": "pair", "faces": ["top", "back"], "points": []},
                ],
            },
            {"kind": "pair", "faces": ["top", "right"], "points": []},
            {"kind": "pair", "faces": ["top", "left"], "points": []},
        )
    else:
        expected = (
            [[60, 0, 2], [60, 60, 2]],
            [[120, 30, 2]],
            [[0, 30, 2]],
        )
    assert (
        tuple(operation.to_dict()["edges"] for operation in (long, end, hem))
        == expected
    )
    assert {parameter.name for parameter in model.parameters} >= {
        "width_mm",
        "depth_mm",
        "thickness_mm",
    }
