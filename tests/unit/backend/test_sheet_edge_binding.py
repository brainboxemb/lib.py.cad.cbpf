"""Scripted receiver observations for semantic sheet continuation."""

import json
from pathlib import Path
from unittest.mock import Mock

import pytest

from cbpf.backend.solidcraft.executors.topology import TopologyExecutor
from cbpf.backend.solidcraft.translators.sheet_metal import translate_sheet_continuation
from cbpf.ir import ShapeIR
from cbpf.ir.sheet_metal import (
    SheetBaseIR,
    SheetEdgeFlangeIR,
    SheetHemIR,
    SheetRuleIR,
)
from cbpf.ir.sketch import Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Edges, Plane


@pytest.mark.parametrize("stage", [0, 1, 2])
@pytest.mark.verifies("VER-SC-SHEET-EDGE-BINDING", id="TEST-SC-SHEET-EDGE-BINDING")
def test_bind_observed_sheet_edge(stage):
    """Given: Projected native bracket topology from CI 47882099552.
    When: Bind the three original cardinal continuation requests.
    Then: Pick the intended skin/rim edges, excluding thickness edges.
    """
    operation, command_name, faces, edges, points = _stage(stage)
    command, sketch = translate_sheet_continuation(operation)
    assert sketch is None
    command = command.bind("Sheet", None)
    with pytest.raises(ValueError, match="bound"):
        command.to_dict()
    context = _context(faces, edges)
    bound = TopologyExecutor(context).bind_sheet_edges(command, "Sheet")
    wire = bound.to_dict()
    assert wire["command"] == command_name
    assert wire["params"]["body"] == "Sheet"
    assert wire["params"]["edges"] == points
    assert context.session.call.call_count == 2
    assert [call.args for call in context.session.call.call_args_list] == [
        ("execute", {"command": "model.edges", "params": {"body": "Sheet"}}),
        ("execute", {"command": "model.faces", "params": {"body": "Sheet"}}),
    ]
    context.execute.assert_not_called()


@pytest.mark.parametrize(
    "failure",
    [
        "missing",
        "ambiguous",
        "nonexact",
        "unknown",
        "bad_mid",
        "off_edge",
        "duplicate",
        "foreign",
    ],
)
@pytest.mark.verifies(
    "VER-SC-SHEET-EDGE-BINDING", id="TEST-SC-SHEET-EDGE-BINDING-INVALID"
)
def test_sheet_binding_rejects_invalid_observation(failure):
    """Given: A formed receiver with an invalid or ambiguous exact selection.
    When: Attempt the right flange.
    Then: Reject before any native mutation, without guessing another edge.
    """
    operation, _, faces, edges, _ = _stage(1)
    if failure == "missing":
        edges.pop(0)
    elif failure == "ambiguous":
        edges.append({**edges[0], "index": 99, "name": edges[0]["name"] + "~1"})
    elif failure == "nonexact":
        faces[0]["exact"] = False
    elif failure == "unknown":
        faces[0]["name"] = "F2:unknown"
        edges[0]["name"] = "F2:side:l2|F2:unknown"
    elif failure == "bad_mid":
        edges[0]["mid"] = [120, 30, float("nan")]
    elif failure == "off_edge":
        edges[0]["mid"] = [120, 30, 20]
    elif failure == "duplicate":
        edges[1]["index"] = edges[0]["index"]
    command, _ = translate_sheet_continuation(operation)
    context = _context(faces, edges, body="Other" if failure == "foreign" else "Sheet")
    with pytest.raises(ForgeError):
        TopologyExecutor(context).bind_sheet_edges(command.bind("Sheet", None), "Sheet")
    context.execute.assert_not_called()


def _context(faces, edges, body="Sheet"):
    context = Mock()
    context.session.call.side_effect = [
        {"content": [{"type": "text", "text": json.dumps({"body": body, key: value})}]}
        for key, value in (("edges", edges), ("faces", faces))
    ]
    return context


def _stage(stage):
    blank = ShapeIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(120, 60),)),
            SheetRuleIR("Rule", 2, 2),
        ),
        name="Sheet",
    )
    front = Edges.from_anchor(Anchor.TOP + Anchor.FRONT)
    back = Edges.from_anchor(Anchor.TOP + Anchor.BACK)
    long = SheetEdgeFlangeIR(blank, front + back + front, 30)
    first = ShapeIR(long)
    right = SheetEdgeFlangeIR(first, Edges.from_anchor(Anchor.TOP + Anchor.RIGHT), 20)
    end = ShapeIR(right)
    if stage == 0:
        operation, name, points = long, "sheet.flange", [[60, 0, 2], [60, 60, 2]]
    elif stage == 1:
        operation, name, points = right, "sheet.flange", [[120, 30, 2]]
    else:
        hem = SheetHemIR(end, Edges.from_anchor(Anchor.TOP + Anchor.LEFT), 8)
        operation, name, points = hem, "sheet.hem", [[0, 30, 2]]
    path = (
        Path(__file__).resolve().parents[2] / "fixtures" / "s122_bracket_topology.json"
    )
    data = json.loads(path.read_text(encoding="utf-8"))[stage]
    return operation, name, data["faces"], data["edges"], points
