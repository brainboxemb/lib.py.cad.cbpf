"""Inspect and optionally realize one trusted Forge model as exploratory evidence."""

import argparse
import hashlib
import json
import time
import traceback
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import asdict
from pathlib import Path
from typing import Any

from forge_dev_tools.developer_evidence import (
    require_root,
    source_identity,
    validate_output,
)
from forge_dev_tools.developer_trace import write_trace_index
from forge_dev_tools.layout import step_name
from forge_dev_tools.native_batch import native_batch, native_command
from forge_dev_tools.runtime import prepare


def main() -> None:
    """Run a local trusted model; native execution requires explicit selection."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--native", action="store_true")
    parser.add_argument("--save", action="store_true")
    parser.add_argument("--screenshot", action="store_true")
    args = parser.parse_args()
    if (args.save or args.screenshot) and not args.native:
        parser.error("--save and --screenshot require --native")
    result = probe(
        Path.cwd(),
        args.model,
        args.out,
        native=args.native,
        save=args.save,
        screenshot=args.screenshot,
    )
    print(json.dumps(result, indent=2))
    if result["result"] != "completed":
        raise SystemExit(1)


def probe(
    root: Path,
    model: Path,
    output: Path,
    *,
    native: bool = False,
    save: bool = False,
    screenshot: bool = False,
) -> dict[str, Any]:
    """Retain input, IR and optionally observed native artifacts, not acceptance."""
    root, model, output = root.resolve(), model.resolve(), output.resolve()
    require_root(root)
    validate_output(root, output)
    if (save or screenshot) and not native:
        raise ValueError("Native output requires native execution")
    identity = source_identity(root)
    source = model.read_bytes()
    output.mkdir(parents=True)
    (output / "input.py").write_bytes(source)
    result: dict[str, Any] = {
        "schema": 1,
        "kind": "model-probe",
        "exploratory": True,
        "source_sha": identity["sha"],
        "source_clean": not identity["status"],
        "source_status": identity["status"],
        "tracked_diff_sha256": identity["diff"],
        "step": step_name(root),
        "model": str(model),
        "model_sha256": hashlib.sha256(source).hexdigest(),
        "mode": "native" if native else "source",
        "stage": "load",
        "result": "failed",
    }
    started = time.monotonic()
    try:
        with (
            (output / "run.log").open("w", encoding="utf-8") as log,
            redirect_stdout(log),
            redirect_stderr(log),
        ):
            _execute(root, model, source, output, result, native, save, screenshot)
        result["result"] = "completed"
    except Exception as error:
        result["error"] = {"type": type(error).__name__, "message": str(error)}
        (output / "error.log").write_text(traceback.format_exc(), encoding="utf-8")
    finally:
        _finish(root, model, source, identity, output, result, started)
    return result


def _execute(
    root: Path,
    model: Path,
    source: bytes,
    output: Path,
    result: dict[str, Any],
    native: bool,
    save: bool,
    screenshot: bool,
) -> None:
    # Import the product only in a prepared developer environment. Tool-only
    # installation, documentation generation and catalog discovery stay CAD-free.
    import cbpf as forge
    from cbpf.backend.solidcraft import SolidCraftBackend
    from cbpf.forge import Forge
    from cbpf.shared.diagnostics import ForgeError

    if (
        not forge.__file__
        or Path(forge.__file__).resolve().parent != root / "src/cbpf"
    ):
        raise ValueError("Install the active product checkout with pip install -e .")
    application = Forge()
    try:
        intent = application.load_model(source, filename=str(model))
        _write_json(output / "ir.json", intent.to_dict())
        if not native:
            return
        result["stage"] = "runtime"
        prepare(root, output)
        workspace = output / "examples/model"
        workspace.mkdir(parents=True)
        with native_batch(root, output):
            backend = SolidCraftBackend(native_command(workspace), workspace=workspace)
            application.configure_backend(backend)
            try:
                result["stage"] = "execute"
                with application:
                    execution = application.execute(intent)
                    _write_json(output / "execution.json", asdict(execution))
                    if execution.simulated:
                        raise RuntimeError("Expected real native execution")
                    result["stage"] = "measure"
                    bodies = application.measure()
                    _write_json(
                        output / "measurements.json",
                        [asdict(body) for body in bodies],
                    )
                    if save:
                        result["stage"] = "save"
                        application.save(workspace / "model.sc")
                    if screenshot:
                        result["stage"] = "screenshot"
                        application.screenshot(workspace / "model.png")
            finally:
                # The adapter retains actual protocol exchanges after close.
                # A partially failed realization still yields diagnostic evidence.
                _write_json(output / "session.json", backend.trace)
                write_trace_index(
                    output, output / "session.json", output / "trace-index.json"
                )
                (output / "native-stderr.log").write_text(
                    backend.stderr, encoding="utf-8"
                )
    except ForgeError as error:
        _write_json(output / "diagnostic.json", error.to_dict())
        raise
    finally:
        application.close()


def _finish(
    root: Path,
    model: Path,
    source: bytes,
    identity: dict[str, str],
    output: Path,
    result: dict[str, Any],
    started: float,
) -> None:
    batch = output / "runtime-batch.json"
    if batch.is_file():
        report = json.loads(batch.read_text())
        result["observed_cli_launches"] = report["observed_cli_launches"]
    else:
        result["observed_cli_launches"] = 0
    if (
        result["mode"] == "native"
        and result["result"] == "completed"
        and not result["observed_cli_launches"]
    ):
        result["result"] = "runtime_unverified"
    if (
        source_identity(root) != identity
        or not model.is_file()
        or (model.read_bytes() != source)
    ):
        result["source_clean"] = False
        result["source_changed"] = True
        result["result"] = "source_changed"
    if result["result"] == "completed":
        result["stage"] = "complete"
    result["duration_seconds"] = round(time.monotonic() - started, 3)
    result["artifacts"] = [
        {
            "path": path.relative_to(output).as_posix(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "bytes": path.stat().st_size,
        }
        for path in sorted(output.rglob("*"))
        if path.is_file() and not path.is_symlink()
    ]
    _write_json(output / "probe.json", result)


def _write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
