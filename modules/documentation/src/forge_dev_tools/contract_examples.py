"""Execute a source build job using the installed package."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from forge_dev_tools.layout import package_name
from forge_dev_tools.modeling_api import load_contract


def main() -> None:
    """Compare actual clean-install IR to independent contract expectations."""
    step, output, python = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    cases = [
        (op["id"], index, example)
        for op in load_contract(step)
        for index, example in enumerate(op["examples"], start=1)
    ]
    sources = list(dict.fromkeys(example["code"] for _, _, example in cases))
    print(
        f"API examples: {len(cases)} references, {len(sources)} unique sources, "
        f"{int(bool(sources))} Python build jobs",
        flush=True,
    )
    observed = _execute_batch(python, sources, package_name(step)) if sources else []
    results = dict(zip(sources, observed, strict=True))
    for operation, index, example in cases:
        actual = results[example["code"]]
        if actual != example["expected"]:
            raise ValueError(f"Example result differs: {operation} / {example['name']}")
        target = output / "api-examples" / operation / f"{index}.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(actual, indent=2) + "\n", encoding="utf-8")
        print(f"PASS {operation} / {example['name']}")


def _execute_batch(
    python: str, sources: list[str], namespace: str
) -> list[dict[str, Any]]:
    """Submit one manifest to the clean interpreter, without installing tooling."""
    worker = Path(__file__).with_name("contract_example_worker.py").resolve()
    with tempfile.TemporaryDirectory() as directory:
        manifest = Path(directory) / "build-job.json"
        manifest.write_text(
            json.dumps({"schema": 1, "sources": sources, "package": namespace}),
            encoding="utf-8",
        )
        result = subprocess.run(
            [python, "-I", str(worker), str(manifest)],
            check=False,
            capture_output=True,
            text=True,
        )
    if result.stderr:
        print(result.stderr, file=sys.stderr, end="")
    result.check_returncode()
    report = json.loads(result.stdout)
    if (
        not isinstance(report, dict)
        or report.get("schema") != 1
        or not isinstance(report.get("results"), list)
        or len(report["results"]) != len(sources)
        or any(
            not isinstance(row, dict)
            or row.get("index") != index
            or not isinstance(row.get("ir"), dict)
            for index, row in enumerate(report["results"])
        )
    ):
        raise ValueError("Invalid API example build-job results")
    return [row["ir"] for row in report["results"]]


if __name__ == "__main__":
    main()
