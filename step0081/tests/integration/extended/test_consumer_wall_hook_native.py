"""Native consumer Wall Hook topology regression (catalog #349)."""

import hashlib
import json
from pathlib import Path
from shutil import copyfile

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_wall_hook_numbered_native_adjacency(native_case, native_query):
    """Verify named perimeter selection and production parity across a saved edit.

    Given: The pinned Wall Hook source and independent production STEP.
    When: Forge builds, measures the native perimeter, edits chamfer and restores it.
    Then: The observed perimeter, two fillets, one chamfer, four holes, volume,
          restored geometry and STEP comparison satisfy the retained contract.
    """
    output, command = native_case("consumer_wall_hook")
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
            native_query(reopened, "doc.open", {"path": str(design.resolve())})
            (saved,) = fresh.measure()
            assert saved.volume_mm3 == pytest.approx(before.volume_mm3)
            for value in (1.2, 1.5):
                changed = native_query(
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
            _compare_production_step(fresh, reopened, output, source, native_query)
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


def _compare_production_step(forge, backend, output, source, native_query):
    # The reference is the published production STEP, not regenerated DEV
    # geometry. Import it only after saving the standalone regression model.
    reference = source.with_name("wall_hook_reference.step")
    data = reference.read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    assert blob == "21eb544aef8ff4e80de28eb5db09ba4c9ea92eed"
    target = output / "wall_hook_reference.step"
    copyfile(reference, target)
    (candidate,) = forge.measure()
    imported = native_query(
        backend,
        "file.insert_step",
        {"path": str(target.resolve()), "name": "Reference", "link": False},
    )
    assert imported["content_sha256"] == hashlib.sha256(data).hexdigest()
    assert not imported.get("surface_bodies")
    bodies = forge.measure()
    assert len(bodies) == 2
    (reference_body,) = [body for body in bodies if body.name != candidate.name]
    assert reference_body.closed
    comparison = native_query(
        backend,
        "inspect.compare",
        {
            "a": candidate.name,
            "b": reference_body.name,
            "tolerance": 0.05,
            "spacing": 0.25,
            "measure_regions": False,
        },
    )
    (output / "production-comparison.json").write_text(json.dumps(comparison, indent=2))
    assert comparison["identical"]
    assert comparison["deviation"]["max_mm"] <= 0.05
    assert abs(comparison["difference"]["volume_mm3"]) <= 0.05
