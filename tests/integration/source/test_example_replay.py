"""Verify authored example requests and results with recorded SolidCraft exchanges."""

import json
import os
from dataclasses import asdict
from pathlib import Path

from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.forge import Forge

STEP = Path(__file__).resolve().parents[3]


def test_scripted_connector_evidence() -> None:
    """Given: The listed example models and their recorded connector exchanges.
    When: Load each model and replay its authored requests through Forge.
    Then: The expected bodies, selected features, IR and exact request traces agree.
    """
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
    """Given: The sketch plate example, expected IR and recorded exchanges.
    When: Load and execute the sketch using the recorded connector.
    Then: The result has sketch 71, no bodies and the exact expected requests.
    """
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


def test_polygon_script_and_observed_identities():
    """Given: The polygon example, expected IR and recorded exchanges.
    When: Load and replay the example through Forge.
    Then: The result has sketch 71, no bodies and the exact expected requests.
    """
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
    """Given: The mixed path example, expected IR and recorded exchanges.
    When: Load and replay the example through Forge.
    Then: Body ObservedBody, sketch 71, feature 93 and the request trace agree.
    """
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
    """Given: The parameter box example, expected IR and recorded exchanges.
    When: Load and replay the example through Forge.
    Then: The result names FixtureBody and the request trace matches the fixture.
    """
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
