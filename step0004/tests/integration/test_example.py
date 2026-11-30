import json
import os
import subprocess
from dataclasses import asdict
from pathlib import Path

from forge.backend.stub import StubBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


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
        "objects": [{"type": "box", "length": 60.0, "width": 40.0, "height": 10.0}],
    }
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/single_box/ir.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result.stdout, encoding="utf-8")


def test_frontend_import_is_independent() -> None:
    python = os.environ["FORGE_CLEAN_PYTHON"]
    code = (
        "from importlib.metadata import requires; "
        "import sys; "
        "from forge import Box; "
        "assert not requires('forge-dev-step0004'); "
        "assert 'forge.forge' not in sys.modules; "
        "assert 'forge.backend' not in sys.modules; "
        "assert Box(1, 2, 3).to_ir().length == 1"
    )
    subprocess.run([python, "-I", "-c", code], check=True)


def test_unsupported_sphere() -> None:
    python = os.environ["FORGE_CLEAN_PYTHON"]
    example = STEP / "examples/unsupported_sphere/model.py"
    result = subprocess.run(
        [python, "-I", "-m", "forge", str(example), "--error-format", "json"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert not result.stdout
    diagnostic = json.loads(result.stderr)
    assert diagnostic["code"] == "API_SYMBOL_UNAVAILABLE"
    assert diagnostic["details"]["symbol"] == "Sphere"
    assert diagnostic["location"]["line"] == 1
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/unsupported_sphere"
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
    assert "Sphere" in human.stderr
    assert "Traceback" not in human.stderr


def test_stub_cli_and_library_evidence() -> None:
    python = os.environ["FORGE_CLEAN_PYTHON"]
    example = STEP / "examples/model.py"
    actual = subprocess.run(
        [python, "-I", "-m", "forge", str(example), "--backend", "stub"],
        check=True,
        capture_output=True,
        text=True,
    )
    expected = {
        "execution_id": "stub-execution-1",
        "backend": "stub",
        "created_bodies": ["stub-body-1"],
    }
    assert json.loads(actual.stdout) == expected
    # The independent installed library path must not import native code.
    code = (
        "import sys; from pathlib import Path; "
        "from forge.forge import Forge; "
        "from forge.backend.stub import StubBackend; "
        "f=Forge(); f.configure_backend(StubBackend()); f.open(); "
        "f.execute(f.load_model(Path(sys.argv[1]))); f.close(); "
        "assert not any(k.startswith('forge.backend.solidcraft') for k in sys.modules)"
    )
    subprocess.run([python, "-I", "-c", code, str(example)], check=True)
    forge = Forge()
    backend = StubBackend()
    forge.configure_backend(backend)
    ir = forge.load_model(example)
    with forge:
        result = forge.execute(ir)
    assert json.loads(json.dumps(asdict(result))) == expected
    assert [item["operation"] for item in backend.trace] == [
        "open",
        "execute",
        "close",
    ]
    assert backend.trace[1]["model"] == ir.to_dict()
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_single_box"
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "simulated": True,
                "trace": backend.trace,
            },
            indent=2,
        ),
        encoding="utf-8",
    )


def test_stub_cli_rejects_native_save(tmp_path: Path) -> None:
    python = os.environ["FORGE_CLEAN_PYTHON"]
    output = tmp_path / "model.sc"
    result = subprocess.run(
        [
            python,
            "-I",
            "-m",
            "forge",
            str(STEP / "examples/model.py"),
            "--backend",
            "stub",
            "--save",
            str(output),
            "--error-format",
            "json",
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert not result.stdout
    assert json.loads(result.stderr)["code"] == "BACKEND_UNSUPPORTED_OPERATION"
    assert not output.exists()


def test_join_model_without_runtime() -> None:
    python = os.environ["FORGE_CLEAN_PYTHON"]
    example = STEP / "examples/join/model.py"
    result = subprocess.run(
        [python, "-I", "-m", "forge", str(example)],
        check=True,
        capture_output=True,
        text=True,
    )
    assert json.loads(result.stdout) == {
        "type": "model",
        "objects": [
            {
                "type": "boolean",
                "operation": "join",
                "left": {"type": "box", "length": 10.0, "width": 10.0, "height": 5.0},
                "right": {
                    "type": "translation",
                    "x": 0.0,
                    "y": 0.0,
                    "z": 5.0,
                    "shape": {
                        "type": "box",
                        "length": 20.0,
                        "width": 20.0,
                        "height": 8.0,
                    },
                },
            }
        ],
    }
    code = (
        "import runpy, sys; "
        "model = runpy.run_path(sys.argv[1])['model']; model.to_ir(); "
        "assert 'forge.forge' not in sys.modules; "
        "assert 'forge.backend' not in sys.modules"
    )
    subprocess.run([python, "-I", "-c", code, str(example)], check=True)
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/join/ir.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result.stdout, encoding="utf-8")


def test_overlapping_join_intent() -> None:
    result = subprocess.run(
        [
            os.environ["FORGE_CLEAN_PYTHON"],
            "-I",
            "-m",
            "forge",
            str(STEP / "examples/overlapping_join/model.py"),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    assert json.loads(result.stdout) == {
        "type": "model",
        "objects": [
            {
                "type": "boolean",
                "operation": "join",
                "left": {"type": "box", "length": 60.0, "width": 40.0, "height": 10.0},
                "right": {"type": "box", "length": 20.0, "width": 10.0, "height": 15.0},
            }
        ],
    }
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/overlapping_join/ir.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result.stdout, encoding="utf-8")
