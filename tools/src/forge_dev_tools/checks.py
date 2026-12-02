"""Execute ordered checks with explicit prerequisite and failure semantics."""

import subprocess
import time
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Check:
    """A named command with its layer and actual prerequisites."""

    name: str
    layer: str
    command: tuple[str, ...]
    needs: tuple[str, ...] = ()


@dataclass(frozen=True)
class CheckResult:
    """Observed status and optional reason for a check."""

    status: str
    reason: str = ""
    duration_seconds: float = 0.0


class CheckRunner:
    """Execute independent checks or stop at the first required failure."""

    def __init__(self, strategy: str, logs: Path, env: dict[str, str]) -> None:
        """Configure failure handling and command evidence."""
        self._strategy = strategy
        self._logs = logs
        self._env = env

    def run(self, checks: list[Check], stopped: bool = False) -> dict[str, CheckResult]:
        """Run checks in dependency order, preserving every selected outcome."""
        self._logs.mkdir(parents=True, exist_ok=True)
        results: dict[str, CheckResult] = {}
        for check in checks:
            if check.name in results or any(n not in results for n in check.needs):
                raise ValueError(f"Invalid check graph at {check.name}")
            unmet = [n for n in check.needs if results[n].status != "passed"]
            if stopped:
                result = CheckResult("not_run", "Stopped by fail-fast")
            elif unmet:
                result = CheckResult("blocked", "Prerequisites: " + ", ".join(unmet))
            else:
                result = self._execute(check)
            results[check.name] = result
            if result.status == "failed" and self._strategy == "fail-fast":
                stopped = True
        return results

    def _execute(self, check: Check) -> CheckResult:
        started = time.monotonic()
        print(f"Running {check.name}", flush=True)
        log = self._logs / f"{check.name}.log"
        with log.open("w", encoding="utf-8") as stream:
            stream.write(repr(check.command) + "\n")
            stream.flush()
            try:
                completed = subprocess.run(
                    check.command,
                    env=self._env,
                    stdout=stream,
                    stderr=subprocess.STDOUT,
                    check=False,
                )
            except OSError as error:
                stream.write(str(error) + "\n")
                return CheckResult("failed", str(error), time.monotonic() - started)
        output = log.read_text(encoding="utf-8", errors="replace")
        print(output, flush=True)
        if completed.returncode:
            return CheckResult(
                "failed",
                f"Exit status {completed.returncode}",
                time.monotonic() - started,
            )
        return CheckResult("passed", duration_seconds=time.monotonic() - started)
