"""Execute public API examples unchanged using the installed package."""

import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from forge_dev_tools.modeling_api import load_contract


def main() -> None:
    """Compare actual clean-install IR to independent contract expectations."""
    step, output, python = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    cases = [
        (op["id"], index, example)
        for op in load_contract(step)
        for index, example in enumerate(op["examples"], start=1)
    ]
    # Exact source aliases share one isolated execution, never a fixture verdict.
    # Retain independent comparisons and evidence in original contract order.
    sources = dict.fromkeys(example["code"] for _, _, example in cases)
    print(f"API examples: {len(cases)} references, {len(sources)} unique sources")
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = {code: pool.submit(_execute, python, code) for code in sources}
        for operation, index, example in cases:
            stdout = results[example["code"]].result()
            actual = json.loads(stdout)
            if actual != example["expected"]:
                raise ValueError(
                    f"Example result differs: {operation} / {example['name']}"
                )
            target = output / "api-examples" / operation / f"{index}.json"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(stdout, encoding="utf-8")
            print(f"PASS {operation} / {example['name']}")


def _execute(python: str, code: str) -> str:
    """Run one source file in a fresh isolated clean-package process."""
    with tempfile.TemporaryDirectory() as directory:
        script = Path(directory) / "model.py"
        script.write_text(code, encoding="utf-8")
        result = subprocess.run(
            [python, "-I", "-m", "forge", str(script)],
            check=True,
            capture_output=True,
            text=True,
        )
    return result.stdout


if __name__ == "__main__":
    main()
