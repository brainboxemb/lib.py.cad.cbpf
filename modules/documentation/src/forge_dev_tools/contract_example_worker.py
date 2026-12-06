"""Standalone worker for trusted repository examples in a clean Python install.

Only standard-library modules are imported by this script. Forge is loaded
from the selected snapshot's installed package, not the shared tools checkout.
"""

import json
import sys
import tempfile
from contextlib import redirect_stdout
from importlib import import_module
from importlib.util import find_spec
from pathlib import Path
from typing import Any


def main() -> None:
    """Read one build job and emit its observed IR as ordered JSON."""
    manifest = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    if (
        not isinstance(manifest, dict)
        or manifest.get("schema") != 1
        or not isinstance(manifest.get("sources"), list)
        or any(not isinstance(code, str) for code in manifest["sources"])
    ):
        raise ValueError("Invalid API example build job")
    with redirect_stdout(sys.stderr):
        results = execute(manifest["sources"])
    print(json.dumps({"schema": 1, "results": results}, default=str))


def execute(sources: list[str]) -> list[dict[str, Any]]:
    """Compile each source with a new Forge instance and fresh model directory."""
    namespace = "cbpf" if find_spec("cbpf") is not None else "forge"
    factory = import_module(f"{namespace}.forge").Forge
    results = []
    for index, code in enumerate(sources):
        try:
            with tempfile.TemporaryDirectory() as directory:
                script = Path(directory) / "model.py"
                script.write_text(code, encoding="utf-8")
                forge = factory()
                try:
                    # Historical snapshots before the source-first API used paths.
                    load = getattr(forge, "load_file_model", forge.load_model)
                    model = load(script)
                    results.append({"index": index, "ir": model.to_dict()})
                finally:
                    if close := getattr(forge, "close", None):
                        close()
        except Exception as error:
            raise RuntimeError(
                f"API example build job failed at source {index}"
            ) from error
    return results


if __name__ == "__main__":
    main()
