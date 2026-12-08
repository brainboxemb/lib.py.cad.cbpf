"""Execute ordered checks with explicit prerequisite and failure semantics."""

import subprocess
import time
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Check:
    """A named command with its layer and actual prerequisites."""

    name: str
    layer: str
    command: tuple[str, ...]
    needs: tuple[str, ...] = ()
    overlap: bool = False


@dataclass(frozen=True)
class CheckResult:
    """Observed status and optional reason for a check."""

    status: str
    reason: str = ""
    duration_seconds: float = 0.0


class CheckRunner:
    """Overlap independent checks; fail-fast stops after an observed failure."""

    def __init__(self, strategy: str, logs: Path, env: dict[str, str]) -> None:
        """Configure failure handling and command evidence."""
        self._strategy = strategy
        self._logs = logs
        self._env = env

    def run(self, checks: list[Check], stopped: bool = False) -> dict[str, CheckResult]:
        """Run checks in dependency order, preserving every selected outcome."""
        self._logs.mkdir(parents=True, exist_ok=True)
        seen: set[str] = set()
        for check in checks:
            if check.name in seen or any(n not in seen for n in check.needs):
                raise ValueError(f"Invalid check graph at {check.name}")
            seen.add(check.name)
        results: dict[str, CheckResult] = {}
        pending: dict[str, Future[CheckResult]] = {}

        def record(name: str, result: CheckResult) -> None:
            nonlocal stopped
            results[name] = result
            if result.status == "failed" and self._strategy == "fail-fast":
                stopped = True

        def collect(name: str) -> None:
            record(name, pending.pop(name).result())

        with ThreadPoolExecutor(max_workers=1) as pool:
            for check in checks:
                # Observe finished work before dispatching another command.
                for name in tuple(pending):
                    if pending[name].done() or name in check.needs:
                        collect(name)
                if check.overlap and not stopped and pending:
                    # One background slot, not a queue of unstarted commands.
                    collect(next(iter(pending)))
                unmet = [n for n in check.needs if results[n].status != "passed"]
                if stopped:
                    result = CheckResult("not_run", "Stopped by fail-fast")
                elif unmet:
                    result = CheckResult(
                        "blocked", "Prerequisites: " + ", ".join(unmet)
                    )
                elif check.overlap:
                    pending[check.name] = pool.submit(self._execute, check)
                    continue
                else:
                    result = self._execute(check)
                record(check.name, result)
            # Already dispatched independent work keeps its actual outcome.
            for name in tuple(pending):
                collect(name)
        return {check.name: results[check.name] for check in checks}

    def _execute(self, check: Check) -> CheckResult:
        started = time.monotonic()
        print(f"Running {check.name}", flush=True)
        log = self._logs / f"{check.name}.log"
        with log.open("w", encoding="utf-8") as stream:
            command = repr(check.command)
            stream.write(command + "\n")
            stream.flush()
            print(f"[{check.name}] {command}", flush=True)
            try:
                with subprocess.Popen(
                    check.command,
                    env={**self._env, "PYTHONUNBUFFERED": "1"},
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    bufsize=1,
                ) as process:
                    assert process.stdout is not None
                    for line in process.stdout:
                        stream.write(line)
                        stream.flush()
                        print(f"[{check.name}] {line}", end="", flush=True)
                    returncode = process.wait()
            except OSError as error:
                stream.write(str(error) + "\n")
                print(f"[{check.name}] failed: {error}", flush=True)
                return CheckResult("failed", str(error), time.monotonic() - started)
        elapsed = time.monotonic() - started
        status = "failed" if returncode else "passed"
        print(f"Finished {check.name}: {status} ({elapsed:.1f}s)", flush=True)
        if returncode:
            return CheckResult("failed", f"Exit status {returncode}", elapsed)
        return CheckResult("passed", duration_seconds=elapsed)
