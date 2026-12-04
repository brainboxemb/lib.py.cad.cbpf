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
    ir = forge.load_file_model(STEP / "examples" / case / "model.py")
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
    ir = forge.load_file_model(STEP / "examples/component_siblings/model.py")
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


def test_native_linked_copy():
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples/linked_copy"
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
    ir = forge.load_file_model(STEP / "examples/linked_copy/model.py")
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
    (part,) = result.created_components
    first, second = result.created_occurrences
    assert first.component == second.component == part.component
    assert first.source == part.occurrence
    assert second.source == first.occurrence
    expected_ids = {part.occurrence, first.occurrence, second.occurrence}
    assert len(expected_ids) == 3
    nodes = {node["id"]: node for node in tree["components"]}
    assert tree["active"] == 0
    assert set(nodes) == {0, part.component}
    assert nodes[0]["bodies"] == []
    definition = nodes[part.component]
    assert definition["bodies"] == list(part.bodies)
    assert len(part.bodies) == 1
    assert result.created_bodies == part.bodies
    assert {item["id"] for item in definition["occurrences"]} == expected_ids
    for occurrence in definition["occurrences"]:
        assert occurrence["component"] == part.component
        assert occurrence["parent"] == 0
        assert occurrence["transform"] == [
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1],
        ]
    assert [cmd.to_dict()["command"] for cmd in backend.last_commands] == [
        "component.create",
        "solid.box",
        "component.activate",
        "occurrence.copy",
        "occurrence.copy",
    ]
    # The kernel may report definition bodies rather than world occurrences.
    # Record which cardinality it actually exposes without counting a copy
    # as a new definition body.
    assert len(bodies) in (1, 3)
    for body in bodies:
        assert body.closed
        assert body.volume_mm3 == pytest.approx(24000)
        assert body.minimum == pytest.approx((-30, -20, -5))
        assert body.maximum == pytest.approx((30, 20, 5))
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        reopened._require_session().call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        after = _tree(reopened)
        after_bodies = sorted(fresh.measure(), key=lambda body: body.volume_mm3)
    after_nodes = {node["id"]: node for node in after["components"]}
    assert after_nodes.keys() == nodes.keys()
    assert after_nodes[part.component] == definition
    assert after_bodies == bodies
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
                "definition_body_count": 1,
                "occurrence_count": 3,
                "measured_body_count": len(bodies),
            },
            indent=2,
        )
    )


def test_native_occurrence_placement():
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples/occurrence_placement"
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
    ir = forge.load_file_model(STEP / "examples/occurrence_placement/model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    try:
        with forge:
            result = forge.execute(ir)
            tree = _tree(backend)
            bodies = sorted(forge.measure(), key=lambda body: body.minimum)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "components.json").write_text(json.dumps(tree, indent=2))
    (part,) = result.created_components
    early, right = result.created_occurrences
    assert early.component == right.component == part.component
    assert early.source == right.source == part.occurrence
    nodes = {node["id"]: node for node in tree["components"]}
    assert tree["active"] == 0
    assert set(nodes) == {0, part.component}
    definition = nodes[part.component]
    assert definition["bodies"] == list(part.bodies)
    assert len(part.bodies) == 1
    placements = {item["id"]: item for item in definition["occurrences"]}
    assert set(placements) == {part.occurrence, early.occurrence, right.occurrence}
    assert placements[part.occurrence]["grounded"] == part.grounded
    expected = {
        part.occurrence: [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [-120, 0, 0, 1]],
        early.occurrence: [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        right.occurrence: [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [120, 0, 0, 1]],
    }
    for identity, matrix in expected.items():
        for actual, wanted in zip(placements[identity]["transform"], matrix):
            assert actual == pytest.approx(wanted, abs=1e-8)
    commands = [cmd.to_dict()["command"] for cmd in backend.last_commands]
    assert commands.count("component.create") == 1
    assert commands.count("solid.box") == 1
    assert commands.count("occurrence.copy") == 2
    assert commands.count("occurrence.move") == 6
    assert len(bodies) == 3
    for body, minimum, maximum in zip(
        bodies,
        [(-140, -20, -5), (-20, -20, -5), (100, -20, -5)],
        [(-100, 40, 5), (40, 20, 5), (160, 20, 5)],
    ):
        assert body.closed
        assert body.volume_mm3 == pytest.approx(24000)
        assert body.minimum == pytest.approx(minimum)
        assert body.maximum == pytest.approx(maximum)
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        reopened._require_session().call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        after = _tree(reopened)
        after_bodies = sorted(fresh.measure(), key=lambda body: body.minimum)
    after_nodes = {node["id"]: node for node in after["components"]}
    assert after_nodes[part.component] == definition
    assert after_bodies == bodies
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
                "definition_body_count": 1,
                "occurrence_count": 3,
            },
            indent=2,
        )
    )


def test_native_nested_components():
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples/nested_components"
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
    ir = forge.load_file_model(STEP / "examples/nested_components/model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    try:
        with forge:
            result = forge.execute(ir)
            tree = _tree(backend)
            bodies = sorted(forge.measure(), key=lambda body: body.minimum)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "components.json").write_text(json.dumps(tree, indent=2))
    definitions = {part.name: part for part in result.created_components}
    assert set(definitions) == {"Frame", "Bracket"}
    frame, bracket = definitions["Frame"], definitions["Bracket"]
    assert frame.parent == 0
    assert bracket.parent == frame.component
    assert frame.occurrence_name == "First"
    assert bracket.occurrence_name == "Left"
    assert len(frame.bodies) == len(bracket.bodies) == 1
    right, second = result.created_occurrences
    assert right.name == "Right"
    assert right.source == bracket.occurrence
    assert right.component == bracket.component
    assert right.parent == frame.component
    assert second.name == "Second"
    assert second.source == frame.occurrence
    assert second.component == frame.component
    nodes = {node["id"]: node for node in tree["components"]}
    assert tree["active"] == 0
    assert set(nodes) == {0, frame.component, bracket.component}
    assert nodes[frame.component]["bodies"] == list(frame.bodies)
    assert nodes[bracket.component]["bodies"] == list(bracket.bodies)
    assert nodes[bracket.component]["parent"] == frame.component
    root_children = nodes[0]["children"]
    assert {obj["id"] for obj in root_children} == {
        frame.occurrence,
        second.occurrence,
    }
    child_placements = nodes[frame.component]["children"]
    assert {obj["id"] for obj in child_placements} == {
        bracket.occurrence,
        right.occurrence,
    }
    local = {obj["id"]: obj["transform"][3] for obj in child_placements}
    assert local[bracket.occurrence] == pytest.approx([-25, 0, 5, 1])
    assert local[right.occurrence] == pytest.approx([25, 0, 5, 1])
    assert len(bodies) == 6
    expected = [
        ((-140, -20, -2), (-60, 20, 2), 12800),
        ((-135, -5, 2), (-115, 5, 8), 1200),
        ((-85, -5, 2), (-65, 5, 8), 1200),
        ((80, -40, -2), (120, 40, 2), 12800),
        ((95, -35, 2), (105, -15, 8), 1200),
        ((95, 15, 2), (105, 35, 8), 1200),
    ]
    for body, (minimum, maximum, volume) in zip(bodies, expected):
        assert body.closed
        assert body.minimum == pytest.approx(minimum)
        assert body.maximum == pytest.approx(maximum)
        assert body.volume_mm3 == pytest.approx(volume)
    commands = [cmd.to_dict()["command"] for cmd in backend.last_commands]
    assert commands.count("component.create") == 2
    assert commands.count("solid.box") == 2
    assert commands.count("occurrence.copy") == 2
    assert commands.count("occurrence.move") == 5
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        reopened._require_session().call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        after = _tree(reopened)
        after_bodies = sorted(fresh.measure(), key=lambda body: body.minimum)
    after_nodes = {node["id"]: node for node in after["components"]}
    assert after_nodes[frame.component] == nodes[frame.component]
    assert after_nodes[bracket.component] == nodes[bracket.component]
    assert after_bodies == bodies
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
                "definition_body_count": 2,
                "authored_occurrence_count": 4,
                "world_body_count": 6,
            },
            indent=2,
        )
    )


def test_native_mirror_components():
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples/mirror_components"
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
    ir = forge.load_file_model(STEP / "examples/mirror_components/model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    with forge:
        result = forge.execute(ir)
        tree = _tree(backend)
        bodies = sorted(forge.measure(), key=lambda body: body.minimum)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    definitions = {part.name: part for part in result.created_components}
    left, right = definitions["Left"], definitions["Right"]
    assert left.parent == right.parent == definitions["Frame"].component
    assert len(left.bodies) == len(right.bodies) == 1
    assert len(bodies) == 2
    assert all(body.closed for body in bodies)
    assert [body.volume_mm3 for body in bodies] == pytest.approx([6000, 6000])
    assert bodies[0].minimum == pytest.approx((83, 58, 5))
    assert bodies[0].maximum == pytest.approx((93, 78, 35))
    assert bodies[1].minimum == pytest.approx((107, 8, 5))
    assert bodies[1].maximum == pytest.approx((117, 28, 35))
    commands = [cmd.to_dict()["command"] for cmd in backend.last_commands]
    assert commands.count("solid.mirror") == commands.count("solid.remove") == 1
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        reopened._require_session().call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        assert sorted(fresh.measure(), key=lambda body: body.minimum) == bodies
        after = _tree(reopened)
    assert after["components"][1:] == tree["components"][1:]
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {"result": "passed", "observed": [asdict(body) for body in bodies]},
            indent=2,
        )
    )


def test_native_rotate_components():
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples/rotate_components"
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
    ir = forge.load_file_model(STEP / "examples/rotate_components/model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    with forge:
        result = forge.execute(ir)
        tree = _tree(backend)
        bodies = sorted(forge.measure(), key=lambda body: body.minimum[1])
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    definitions = {part.name: part for part in result.created_components}
    left, right = definitions["Left"], definitions["Right"]
    assert left.parent == right.parent == definitions["Frame"].component
    assert len(left.bodies) == len(right.bodies) == 1
    assert len(bodies) == 2
    assert all(body.closed for body in bodies)
    assert [body.volume_mm3 for body in bodies] == pytest.approx([6000, 6000])
    assert bodies[0].minimum == pytest.approx((107, 8, 5))
    assert bodies[0].maximum == pytest.approx((117, 28, 35))
    assert bodies[1].minimum == pytest.approx((102, 63, 5))
    assert bodies[1].maximum == pytest.approx((122, 73, 35))
    rotations = [
        cmd.to_dict()
        for cmd in backend.last_commands
        if type(cmd).__name__ == "RotateCommand"
    ]
    assert len(rotations) == 1
    assert rotations[0]["params"]["matrix"] == [
        [0, -1, 0, 30],
        [1, 0, 0, 6],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ]
    assert len(result.created_features) == 1
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        reopened._require_session().call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        assert sorted(fresh.measure(), key=lambda body: body.minimum[1]) == bodies
        after = _tree(reopened)
    assert after["components"][1:] == tree["components"][1:]
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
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


def _tree(backend):
    return backend._payload(
        backend._require_session().call(
            "execute", {"command": "component.list", "params": {}}
        )
    )
