"""Actual sheet bracket source and semantic selector intent."""

import json
from pathlib import Path

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.forge import Forge
from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sheet_metal import SheetBaseIR, SheetEdgeFlangeIR, SheetHemIR

FIXTURE = Path(__file__).resolve().parents[2] / "fixtures" / "s122_bracket.py.txt"


@pytest.mark.parametrize("semantic", [False, True], ids=["fixed", "semantic"])
def test_actual_bracket_selection_intent(tmp_path, semantic):
    """Given: The original catalog bracket with three continuation stages.
    When: Load the fixed or equivalent cardinal selector source.
    Then: Retain the same receiver history and exact ordered selection intent.
    """
    path = _bracket_source(tmp_path, semantic)
    model = Forge().load_file_model(path)
    (root,) = model.objects
    assert isinstance(root, Shape3DIR)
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


@pytest.mark.parametrize(
    "semantic", [False, True, "named"], ids=["fixed", "cardinal", "named"]
)
@pytest.mark.verifies("VER-SC-SHEET-BRACKET-STUB", id="TEST-SC-SHEET-BRACKET-STUB")
def test_actual_bracket_executes_scripted_native(tmp_path, semantic):
    """Given: The retained source and independent fixed-pick native observations.
    When: Execute the fixed and equivalent semantic source through StubConnector.
    Then: The commands agree, with topology reads only for semantic input.
    """
    fixture = _bracket_exchanges(semantic)
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge = Forge()
    forge.configure_backend(backend)
    model = forge.load_file_model(_bracket_source(tmp_path, semantic))
    with forge:
        result = forge.execute(model)
    assert result.simulated
    assert result.created_bodies == ("Sheet",)
    assert result.created_features == (2, 3, 4, 5)
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]


def _bracket_source(tmp_path, semantic):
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
    if semantic == "named":
        source = (
            source.replace(
                "Edges.from_anchor(Anchor.TOP + Anchor.FRONT)"
                " + Edges.from_anchor(Anchor.TOP + Anchor.BACK)",
                'Edges.from_profile("line1", "line3", sides="top")',
            )
            .replace(
                "Anchor.TOP + Anchor.RIGHT",
                'Edges.from_profile("line2", sides="top")',
            )
            .replace(
                "Anchor.TOP + Anchor.LEFT",
                'Edges.from_profile("line4", sides="top")',
            )
        )
    path = tmp_path / "model.py"
    path.write_text(source, encoding="utf-8")
    return path


def _bracket_exchanges(semantic):
    topology = json.loads(
        FIXTURE.with_name("s122_bracket_topology.json").read_text(encoding="utf-8")
    )
    exchanges = [
        {
            "request": {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2025-06-18",
                    "capabilities": {},
                    "clientInfo": {"name": "forge-dev", "version": "0.1.0"},
                },
            },
            "response": {
                "jsonrpc": "2.0",
                "id": 1,
                "result": {"protocolVersion": "2025-06-18"},
            },
        },
        {"request": {"jsonrpc": "2.0", "method": "notifications/initialized"}},
    ]

    def call(command, params, response):
        identity = len(exchanges)
        exchanges.append(
            {
                "request": {
                    "jsonrpc": "2.0",
                    "id": identity,
                    "method": "tools/call",
                    "params": {
                        "name": "execute",
                        "arguments": {"command": command, "params": params},
                    },
                },
                "response": {
                    "jsonrpc": "2.0",
                    "id": identity,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(response)}]
                    },
                },
            }
        )

    for name, value, unit in (
        ("width_mm", 120, "mm"),
        ("depth_mm", 60, "mm"),
        ("thickness_mm", 2, "mm"),
        ("bend_radius_mm", 2, "mm"),
        ("k_factor", 0.44, ""),
        ("long_flange_height_mm", 30, "mm"),
        ("long_flange_angle_deg", 90, "deg"),
        ("end_flange_height_mm", 20, "mm"),
        ("end_flange_angle_deg", 60, "deg"),
        ("hem_length_mm", 8, "mm"),
    ):
        call(
            "parameters.add",
            {"name": name, "expression": value, "unit": unit},
            {"name": name, "value": value, "unit": unit},
        )
    call("sheet.rules", {}, {"rules": [{"rule": {"name": "Steel (mm)"}}]})
    call(
        "sheet.manage_rules",
        {
            "name": "Steel 2mm",
            "thickness": "thickness_mm",
            "bend_radius": "bend_radius_mm",
            "k_factor": "k_factor",
            "active": True,
        },
        {
            "rule": {"name": "Steel 2mm"},
            "values": {"thickness": 2, "bend_radius": 2, "k_factor": 0.44},
            "errors": [],
        },
    )
    call(
        "sketch.create", {"name": "Base", "plane": "XY"}, {"name": "Base", "sketch": 1}
    )
    call(
        "sketch.line",
        {
            "points": [
                [0, 0],
                ["width_mm", 0],
                ["width_mm", "depth_mm"],
                [0, "depth_mm"],
            ],
            "closed": True,
        },
        {"curves": ["l1", "l2", "l3", "l4"], "sketch": {"dof": 0, "solved": True}},
    )
    call("sketch.finish", {}, {"sketch": 1, "profiles": 1})
    call(
        "sheet.flange",
        {"type": "base", "sketch": 1, "rule": "Steel 2mm"},
        _feature_result(2),
    )
    if semantic == "named":
        call("sketch.inspect", {"sketch": 1}, topology[0]["sketch"])
        for key in ("edges", "faces"):
            call(
                f"model.{key}",
                {"body": "Sheet"},
                {"body": "Sheet", key: topology[0][key]},
            )
    stages = (
        (
            "sheet.flange",
            {
                "type": "edge",
                "body": "Sheet",
                "edges": [[60, 0, 2], [60, 60, 2]],
                "height": "long_flange_height_mm",
                "angle": "long_flange_angle_deg",
                "position": "inside",
            },
        ),
        (
            "sheet.flange",
            {
                "type": "edge",
                "body": "Sheet",
                "edges": [[120, 30, 2]],
                "height": "end_flange_height_mm",
                "angle": "end_flange_angle_deg",
                "position": "inside",
            },
        ),
        (
            "sheet.hem",
            {"body": "Sheet", "edges": [[0, 30, 2]], "length": "hem_length_mm"},
        ),
    )
    for feature, (command, params) in enumerate(stages, start=3):
        if semantic:
            observed = topology[feature - 3]
            for key in ("edges", "faces"):
                call(
                    f"model.{key}",
                    {"body": "Sheet"},
                    {"body": "Sheet", key: observed[key]},
                )
        call(command, params, _feature_result(feature))
    return exchanges


def _feature_result(identity):
    return {
        "feature": identity,
        "bodies": ["Sheet"],
        "created_bodies": ["Sheet"] if identity == 2 else [],
        "changed_bodies": [] if identity == 2 else ["Sheet"],
        "removed_bodies": [],
    }
