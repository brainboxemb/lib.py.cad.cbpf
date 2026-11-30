"""Execute public API examples unchanged using the installed package."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from forge_dev_tools.modeling_api import load_contract


def main() -> None:
    """Compare actual clean-install IR to independent contract expectations."""
    step, output, python = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    for op in load_contract(step):
        for index, example in enumerate(op["examples"]):
            with tempfile.TemporaryDirectory() as directory:
                script = Path(directory) / "model.py"
                script.write_text(example["code"], encoding="utf-8")
                result = subprocess.run(
                    [python, "-I", "-m", "forge", str(script)],
                    check=True,
                    capture_output=True,
                    text=True,
                )
            actual = json.loads(result.stdout)
            if actual != example["expected"]:
                raise ValueError(
                    f"Example result differs: {op['id']} / {example['name']}"
                )
            target = output / "api-examples" / op["id"] / f"{index + 1}.json"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(result.stdout, encoding="utf-8")
            print(f"PASS {op['id']} / {example['name']}")


if __name__ == "__main__":
    main()
