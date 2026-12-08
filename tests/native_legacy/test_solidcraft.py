import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from forge_dev_tools.native_batch import native_command

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("case", "example", "volume", "minimum", "maximum", "count"),
    [
        ("single_box", "model.py", 24000, (-30, -20, -5), (30, 20, 5), 1),
        (
            "rotate_shape",
            "rotate_shape/model.py",
            24000 - 160 * math.pi,
            (-20, -30, -5),
            (20, 30, 5),
            3,
        ),
        (
            "rotate_hole_probe",
            "rotate_hole_probe/model.py",
            24000 - 160 * math.pi,
            (-20, -30, -5),
            (20, 30, 5),
            4,
        ),
        (
            "rotate_anchor",
            "rotate_anchor/model.py",
            6000,
            (100, -10, -10),
            (130, 10, 0),
            2,
        ),
        (
            "rotate_45",
            "rotate_45/model.py",
            6000,
            (-15 / math.sqrt(2), -15 / math.sqrt(2), -15),
            (15 / math.sqrt(2), 15 / math.sqrt(2), 15),
            2,
        ),
        (
            "rotate_chain",
            "rotate_chain/model.py",
            6000,
            (35, -5, -10),
            (65, 5, 10),
            4,
        ),
        ("move", "move/model.py", 500, (-2, -7, 4), (8, 3, 9), 1),
        ("join", "join/model.py", 3700, (-10, -10, -2.5), (10, 10, 10.5), 2),
        (
            "overlapping_join",
            "overlapping_join/model.py",
            25000,
            (-30, -20, -7.5),
            (30, 20, 7.5),
            2,
        ),
        (
            "triple_join",
            "triple_join/model.py",
            8200,
            (-15, -15, -2.5),
            (15, 15, 15.5),
            3,
        ),
        (
            "moved_join",
            "moved_join/model.py",
            8200,
            (-13, -15, -2.5),
            (17, 15, 15.5),
            4,
        ),
        (
            "absolute_composite",
            "absolute_composite/model.py",
            8200,
            (-3, -15, 20),
            (27, 15, 38),
            4,
        ),
        (
            "move_cut_move",
            "move_cut_move/model.py",
            24500,
            (-20, -16, -5),
            (40, 24, 10),
            5,
        ),
        (
            "moved_composite_tool",
            "moved_composite_tool/model.py",
            6000,
            (-10, -10, -5),
            (20, 10, 5),
            5,
        ),
        (
            "on_top",
            "on_top/model.py",
            24000 + 320 * math.pi,
            (-30, -20, -5),
            (30, 20, 25),
            2,
        ),
        (
            "on_center",
            "on_center/model.py",
            24000 + 320 * math.pi,
            (-30, -20, -5),
            (30, 20, 25),
            2,
        ),
        (
            "on_side",
            "on_side/model.py",
            24000 + 320 * math.pi,
            (-30, -20, -5),
            (50, 20, 5),
            2,
        ),
        (
            "align_top",
            "align_top/model.py",
            16000,
            (30, -15, -15),
            (50, 25, 5),
            1,
        ),
        (
            "attach_side",
            "attach_side/model.py",
            24000 + 320 * math.pi,
            (-30, -20, -5),
            (50, 20, 5),
            2,
        ),
        (
            "attach_top",
            "attach_top/model.py",
            24000 + 500 * math.pi,
            (-27, -16, 0),
            (33, 24, 30),
            2,
        ),
        (
            "attach_cut",
            "attach_cut/model.py",
            24000 - 160 * math.pi,
            (-30, -20, -5),
            (30, 20, 5),
            2,
        ),
        (
            "cut",
            "cut/model.py",
            22000,
            (-30, -20, -5),
            (30, 20, 5),
            2,
        ),
        (
            "intersect",
            "intersect/model.py",
            2000,
            (-10, -5, -5),
            (10, 5, 5),
            2,
        ),
        (
            "moved_cut",
            "moved_cut/model.py",
            22000,
            (-30, -20, -5),
            (30, 20, 5),
            2,
        ),
        (
            "nested_cut",
            "nested_cut/model.py",
            24500,
            (-30, -20, -5),
            (30, 20, 10),
            3,
        ),
        (
            "composite_intersect",
            "composite_intersect/model.py",
            6000,
            (-15, -10, -5),
            (15, 10, 5),
            4,
        ),
        (
            "unchanged_cut",
            "unchanged_cut/model.py",
            24000,
            (-30, -20, -5),
            (30, 20, 5),
            2,
        ),
        (
            "containing_intersect",
            "containing_intersect/model.py",
            24000,
            (-30, -20, -5),
            (30, 20, 5),
            2,
        ),
        (
            "cylinder_z",
            "cylinder_z/model.py",
            500 * math.pi,
            (-5, -5, -10),
            (5, 5, 10),
            1,
        ),
        (
            "cylinder_x",
            "cylinder_x/model.py",
            500 * math.pi,
            (-10, -5, -5),
            (10, 5, 5),
            1,
        ),
        (
            "cylinder_y",
            "cylinder_y/model.py",
            500 * math.pi,
            (-5, -10, -5),
            (5, 10, 5),
            1,
        ),
        (
            "cylinder_diagonal",
            "cylinder_diagonal/model.py",
            500 * math.pi,
            (-10.606601717798213, -10.606601717798213, -5),
            (10.606601717798213, 10.606601717798213, 5),
            1,
        ),
        (
            "cylinder_scaled",
            "cylinder_scaled/model.py",
            500 * math.pi,
            (-10.606601717798213, -10.606601717798213, -5),
            (10.606601717798213, 10.606601717798213, 5),
            1,
        ),
        (
            "cylinder_arbitrary",
            "cylinder_arbitrary/model.py",
            500 * math.pi,
            (-7.490732977421401, -9.57099611189107, -11.005908780708715),
            (7.490732977421401, 9.57099611189107, 11.005908780708715),
            1,
        ),
        (
            "cylinder_negative",
            "cylinder_negative/model.py",
            500 * math.pi,
            (-5, -5, -10),
            (5, 5, 10),
            1,
        ),
        (
            "sphere",
            "sphere/model.py",
            4000 * math.pi / 3,
            (-10, -10, -10),
            (10, 10, 10),
            1,
        ),
        (
            "moved_sphere",
            "moved_sphere/model.py",
            4000 * math.pi / 3,
            (-7, -12, -4),
            (13, 8, 16),
            1,
        ),
        (
            "round_through_hole",
            "round_through_hole/model.py",
            24000 - 250 * math.pi,
            (-30, -20, -5),
            (30, 20, 5),
            2,
        ),
        (
            "round_boss",
            "round_boss/model.py",
            24000 + 375 * math.pi,
            (-30, -20, -5),
            (30, 20, 20),
            2,
        ),
        (
            "curved_intersect",
            "curved_intersect/model.py",
            2750 * math.pi / 3,
            (-10, -10, -5),
            (10, 10, 5),
            2,
        ),
        (
            "anchor_corner",
            "anchor_corner/model.py",
            24000,
            (0, 0, 0),
            (60, 40, 10),
            1,
        ),
        (
            "anchored_cylinder",
            "anchored_cylinder/model.py",
            500 * math.pi,
            (-10, -5, 0),
            (10, 5, 10),
            1,
        ),
        (
            "absolute_box",
            "absolute_box/model.py",
            24000,
            (-30, -20, 20),
            (30, 20, 30),
            1,
        ),
        (
            "absolute_sphere",
            "absolute_sphere/model.py",
            4000 * math.pi / 3,
            (-5, -4, 0),
            (15, 16, 20),
            1,
        ),
    ],
    # Retain exact pre-split S93 collection IDs, including positional suffixes.
    ids=[
        "single_box-model.py-24000-minimum0-maximum0-1",
        "rotate_shape-rotate_shape/model.py-23497.345175425635-minimum1-maximum1-3",
        "rotate_hole_probe-rotate_hole_probe/model.py-23497.345175425635-minimum2-maximum2-4",
        "rotate_anchor-rotate_anchor/model.py-6000-minimum3-maximum3-2",
        "rotate_45-rotate_45/model.py-6000-minimum4-maximum4-2",
        "rotate_chain-rotate_chain/model.py-6000-minimum5-maximum5-4",
        "move-move/model.py-500-minimum11-maximum11-1",
        "join-join/model.py-3700-minimum12-maximum12-2",
        "overlapping_join-overlapping_join/model.py-25000-minimum13-maximum13-2",
        "triple_join-triple_join/model.py-8200-minimum14-maximum14-3",
        "moved_join-moved_join/model.py-8200-minimum15-maximum15-4",
        "absolute_composite-absolute_composite/model.py-8200-minimum16-maximum16-4",
        "move_cut_move-move_cut_move/model.py-24500-minimum17-maximum17-5",
        "moved_composite_tool-moved_composite_tool/model.py-6000-minimum18-maximum18-5",
        "on_top-on_top/model.py-25005.309649148734-minimum19-maximum19-2",
        "on_center-on_center/model.py-25005.309649148734-minimum20-maximum20-2",
        "on_side-on_side/model.py-25005.309649148734-minimum21-maximum21-2",
        "align_top-align_top/model.py-16000-minimum22-maximum22-1",
        "attach_side-attach_side/model.py-25005.309649148734-minimum23-maximum23-2",
        "attach_top-attach_top/model.py-25570.796326794898-minimum24-maximum24-2",
        "attach_cut-attach_cut/model.py-23497.345175425635-minimum25-maximum25-2",
        "cut-cut/model.py-22000-minimum26-maximum26-2",
        "intersect-intersect/model.py-2000-minimum27-maximum27-2",
        "moved_cut-moved_cut/model.py-22000-minimum28-maximum28-2",
        "nested_cut-nested_cut/model.py-24500-minimum29-maximum29-3",
        "composite_intersect-composite_intersect/model.py-6000-minimum30-maximum30-4",
        "unchanged_cut-unchanged_cut/model.py-24000-minimum31-maximum31-2",
        "containing_intersect-containing_intersect/model.py-24000-minimum32-maximum32-2",
        "cylinder_z-cylinder_z/model.py-1570.7963267948965-minimum33-maximum33-1",
        "cylinder_x-cylinder_x/model.py-1570.7963267948965-minimum34-maximum34-1",
        "cylinder_y-cylinder_y/model.py-1570.7963267948965-minimum35-maximum35-1",
        "cylinder_diagonal-cylinder_diagonal/model.py-1570.7963267948965-minimum36-maximum36-1",
        "cylinder_scaled-cylinder_scaled/model.py-1570.7963267948965-minimum37-maximum37-1",
        "cylinder_arbitrary-cylinder_arbitrary/model.py-1570.7963267948965-minimum38-maximum38-1",
        "cylinder_negative-cylinder_negative/model.py-1570.7963267948965-minimum39-maximum39-1",
        "sphere-sphere/model.py-4188.790204786391-minimum40-maximum40-1",
        "moved_sphere-moved_sphere/model.py-4188.790204786391-minimum41-maximum41-1",
        "round_through_hole-round_through_hole/model.py-23214.601836602553-minimum42-maximum42-2",
        "round_boss-round_boss/model.py-25178.09724509617-minimum43-maximum43-2",
        "curved_intersect-curved_intersect/model.py-2879.7932657906435-minimum44-maximum44-2",
        "anchor_corner-anchor_corner/model.py-24000-minimum45-maximum45-1",
        "anchored_cylinder-anchored_cylinder/model.py-1570.7963267948965-minimum46-maximum46-1",
        "absolute_box-absolute_box/model.py-24000-minimum47-maximum47-1",
        "absolute_sphere-absolute_sphere/model.py-4188.790204786391-minimum48-maximum48-1",
    ],
)
def test_real_solidcraft_shape(case, example, volume, minimum, maximum, count) -> None:
    _verify_shape_example(case, example, volume, minimum, maximum, count)


@pytest.mark.parametrize(
    ("case", "example", "volume", "minimum", "maximum", "count"),
    [
        (
            "mirror_xy",
            "mirror_xy/model.py",
            6000,
            (7, 8, -35),
            (17, 28, -5),
            3,
        ),
        (
            "mirror_xz",
            "mirror_xz/model.py",
            6000,
            (7, -28, 5),
            (17, -8, 35),
            3,
        ),
        (
            "mirror_move",
            "mirror_move/model.py",
            6000,
            (-12, 8, 5),
            (-2, 28, 35),
            4,
        ),
        (
            "mirror_shape",
            "mirror_shape/model.py",
            24000 - 160 * math.pi,
            (-30, -20, -5),
            (30, 20, 5),
            4,
        ),
        (
            "mirror_hole_probe",
            "mirror_hole_probe/model.py",
            24000 - 160 * math.pi,
            (-30, -20, -5),
            (30, 20, 5),
            5,
        ),
    ],
    # Retain exact pre-split S93 collection IDs, including positional suffixes.
    ids=[
        "mirror_xy-mirror_xy/model.py-6000-minimum6-maximum6-3",
        "mirror_xz-mirror_xz/model.py-6000-minimum7-maximum7-3",
        "mirror_move-mirror_move/model.py-6000-minimum8-maximum8-4",
        "mirror_shape-mirror_shape/model.py-23497.345175425635-minimum9-maximum9-4",
        "mirror_hole_probe-mirror_hole_probe/model.py-23497.345175425635-minimum10-maximum10-5",
    ],
)
@pytest.mark.verifies(
    "VER-SC-BMIRROR-NATIVE-EXAMPLES", id="TEST-SC-BMIRROR-NATIVE-EXAMPLES"
)
def test_real_solidcraft_mirror(case, example, volume, minimum, maximum, count) -> None:
    """Run only the existing five body mirror examples with unchanged proofs."""
    _verify_shape_example(case, example, volume, minimum, maximum, count)


def _verify_shape_example(case, example, volume, minimum, maximum, count) -> None:
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    output = evidence / "examples" / case
    output.mkdir(parents=True, exist_ok=True)
    command = native_command(output)
    forge = Forge()
    ir = forge.load_file_model(STEP / "examples" / example)
    (output / "ir.json").write_text(
        json.dumps(ir.to_dict(), indent=2), encoding="utf-8"
    )
    backend = SolidCraftBackend(command, workspace=output)
    design = output / "model.sc"
    # One explicit public save witness is sufficient for this example family.
    retain_design = case == "single_box"
    preview = output / "preview.png"
    execution = {"status": "failed", "backend": "solidcraft", "ir_object_index": 0}
    forge.configure_backend(backend)
    try:
        with forge as active:
            result = active.execute(ir)
            assert not result.simulated
            execution.update(
                execution_id=result.execution_id, status="passed", simulated=False
            )
            assert not design.exists()
            assert not preview.exists()
            assert not (output / "execution.json").exists()
            names = [
                item["request"]["params"]["name"]
                for item in backend.trace
                if item.get("request", {}).get("method") == "tools/call"
            ]
            assert names == ["execute"] * count
            bodies = active.measure()
            if retain_design:
                active.save(design)
            active.screenshot(preview, width=720, height=540)
    finally:
        execution.update(
            translated_commands=[item.to_dict() for item in backend.last_commands],
            command_types=[type(item).__name__ for item in backend.last_commands],
            session_evidence="session.json",
        )
        (output / "execution.json").write_text(
            json.dumps(execution, indent=2), encoding="utf-8"
        )
        (output / "session.json").write_text(
            json.dumps(backend.trace, indent=2), encoding="utf-8"
        )
        (output / "session.md").write_text(
            _session_markdown(backend.trace), encoding="utf-8"
        )
        (output / "solidcraft.stderr.log").write_text(backend.stderr, encoding="utf-8")
    body = bodies[0]
    checks = {
        "body_count": len(bodies) == 1,
        "closed": body.closed,
        "created_identity": result.created_bodies == (body.name,),
        "volume_mm3": body.volume_mm3 == pytest.approx(volume, abs=1e-5),
        "minimum": body.minimum == pytest.approx(minimum, abs=1e-6),
        "maximum": body.maximum == pytest.approx(maximum, abs=1e-6),
    }
    verification = {
        "execution_id": result.execution_id,
        "expected": {
            "body_count": 1,
            "closed": True,
            "volume_mm3": volume,
            "minimum": list(minimum),
            "maximum": list(maximum),
        },
        "observed": {"body_count": len(bodies), **asdict(body)},
        "tolerances": {"volume_mm3": 1e-5, "coordinates_mm": 1e-6},
        "checks": checks,
        "result": "passed" if all(checks.values()) else "failed",
    }
    (output / "verification.json").write_text(
        json.dumps(verification, indent=2), encoding="utf-8"
    )
    execution = json.loads((output / "execution.json").read_text(encoding="utf-8"))
    expected_types = {
        "cylinder_z": ["CylinderCommand"],
        "cylinder_x": ["CylinderCommand"],
        "cylinder_y": ["CylinderCommand"],
        "cylinder_diagonal": ["CylinderCommand"],
        "cylinder_scaled": ["CylinderCommand"],
        "cylinder_arbitrary": ["CylinderCommand"],
        "cylinder_negative": ["CylinderCommand"],
        "sphere": ["SphereCommand"],
        "moved_sphere": ["SphereCommand"],
        "round_through_hole": ["BoxCommand", "CylinderCommand"],
        "rotate_shape": ["BoxCommand", "CylinderCommand", "RotateCommand"],
        "rotate_hole_probe": [
            "BoxCommand",
            "CylinderCommand",
            "RotateCommand",
            "CylinderCommand",
        ],
        "rotate_anchor": ["BoxCommand", "RotateCommand"],
        "rotate_45": ["BoxCommand", "RotateCommand"],
        "rotate_chain": ["BoxCommand", "RotateCommand", "RotateCommand", "MoveCommand"],
        "mirror_xy": ["BoxCommand", "MirrorCommand", "RemoveCommand"],
        "mirror_xz": ["BoxCommand", "MirrorCommand", "RemoveCommand"],
        "mirror_move": ["BoxCommand", "MirrorCommand", "RemoveCommand", "MoveCommand"],
        "mirror_shape": [
            "BoxCommand",
            "CylinderCommand",
            "MirrorCommand",
            "RemoveCommand",
        ],
        "mirror_hole_probe": [
            "BoxCommand",
            "CylinderCommand",
            "MirrorCommand",
            "RemoveCommand",
            "CylinderCommand",
        ],
        "round_boss": ["BoxCommand", "CylinderCommand"],
        "curved_intersect": ["CylinderCommand", "SphereCommand"],
        "anchored_cylinder": ["CylinderCommand"],
        "absolute_sphere": ["SphereCommand"],
        "on_top": ["BoxCommand", "CylinderCommand"],
        "on_center": ["BoxCommand", "CylinderCommand"],
        "on_side": ["BoxCommand", "CylinderCommand"],
        "attach_side": ["BoxCommand", "CylinderCommand"],
        "attach_top": ["BoxCommand", "CylinderCommand"],
        "attach_cut": ["BoxCommand", "CylinderCommand"],
        "moved_join": ["BoxCommand", "BoxCommand", "BoxCommand", "MoveCommand"],
        "absolute_composite": [
            "BoxCommand",
            "BoxCommand",
            "BoxCommand",
            "MoveCommand",
        ],
        "move_cut_move": [
            "BoxCommand",
            "BoxCommand",
            "MoveCommand",
            "BoxCommand",
            "MoveCommand",
        ],
        "moved_composite_tool": [
            "BoxCommand",
            "BoxCommand",
            "BoxCommand",
            "MoveCommand",
            "CombineCommand",
        ],
    }.get(case, ["BoxCommand"] * count)
    if case.startswith("rotate_"):
        assert len(result.created_features) == (2 if case == "rotate_chain" else 1)
    if case.startswith("mirror_"):
        assert len(result.created_features) == 2
    if case == "composite_intersect":
        expected_types[-1] = "CombineCommand"
    assert execution["command_types"] == expected_types
    trace = json.loads((output / "session.json").read_text(encoding="utf-8"))
    sent = [
        item["request"]["params"]["arguments"]
        for item in trace
        if item.get("request", {}).get("params", {}).get("name") == "execute"
    ]
    assert sent == execution["translated_commands"]
    if case in {"triple_join", "moved_join"}:
        params = [item["params"] for item in sent[:3]]
        assert [p["operation"] for p in params] == ["new", "join", "join"]
        expected_lengths = [30, 20, 10] if case == "triple_join" else [20, 10, 30]
        assert [p["length"] for p in params] == expected_lengths
        if case == "moved_join":
            assert [p["corner"] for p in params] == [
                [-10, -10, 2.5],
                [-5, -5, 10.5],
                [-15, -15, -2.5],
            ]
            assert sent[3] == {
                "command": "solid.move",
                "params": {"bodies": params[2]["targets"], "translate": [2, 0, 0]},
            }
    if case == "absolute_composite":
        assert [item["params"]["length"] for item in sent[:3]] == [20, 10, 30]
        assert sent[3] == {
            "command": "solid.move",
            "params": {
                "bodies": sent[2]["params"]["targets"],
                "translate": [12, 0, 22.5],
            },
        }
    if case in {"attach_side", "attach_top", "attach_cut"}:
        params = sent[1]["params"]
        expected = {
            "attach_side": ([30, 0, 0], [1, 0, 0], "join"),
            "attach_top": ([3, 4, 10], [0, 0, 1], "join"),
            "attach_cut": ([0, 0, 20], [0, 0, -1], "cut"),
        }[case]
        assert params["base"] == pytest.approx(expected[0])
        assert params["axis"] == pytest.approx(expected[1])
        assert params["operation"] == expected[2]
        response = next(
            item["response"]
            for item in trace
            if item.get("response", {}).get("id") == 2
        )
        observed = json.loads(response["result"]["content"][0]["text"])
        assert params["targets"] == observed["created_bodies"]
    if case == "move_cut_move":
        assert [item["command"] for item in sent] == [
            "solid.box",
            "solid.box",
            "solid.move",
            "solid.box",
            "solid.move",
        ]
        assert sent[2]["params"]["bodies"] == sent[3]["params"]["targets"]
        assert sent[4]["params"]["bodies"] == sent[3]["params"]["targets"]
    if case == "moved_composite_tool":
        assert sent[3]["params"]["bodies"] == sent[4]["params"]["tools"]
    requests = [item["request"] for item in trace if "request" in item]
    responses = [item["response"] for item in trace if "response" in item]
    assert [item["id"] for item in requests if "id" in item] == [
        item["id"] for item in responses
    ]
    expected_tools = ["execute"] * count + ["measure"]
    if retain_design:
        expected_tools.append("save")
    expected_tools.append("screenshot")
    assert [
        item["params"]["name"] for item in requests if item["method"] == "tools/call"
    ] == expected_tools
    assert all(checks.values()), verification
    if retain_design:
        assert design.stat().st_size > 0
    else:
        assert not design.exists()
    assert preview.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")


def _session_markdown(trace: tuple[dict, ...]) -> str:
    lines = ["# SolidCraft session", "", "Complete payloads: session.json.", ""]
    for index, item in enumerate(trace, 1):
        direction, payload = next(iter(item.items()))
        # Keep the original reply in session.json; avoid repeating image data.
        readable = json.loads(json.dumps(payload))
        for content in readable.get("result", {}).get("content", []):
            if content.get("type") == "image" and "data" in content:
                content["data"] = "<base64 image; see session.json>"
        lines.extend(
            [
                f"## {index}. {direction.title()} (ID {payload.get('id', '—')})",
                "",
                "```json",
                json.dumps(readable, indent=2),
                "```",
                "",
            ]
        )
    return "\n".join(lines)
