"""Native consumer Wall Hook topology regression (catalog #349)."""

import json
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_wall_hook_numbered_native_adjacency():
    output, command = _runtime("consumer_wall_hook")
    source = Path(__file__).parent / "fixtures" / "wall_hook.py"
    forge = Forge()
    model = forge.load_file_model(source)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(model)
            assert not result.simulated
            (before,) = forge.measure()
            assert before.closed
            assert before.minimum == pytest.approx((0, -7.5, 0), abs=1e-6)
            assert before.maximum == pytest.approx((32, 7.5, 57), abs=1e-6)
            # Independent production STL volume is diagnostic, not exact BRep.
            assert before.volume_mm3 == pytest.approx(10143.69471677, abs=2)
            commands = [c.to_dict() for c in backend.last_commands]
            assert sum(c["command"] == "solid.fillet" for c in commands) == 2
            (chamfer,) = [c for c in commands if c["command"] == "solid.chamfer"]
            assert sum(c["command"] == "solid.hole" for c in commands) == 4
            _verify_perimeter(backend, chamfer)
            forge.save(design)
            forge.screenshot(output / "preview.png")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            (saved,) = fresh.measure()
            assert saved.volume_mm3 == pytest.approx(before.volume_mm3)
            for value in (1.2, 1.5):
                changed = _query(
                    reopened,
                    "parameters.change",
                    {"name": "face_chamfer_mm", "expression": value},
                )
                assert changed["errors"] == []
                (edited,) = fresh.measure()
                assert edited.closed
                if value == 1.2:
                    assert edited.volume_mm3 > saved.volume_mm3
                else:
                    assert edited.volume_mm3 == pytest.approx(saved.volume_mm3)
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _verify_perimeter(backend, chamfer):
    # Recover the observed pre-chamfer edges, without using the selector
    # implementation as the expected-value oracle.
    requests = {}
    edges = None
    for entry in backend.trace:
        if "request" in entry:
            request = entry["request"]
            arguments = request.get("params", {}).get("arguments", {})
            if arguments.get("command") == "solid.chamfer":
                break
            if arguments.get("command") == "model.edges":
                requests[request["id"]] = arguments
        elif "response" in entry:
            response = entry["response"]
            if response.get("id") in requests:
                edges = backend._payload(response["result"])["edges"]
    assert edges is not None
    assert any("~1" in edge.get("name", "") for edge in edges)
    expected = set()
    for edge in edges:
        points = (edge.get("start"), edge.get("end"), edge.get("mid"))
        if all(isinstance(point, list) and len(point) == 3 for point in points):
            if any(
                all(abs(point[1] - y) < 1e-6 for point in points) for y in (-7.5, 7.5)
            ):
                expected.add(edge["index"])
    actual = {ref["index"] for ref in chamfer["params"]["edges"]}
    assert expected
    assert actual == expected
