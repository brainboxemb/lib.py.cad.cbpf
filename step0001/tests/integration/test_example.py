import json
import os
import subprocess
from pathlib import Path

STEP = Path(__file__).resolve().parents[2]


def test_real_user_script() -> None:
    # The runner supplies a separate library-only interpreter.
    python = os.environ["FORGE_CLEAN_PYTHON"]
    example = STEP / "examples/single_box.py"
    code = (
        "import json, runpy; from dataclasses import asdict; "
        "from importlib.metadata import requires; "
        "assert not requires('forge-dev-step0001'); "
        "model = runpy.run_path(" + repr(str(example)) + ")['model']; "
        "print(json.dumps({'type': 'box', **asdict(model.to_ir())}))"
    )
    result = subprocess.run(
        [python, "-I", "-c", code], check=True, capture_output=True, text=True
    )
    actual = json.loads(result.stdout)
    assert actual == {"type": "box", "length": 60.0, "width": 40.0, "height": 10.0}
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/single_box/ir.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(actual, indent=2) + "\n", encoding="utf-8")
