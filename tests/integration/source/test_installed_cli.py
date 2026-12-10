"""Verify the isolated installed package and its command-line behavior."""

import json
import os
import subprocess
from pathlib import Path

STEP = Path(__file__).resolve().parents[3]


def test_real_user_script() -> None:
    """Given: A clean installed CBPF package and the 60 × 40 × 10 mm box example.
    When: Run the example with the isolated Python CLI.
    Then: The emitted IR matches the box dimensions and origin; retain that IR.
    """
    python = os.environ["FORGE_CLEAN_PYTHON"]
    example = STEP / "examples/model.py"
    result = subprocess.run(
        [python, "-I", "-m", "cbpf", str(example)],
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
    """Given: A clean interpreter with the installed package and no declared dependencies.
    When: Import the public modeling API and construct a box and cylinder.
    Then: The geometry is correct and neither the engine nor backend is imported.
    """
    python = os.environ["FORGE_CLEAN_PYTHON"]
    code = (
        "from importlib.metadata import requires; "
        "import sys; "
        "from cbpf import Anchor, Axis, Box, Cylinder, Sphere, Vector; "
        "assert not requires('cbpf'); "
        "assert 'cbpf.forge' not in sys.modules; "
        "assert 'cbpf.backend' not in sys.modules; "
        "assert Box(1, 2, 3).to_ir().geometry.length == 1; assert Cylinder(d=2, h=3, axis=Vector(1,1,0)).to_ir().geometry.height == 3"
    )
    subprocess.run([python, "-I", "-c", code], check=True)


def test_unsupported_shell() -> None:
    """Given: The unsupported Shell example in a clean interpreter.
    When: Run the CLI with JSON and human-readable diagnostics.
    Then: Exit 1 reports API_SYMBOL_UNAVAILABLE at line 1 without a traceback.
    """
    python = os.environ["FORGE_CLEAN_PYTHON"]
    example = STEP / "examples/unsupported_shell/model.py"
    result = subprocess.run(
        [python, "-I", "-m", "cbpf", str(example), "--error-format", "json"],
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
        [python, "-I", "-m", "cbpf", str(example)], capture_output=True, text=True
    )
    assert human.returncode == 1
    assert "API_SYMBOL_UNAVAILABLE" in human.stderr
    assert "Shell" in human.stderr
    assert "Traceback" not in human.stderr


def test_conflicting_anchor_is_compile_error() -> None:
    """Given: A model with incompatible anchor options.
    When: Run the installed CLI with JSON diagnostics.
    Then: Exit 1 reports INVALID_ANCHOR during model definition.
    """
    result = subprocess.run(
        [
            os.environ["FORGE_CLEAN_PYTHON"],
            "-I",
            "-m",
            "cbpf",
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
    """Given: The unsupported Shell example and a new log directory.
    When: Run the installed CLI with logging and JSON diagnostics.
    Then: The saved error matches stderr and the session log contains the error code.
    """
    result = subprocess.run(
        [
            os.environ["FORGE_CLEAN_PYTHON"],
            "-I",
            "-m",
            "cbpf",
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
    """Given: The box example and a recorded SolidCraft connector fixture.
    When: Run the installed CLI using the specified backend and fixture.
    Then: The result identifies SolidCraft, simulation and the observed FixtureBody.
    """
    result = subprocess.run(
        [
            os.environ["FORGE_CLEAN_PYTHON"],
            "-I",
            "-m",
            "cbpf",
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
