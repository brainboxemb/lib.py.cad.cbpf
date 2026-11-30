import json
import os
import subprocess
from pathlib import Path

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
        "assert not requires('forge-dev-step0001'); "
        "assert 'forge.engine' not in sys.modules; "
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
