import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("case", "example", "volume", "minimum", "maximum", "count"),
    [
        ("single_box", "model.py", 24000, (-30, -20, -5), (30, 20, 5), 1),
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
        ("moved_join", "moved_join/model.py", 4200, (-8, -10, -2.5), (12, 10, 15.5), 3),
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
    ],
)
def test_real_solidcraft_shape(case, example, volume, minimum, maximum, count) -> None:
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text(encoding="utf-8"))
    output = evidence / "examples" / case
    output.mkdir(parents=True, exist_ok=True)
    command = (
        "docker",
        "run",
        "--rm",
        "-i",
        "--network",
        "none",
        "--user",
        f"{os.getuid()}:{os.getgid()}",
        "-e",
        "HOME=/tmp",
        "-v",
        f"{output}:{output}",
        runtime["image_id"],
        "solidcraft-cli",
    )
    forge = Forge()
    ir = forge.load_model(STEP / "examples" / example)
    (output / "ir.json").write_text(
        json.dumps(ir.to_dict(), indent=2), encoding="utf-8"
    )
    backend = SolidCraftBackend(command, workspace=output)
    design = output / "model.sc"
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
    expected_types = ["BoxCommand"] * count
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
    requests = [item["request"] for item in trace if "request" in item]
    responses = [item["response"] for item in trace if "response" in item]
    assert [item["id"] for item in requests if "id" in item] == [
        item["id"] for item in responses
    ]
    assert [
        item["params"]["name"] for item in requests if item["method"] == "tools/call"
    ] == ["execute"] * count + ["measure", "save", "screenshot"]
    assert all(checks.values()), verification
    assert design.stat().st_size > 0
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
