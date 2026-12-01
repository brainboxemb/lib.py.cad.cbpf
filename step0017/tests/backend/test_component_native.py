import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("case", ["component_context", "component_decorator"])
def test_native_component_ownership(case):
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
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
    forge.configure_logging(output / "logs")
    ir = forge.load_model(STEP / "examples" / case / "model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    try:
        with forge:
            result = forge.execute(ir)
            tree = _tree(backend)
            bodies = sorted(forge.measure(), key=lambda body: body.volume_mm3)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "components.json").write_text(json.dumps(tree, indent=2))
    (part,) = result.created_components
    assert tree["active"] == 0
    nodes = {node["id"]: node for node in tree["components"]}
    assert set(nodes) == {0, part.component}
    assert set(nodes[part.component]["bodies"]) == set(part.bodies)
    assert len(nodes[0]["bodies"]) == 1
    assert len(nodes[part.component]["bodies"]) == 2
    (occurrence,) = nodes[part.component]["occurrences"]
    assert occurrence["id"] == part.occurrence
    assert occurrence["transform"] == [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ]
    assert occurrence["grounded"] == part.grounded
    assert len(bodies) == 3
    assert all(body.closed for body in bodies)
    assert [body.volume_mm3 for body in bodies] == pytest.approx(
        [1000, 500 * math.pi, 24000]
    )
    assert bodies[0].minimum == pytest.approx((-55, -5, -5))
    assert bodies[1].minimum == pytest.approx((40, -5, -10))
    assert bodies[2].minimum == pytest.approx((-30, -20, -5))
    assert bodies[0].maximum == pytest.approx((-45, 5, 5))
    assert bodies[1].maximum == pytest.approx((50, 5, 10))
    assert bodies[2].maximum == pytest.approx((30, 20, 5))
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        reopened._require_session().call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        after = _tree(reopened)
        assert sorted(fresh.measure(), key=lambda body: body.volume_mm3) == bodies
    # The design root adopts the saved filename; component identities do not change.
    after_nodes = {node["id"]: node for node in after["components"]}
    assert after_nodes.keys() == nodes.keys()
    assert after_nodes[part.component] == nodes[part.component]
    assert {k: v for k, v in after_nodes[0].items() if k != "name"} == {
        k: v for k, v in nodes[0].items() if k != "name"
    }
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "observed": [asdict(body) for body in bodies],
            },
            indent=2,
        )
    )


def test_native_sibling_components():
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples/component_siblings"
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
    forge.configure_logging(output / "logs")
    ir = forge.load_model(STEP / "examples/component_siblings/model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    try:
        with forge:
            result = forge.execute(ir)
            tree = _tree(backend)
            bodies = sorted(forge.measure(), key=lambda body: body.volume_mm3)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "components.json").write_text(json.dumps(tree, indent=2))
    first, second = result.created_components
    assert first.component != second.component
    assert first.occurrence != second.occurrence
    nodes = {node["id"]: node for node in tree["components"]}
    assert tree["active"] == 0
    assert set(nodes) == {0, first.component, second.component}
    assert nodes[0]["bodies"] == []
    for part in (first, second):
        assert nodes[part.component]["bodies"] == list(part.bodies)
        assert len(part.bodies) == 1
        assert nodes[part.component]["parent"] == 0
    assert len(bodies) == 2
    assert all(body.closed for body in bodies)
    assert [body.volume_mm3 for body in bodies] == pytest.approx(
        [600, 8000 - 250 * math.pi]
    )
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "observed": [asdict(body) for body in bodies],
            },
            indent=2,
        )
    )


def _tree(backend):
    return backend._payload(
        backend._require_session().call(
            "execute", {"command": "component.list", "params": {}}
        )
    )
