"""Diagnostic-only native request and lifecycle timing, not a product plugin."""

import functools
import itertools
import json
import os
import time
import weakref
from pathlib import Path


def pytest_configure(config):
    if config.option.collectonly or "FORGE_TIMING_DIR" not in os.environ:
        return

    from cbpf.backend.core.mcp_session import McpSession
    from cbpf.backend.core.transport import ProcessConnector

    output = Path(os.environ["FORGE_TIMING_DIR"])
    pid = os.getpid()
    stream = (output / f"worker-{pid}.jsonl").open("x", buffering=1)
    config.add_cleanup(stream.close)
    ids = weakref.WeakKeyDictionary()
    serial = itertools.count(1)

    def identity(obj):
        if obj not in ids:
            ids[obj] = next(serial)
        return ids[obj]

    def instrument(cls, name, phase):
        original = getattr(cls, name)

        @functools.wraps(original)
        def timed(self, *args, **kwargs):
            identifier = identity(self)
            connector = getattr(self, "_connector", None)
            operation = ""
            if phase == "request":
                method = args[0] if args else kwargs["method"]
                params = args[1] if len(args) > 1 else kwargs["params"]
                operation = (
                    params.get("arguments", {}).get("command", params.get("name", method))
                    if method == "tools/call"
                    else method
                )
            row = {
                "pid": pid,
                "object": identifier,
                "connector": identity(connector) if connector is not None else identifier,
                "backend": getattr(self, "_backend", ""),
                "phase": phase,
                "operation": operation,
                "ok": False,
            }
            started = time.perf_counter_ns()
            try:
                result = original(self, *args, **kwargs)
                row["ok"] = True
                return result
            finally:
                row["started_ns"] = started
                row["elapsed_ns"] = time.perf_counter_ns() - started
                stream.write(json.dumps(row, separators=(",", ":")) + "\n")

        setattr(cls, name, timed)

    instrument(McpSession, "_request", "request")
    instrument(McpSession, "open", "session.open")
    instrument(McpSession, "close", "session.close")
    instrument(ProcessConnector, "open", "process.open")
    instrument(ProcessConnector, "close", "process.close")
