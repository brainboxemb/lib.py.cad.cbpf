"""Source-only model probe contract against the actual active product checkout."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples/parametric_bottom_box"


def test_source_probe_matches_authored_intent(tmp_path):
    output = tmp_path / "intent"
    process = _run(EXAMPLE / "model.py", output)
    assert process.returncode == 0, process.stderr
    result = json.loads((output / "probe.json").read_text())
    assert result["result"] == "completed"
    assert result["exploratory"] is True
    assert result["mode"] == "source"
    assert result["observed_cli_launches"] == 0
    assert not (output / "runtime.json").exists()
    assert json.loads((output / "ir.json").read_text()) == json.loads(
        (EXAMPLE / "expected-ir.yml").read_text()
    )
    assert (output / "input.py").read_bytes() == (EXAMPLE / "model.py").read_bytes()
    for artifact in result["artifacts"]:
        data = (output / artifact["path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == artifact["sha256"]
    assert _run(EXAMPLE / "model.py", output).returncode != 0


def test_invalid_model_does_not_start_native_runtime(tmp_path):
    model = tmp_path / "bad.py"
    model.write_text("from forge import Box\nBox(0, 2, 3)\n")
    output = tmp_path / "invalid"
    process = _run(model, output, "--native")
    assert process.returncode != 0
    result = json.loads((output / "probe.json").read_text())
    assert result["result"] == "failed"
    assert result["stage"] == "load"
    assert result["observed_cli_launches"] == 0
    assert not (output / "runtime.json").exists()
    assert "INVALID_DIMENSION" in (output / "diagnostic.json").read_text()


def test_save_requires_native(tmp_path):
    output = tmp_path / "invalid"
    assert _run(EXAMPLE / "model.py", output, "--save").returncode != 0
    assert not output.exists()


def _run(model, output, *options):
    env = {
        **os.environ,
        "PYTHONPATH": os.pathsep.join(
            [str(ROOT / "src"), *[str(p) for p in sys.path if p]]
        ),
    }
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "forge_dev_tools.model_probe",
            str(model),
            "--out",
            str(output),
            *options,
        ],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
