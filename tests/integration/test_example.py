import json
import os
import subprocess
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import Circle2D, ForgeError, Rectangle2D
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge
from forge.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[2]
RECTANGLE = ("c7", "c9", "c11", "c13")
CIRCLE = ("c21",)


def test_real_user_script() -> None:
    python = os.environ["FORGE_CLEAN_PYTHON"]
    example = STEP / "examples/model.py"
    result = subprocess.run(
        [python, "-I", "-m", "forge", str(example)],
        check=True,
        capture_output=True,
        text=True,
    )
    actual = json.loads(result.stdout)
    assert actual == {
        "type": "model",
        "objects": [
            {
                "geometry": {
                    "type": "box",
                    "length": 60.0,
                    "width": 40.0,
                    "height": 10.0,
                },
                "position": [0, 0, 0],
            }
        ],
    }
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/single_box/ir.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result.stdout, encoding="utf-8")


def test_frontend_import_is_independent() -> None:
    python = os.environ["FORGE_CLEAN_PYTHON"]
    code = (
        "from importlib.metadata import requires; "
        "import sys; "
        "from forge import Anchor, Axis, Box, Cylinder, Sphere, Vector; "
        "assert not requires('forge-dev'); "
        "assert 'forge.forge' not in sys.modules; "
        "assert 'forge.backend' not in sys.modules; "
        "assert Box(1, 2, 3).to_ir().geometry.length == 1; assert Cylinder(d=2, h=3, axis=Vector(1,1,0)).to_ir().geometry.height == 3"
    )
    subprocess.run([python, "-I", "-c", code], check=True)


def test_unsupported_shell() -> None:
    python = os.environ["FORGE_CLEAN_PYTHON"]
    example = STEP / "examples/unsupported_shell/model.py"
    result = subprocess.run(
        [python, "-I", "-m", "forge", str(example), "--error-format", "json"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert not result.stdout
    diagnostic = json.loads(result.stderr)
    assert diagnostic["code"] == "API_SYMBOL_UNAVAILABLE"
    assert diagnostic["details"]["symbol"] == "Shell"
    assert diagnostic["location"]["line"] == 1
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/unsupported_shell"
    output.mkdir(parents=True, exist_ok=True)
    (output / "diagnostic.json").write_text(result.stderr, encoding="utf-8")
    (output / "exit_status.json").write_text(
        json.dumps({"exit_status": result.returncode}) + "\n", encoding="utf-8"
    )
    human = subprocess.run(
        [python, "-I", "-m", "forge", str(example)], capture_output=True, text=True
    )
    assert human.returncode == 1
    assert "API_SYMBOL_UNAVAILABLE" in human.stderr
    assert "Shell" in human.stderr
    assert "Traceback" not in human.stderr


def test_conflicting_anchor_is_compile_error() -> None:
    result = subprocess.run(
        [
            os.environ["FORGE_CLEAN_PYTHON"],
            "-I",
            "-m",
            "forge",
            str(STEP / "examples/invalid_anchor/model.py"),
            "--error-format",
            "json",
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert not result.stdout
    diagnostic = json.loads(result.stderr)
    assert diagnostic["code"] == "INVALID_ANCHOR"
    assert diagnostic["phase"] == "model_definition"
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/invalid_anchor"
    output.mkdir(parents=True, exist_ok=True)
    (output / "diagnostic.json").write_text(result.stderr, encoding="utf-8")
    (output / "exit_status.json").write_text(
        json.dumps({"exit_status": result.returncode}) + "\n", encoding="utf-8"
    )


def test_cli_logging_on_load_failure(tmp_path):
    result = subprocess.run(
        [
            os.environ["FORGE_CLEAN_PYTHON"],
            "-I",
            "-m",
            "forge",
            str(STEP / "examples/unsupported_shell/model.py"),
            "--error-format",
            "json",
            "--log-dir",
            str(tmp_path),
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1 and not result.stdout
    error = json.loads(result.stderr)
    (directory,) = tmp_path.iterdir()
    assert json.loads((directory / "diagnostics.json").read_text()) == [
        {**error, "severity": "ERROR"}
    ]
    assert "API_SYMBOL_UNAVAILABLE" in (directory / "forge.log").read_text()


def test_connector_cli_uses_same_backend() -> None:
    result = subprocess.run(
        [
            os.environ["FORGE_CLEAN_PYTHON"],
            "-I",
            "-m",
            "forge",
            str(STEP / "examples/model.py"),
            "--backend",
            "solidcraft",
            "--connector-fixture",
            str(STEP / "examples/connector-fixture.json"),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    actual = json.loads(result.stdout)
    assert actual["backend"] == "solidcraft"
    assert actual["simulated"] is True
    assert actual["created_bodies"] == ["FixtureBody"]


def test_scripted_connector_evidence() -> None:
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    for case in (
        "single_box",
        "move",
        "join",
        "overlapping_join",
        "triple_join",
        "moved_join",
        "absolute_composite",
        "move_cut_move",
        "moved_composite_tool",
        "cut",
        "intersect",
        "moved_cut",
        "nested_cut",
        "composite_intersect",
        "unchanged_cut",
        "containing_intersect",
        "cylinder_z",
        "cylinder_x",
        "cylinder_y",
        "cylinder_diagonal",
        "cylinder_scaled",
        "cylinder_arbitrary",
        "cylinder_negative",
        "sphere",
        "moved_sphere",
        "round_through_hole",
        "mirror_shape",
        "rotate_shape",
        "round_boss",
        "curved_intersect",
        "anchor_corner",
        "anchored_cylinder",
        "absolute_box",
        "absolute_sphere",
        "attach_side",
        "attach_top",
        "attach_cut",
        "on_top",
        "on_side",
        "on_center",
        "align_top",
    ):
        folder = STEP / "examples"
        if case != "single_box":
            folder /= case
        fixture = json.loads(
            (folder / "connector-fixture.json").read_text(encoding="utf-8")
        )
        forge = Forge()
        backend = SolidCraftBackend(connector=StubConnector(fixture))
        forge.configure_backend(backend)
        ir = forge.load_file_model(folder / "model.py")
        expected_ir = folder / "expected-ir.yml"
        if expected_ir.is_file() and case in {
            "moved_join",
            "absolute_composite",
            "move_cut_move",
            "moved_composite_tool",
            "cylinder_z",
            "cylinder_x",
            "cylinder_y",
            "cylinder_diagonal",
            "cylinder_scaled",
            "cylinder_arbitrary",
            "cylinder_negative",
            "sphere",
            "moved_sphere",
            "round_through_hole",
            "mirror_shape",
            "rotate_shape",
            "round_boss",
            "curved_intersect",
            "anchor_corner",
            "anchored_cylinder",
            "absolute_box",
            "absolute_sphere",
            "attach_side",
            "attach_top",
            "attach_cut",
            "on_top",
            "on_side",
            "on_center",
            "align_top",
        }:
            assert ir.to_dict() == json.loads(expected_ir.read_text(encoding="utf-8"))
        with forge:
            result = forge.execute(ir)
        assert result.backend == "solidcraft"
        assert result.simulated is True
        expected_body = "FixtureMirror" if case == "mirror_shape" else "FixtureBody"
        assert result.created_bodies == (expected_body,)
        if case == "mirror_shape":
            assert result.created_features == (41, 42)
        if case == "rotate_shape":
            assert result.created_features == (41,)
        expected = [item["request"] for item in fixture]
        sent = [item["request"] for item in backend.trace if "request" in item]
        assert sent == expected
        output = evidence / "examples" / ("stub_" + case)
        output.mkdir(parents=True, exist_ok=True)
        (output / "execution.json").write_text(
            json.dumps(
                {
                    **asdict(result),
                    "status": "passed",
                    "connector": "stub",
                    "fixture": str(
                        (folder / "connector-fixture.json").relative_to(STEP)
                    ),
                    "trace": backend.trace,
                    "translated_commands": [
                        command.to_dict() for command in backend.last_commands
                    ],
                },
                indent=2,
            ),
            encoding="utf-8",
        )


def test_sketch_ir_and_scripted_connector() -> None:
    folder = STEP / "examples/sketch_plate"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert result.created_bodies == ()
    assert result.created_sketches == (71,)
    assert result.simulated
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_sketch_plate"
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [
                    command.to_dict() for command in backend.last_commands
                ],
            },
            indent=2,
        )
    )


@pytest.mark.parametrize(
    ("case", "name", "plane", "distance", "direction", "distance2", "selection"),
    [
        ("extrude_positive", "Profile1", "XY", 40, "positive", None, ()),
        ("extrude_negative", "Profile1", "XY", 40, "negative", None, ()),
        ("extrude_symmetric", "Profile1", "XY", 40, "symmetric", None, ()),
        ("extrude_interval", "Profile1", "XY", 30, "positive", 10, ()),
        ("extrude_xz", "Side", "XZ", 40, "negative", None, ()),
        ("extrude_tube", "Tube", "XY", 40, "positive", None, ()),
        ("extrude_cut", "Profile1", "XY", 40, "positive", None, (RECTANGLE,)),
        (
            "extrude_union",
            "Profile1",
            "XY",
            40,
            "positive",
            None,
            (RECTANGLE, CIRCLE),
        ),
        ("extrude_intersection", "Profile1", "XY", 40, "positive", None, (CIRCLE,)),
    ],
)
def test_extrusion_connector(
    case, name, plane, distance, direction, distance2, selection
):
    """Compare independently specified commands and observed result identities."""
    fixture = _fixture(case, name, plane, distance, direction, distance2, selection)
    folder = STEP / "examples" / case
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert result.simulated
    assert result.created_bodies == ("ObservedBody",)
    assert result.created_sketches == (71,)
    assert result.created_features == (93,)
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples" / ("stub_" + case)
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [c.to_dict() for c in backend.last_commands],
            },
            indent=2,
        ),
        encoding="utf-8",
    )


@pytest.mark.parametrize(
    ("exchange", "payload", "message"),
    [
        (2, {"name": "Profile1"}, "Invalid sketch identity"),
        (3, {"curves": ["c7", "c7", "c11", "c13"]}, "curve identities"),
        (4, {"sketch": 72, "profiles": 1}, "finished sketch"),
        (
            5,
            {
                "created_bodies": ["ObservedBody"],
                "changed_bodies": [],
                "removed_bodies": [],
                "bodies": ["ObservedBody"],
            },
            "feature identity",
        ),
    ],
)
def test_missing_or_ambiguous_native_identity(exchange, payload, message):
    """Reject invalid observations instead of guessing native identities."""
    fixture = _fixture("extrude_positive", "Profile1", "XY", 40, "positive", None, ())
    fixture[exchange]["response"]["result"]["content"][0]["text"] = json.dumps(payload)
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    ir = forge.load_file_model(STEP / "examples/extrude_positive/model.py")
    with pytest.raises(ForgeError, match=message), forge:
        forge.execute(ir)


@pytest.mark.parametrize("offset", [20, 25, 30, 50])
def test_unqualified_planar_regions_fail_before_native_commands(offset):
    """Overlap, tangency and disconnected material must not be approximated."""
    initialization = _fixture(
        "extrude_positive", "Profile1", "XY", 40, "positive", None, ()
    )[:2]
    backend = SolidCraftBackend(connector=StubConnector(initialization))
    forge = Forge()
    forge.configure_backend(backend)
    profile = Rectangle2D(60, 40) - Circle2D(d=20).move(x=offset)
    with pytest.raises(ForgeError, match="strictly nested"), forge:
        forge.execute(ModelIR((profile.extrude(40).to_ir(),)))
    assert not backend.last_commands


def _fixture(case, name, plane, distance, direction, distance2, selection):
    # Authored protocol expectations: no calls into production translation.
    fixture = json.loads(
        (STEP / "examples/sketch_plate/connector-fixture.json").read_text()
    )[:2]
    sketch_params = {"name": name, "plane": plane}
    if plane == "XZ":
        sketch_params = {
            "name": name,
            "plane": {
                "origin": [0, 0, 0],
                "x_dir": [1, 0, 0],
                "y_dir": [0, 0, 1],
            },
            "frame": "component",
        }
    _exchange(
        fixture,
        "sketch.create",
        sketch_params,
        {
            "sketch": 71,
            "name": name,
        },
    )
    if case == "extrude_tube":
        for diameter, identity in ((10, "c21"), (8, "c31")):
            _exchange(
                fixture,
                "sketch.circle.center",
                {
                    "center": [0, 0],
                    "diameter": diameter,
                },
                {"curves": [identity]},
            )
    else:
        _exchange(
            fixture,
            "sketch.rectangle.center",
            {
                "center": [0, 0],
                "corner": [30, 20],
            },
            {"curves": list(RECTANGLE)},
        )
        if selection:
            _exchange(
                fixture,
                "sketch.circle.center",
                {
                    "center": [0, 0],
                    "diameter": 20,
                },
                {"curves": list(CIRCLE)},
            )
    _exchange(
        fixture,
        "sketch.finish",
        {},
        {
            "sketch": 71,
            "profiles": 2 if selection or case == "extrude_tube" else 1,
        },
    )
    params = {
        "sketch": 71,
        "distance": distance,
        "direction": direction,
        "operation": "new",
    }
    if distance2 is not None:
        params["distance2"] = distance2
    if selection:
        params["profiles"] = [{"curves": list(curves)} for curves in selection]
    _exchange(
        fixture,
        "solid.extrude",
        params,
        {
            "feature": 93,
            "created_bodies": ["ObservedBody"],
            "changed_bodies": [],
            "removed_bodies": [],
            "bodies": ["ObservedBody"],
        },
    )
    return fixture


def _exchange(fixture, command, params, payload):
    identity = len(fixture)
    fixture.append(
        {
            "request": {
                "jsonrpc": "2.0",
                "id": identity,
                "method": "tools/call",
                "params": {
                    "name": "execute",
                    "arguments": {
                        "command": command,
                        "params": params,
                    },
                },
            },
            "response": {
                "jsonrpc": "2.0",
                "id": identity,
                "result": {"content": [{"type": "text", "text": json.dumps(payload)}]},
            },
        }
    )


def test_independent_roots_connector() -> None:
    folder = STEP / "examples/independent_bodies"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    forge = Forge()
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    with forge:
        result = forge.execute(ir)
    assert result.created_bodies == ("FixtureBody", "SecondObserved")
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_independent_bodies"
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.parametrize("case", ["component_context", "component_decorator"])
def test_component_example(case):
    folder = STEP / "examples" / case
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    fixture = json.loads(
        (STEP / "examples/component_context/connector-fixture.json").read_text()
    )
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    (part,) = result.created_components
    assert (part.component, part.occurrence) == (17, 31)
    assert part.bodies == ("LocalBox", "LocalCylinder")
    assert result.created_bodies == ("LocalBox", "LocalCylinder", "RootBox")
    assert result.simulated
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    evidence = Path(os.environ["FORGE_EVIDENCE"]) / "examples"
    output = evidence / case
    output.mkdir(parents=True, exist_ok=True)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    stub = evidence / ("stub_" + case)
    stub.mkdir(parents=True, exist_ok=True)
    (stub / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [
                    command.to_dict() for command in backend.last_commands
                ],
            },
            indent=2,
        )
    )


@pytest.mark.parametrize(
    ("field", "value"),
    [("component", None), ("occurrence", True), ("parent", 2), ("grounded", "yes")],
)
def test_invalid_component_identity(field, value):
    folder = STEP / "examples/component_context"
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    fixture = json.loads((folder / "connector-fixture.json").read_text())[:3]
    payload = fixture[2]["response"]["result"]["content"][0]
    observed = json.loads(payload["text"])
    observed[field] = value
    payload["text"] = json.dumps(observed)
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        with pytest.raises(ForgeError) as error:
            forge.execute(ir)
    assert error.value.code == "BACKEND_INVALID_RESPONSE"


def test_linked_copy():
    folder = STEP / "examples/linked_copy"
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    (part,) = result.created_components
    first, second = result.created_occurrences
    assert (part.component, part.occurrence) == (17, 31)
    assert (first.component, first.occurrence, first.source) == (17, 42, 31)
    assert (second.component, second.occurrence, second.source) == (17, 58, 42)
    assert result.created_bodies == ("LocalBox",)
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    evidence = Path(os.environ["FORGE_EVIDENCE"]) / "examples"
    output = evidence / "linked_copy"
    output.mkdir(parents=True, exist_ok=True)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    simulated = evidence / "stub_linked_copy"
    simulated.mkdir(parents=True, exist_ok=True)
    (simulated / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [
                    command.to_dict() for command in backend.last_commands
                ],
            },
            indent=2,
        )
    )


@pytest.mark.parametrize(
    "payload",
    [{"component": 18, "occurrence": 42}, {"component": 17, "occurrence": 31}],
)
def test_bad_copy_identity(payload):
    folder = STEP / "examples/linked_copy"
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    fixture = json.loads((folder / "connector-fixture.json").read_text())[:6]
    fixture[-1]["response"]["result"]["content"][0]["text"] = json.dumps(payload)
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    with forge:
        with pytest.raises(ForgeError) as error:
            forge.execute(ir)
    assert error.value.code == "BACKEND_INVALID_RESPONSE"


def test_copy_reply_cannot_hide_observed_body_reparenting():
    """Given: A linked-copy fixture with successful IDs but incorrect ownership.
    When: The backend observes the component tree after realization.
    Then: Reject reparenting without returning a successful execution result.
    """
    folder = STEP / "examples/linked_copy"
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    message = fixture[-1]["response"]["result"]["content"][0]
    snapshot = json.loads(message["text"])
    root, definition = snapshot["components"]
    root["bodies"] = definition["bodies"]
    definition["bodies"] = []
    message["text"] = json.dumps(snapshot)
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    with forge:
        with pytest.raises(ForgeError, match="body membership changed") as error:
            forge.execute(ir)
    assert error.value.code == "BACKEND_INVALID_RESPONSE"


def test_occurrence_placement_connector():
    folder = STEP / "examples/occurrence_placement"
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert len(result.created_components) == 1
    assert len(result.created_occurrences) == 2
    assert len(result.placements) == 6
    assert result.created_bodies == ("LocalBox",)
    assert result.placements[-1].transform[0][3] == -120
    assert result.placements[-2].transform[0][3] == 120
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    evidence = Path(os.environ["FORGE_EVIDENCE"]) / "examples"
    output = evidence / "occurrence_placement"
    output.mkdir(parents=True, exist_ok=True)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    simulated = evidence / "stub_occurrence_placement"
    simulated.mkdir(parents=True, exist_ok=True)
    (simulated / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [
                    command.to_dict() for command in backend.last_commands
                ],
            },
            indent=2,
        )
    )


@pytest.mark.parametrize(
    ("field", "value"),
    [("pending", True), ("reverted", True), ("occurrence", 99), ("transform", [])],
)
def test_invalid_placement_response(field, value):
    folder = STEP / "examples/occurrence_placement"
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    first_move = next(
        i
        for i, exchange in enumerate(fixture)
        if exchange["request"].get("params", {}).get("arguments", {}).get("command")
        == "occurrence.move"
    )
    fixture = fixture[: first_move + 1]
    message = fixture[-1]["response"]["result"]["content"][0]
    payload = json.loads(message["text"])
    payload[field] = value
    message["text"] = json.dumps(payload)
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    with forge:
        with pytest.raises(ForgeError) as error:
            forge.execute(ir)
    assert error.value.code == "BACKEND_INVALID_RESPONSE"


def test_nested_component_connector():
    folder = STEP / "examples/nested_components"
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    definitions = {part.name: part for part in result.created_components}
    frame, bracket = definitions["Frame"], definitions["Bracket"]
    assert (frame.parent, frame.component, frame.occurrence) == (0, 17, 31)
    assert (bracket.parent, bracket.component, bracket.occurrence) == (17, 29, 43)
    assert frame.occurrence_name == "First"
    assert bracket.occurrence_name == "Left"
    assert frame.bodies == ("FrameBox",)
    assert bracket.bodies == ("BracketBox",)
    right, second = result.created_occurrences
    assert (right.parent, right.component, right.source, right.name) == (
        17,
        29,
        43,
        "Right",
    )
    assert (second.parent, second.component, second.source, second.name) == (
        0,
        17,
        31,
        "Second",
    )
    assert result.created_bodies == ("FrameBox", "BracketBox")
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    evidence = Path(os.environ["FORGE_EVIDENCE"]) / "examples"
    output = evidence / "nested_components"
    output.mkdir(parents=True, exist_ok=True)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    simulated = evidence / "stub_nested_components"
    simulated.mkdir(parents=True, exist_ok=True)
    (simulated / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [
                    command.to_dict() for command in backend.last_commands
                ],
            },
            indent=2,
        )
    )


@pytest.mark.parametrize("index, field, value", [(4, "parent", 0), (6, "active", 0)])
def test_wrong_nested_owner(index, field, value):
    folder = STEP / "examples/nested_components"
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    fixture = json.loads((folder / "connector-fixture.json").read_text())[: index + 1]
    message = fixture[-1]["response"]["result"]["content"][0]
    payload = json.loads(message["text"])
    payload[field] = value
    message["text"] = json.dumps(payload)
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    with forge:
        with pytest.raises(ForgeError) as error:
            forge.execute(ir)
    assert error.value.code == "BACKEND_INVALID_RESPONSE"


def test_polygon_script_and_observed_identities():
    folder = STEP / "examples/polygon"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert result.simulated and result.created_sketches == (71,)
    assert result.created_bodies == ()
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_polygon"
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [
                    command.to_dict() for command in backend.last_commands
                ],
            },
            indent=2,
        )
    )


def test_mixed_path_independent_connector_fixture():
    folder = STEP / "examples/path_mixed"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert result.simulated and result.created_bodies == ("ObservedBody",)
    assert result.created_sketches == (71,)
    assert result.created_features == (93,)
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_path_mixed"
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [
                    command.to_dict() for command in backend.last_commands
                ],
            },
            indent=2,
        )
    )


def test_parameter_script_and_observed_commands():
    folder = STEP / "examples/parameter_box"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    forge = Forge()
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    with forge:
        result = forge.execute(ir)
    assert result.simulated
    assert result.created_bodies == ("FixtureBody",)
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_parameter_box"
    output.mkdir(parents=True, exist_ok=True)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [c.to_dict() for c in backend.last_commands],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
