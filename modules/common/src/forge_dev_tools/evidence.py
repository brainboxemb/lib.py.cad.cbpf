"""Shared validation for observed and scripted execution evidence."""

import json
from pathlib import Path


def valid_native_evidence(execution: Path, verification: Path) -> bool:
    """Require matching native execution identity and passed geometry proof."""
    if not execution.is_file() or not verification.is_file():
        return False
    trace = json.loads(execution.read_text(encoding="utf-8"))
    verified = json.loads(verification.read_text(encoding="utf-8"))
    return bool(
        verified.get("result") == "passed"
        and trace.get("status") == "passed"
        and trace.get("simulated", False) is False
        and isinstance(trace.get("execution_id"), str)
        and trace["execution_id"]
        and verified.get("execution_id") == trace["execution_id"]
    )


def valid_stub_evidence(path: Path) -> bool:
    """Check independently recorded simulated execution evidence."""
    evidence = json.loads(path.read_text(encoding="utf-8"))
    identity = evidence.get("execution_id")
    if evidence.get("connector") == "stub":
        return bool(
            evidence.get("backend") == "solidcraft"
            and evidence.get("status") == "passed"
            and evidence.get("simulated") is True
            and isinstance(identity, str)
            and identity
            and evidence.get("translated_commands")
            and any(
                item.get("request", {}).get("method") == "tools/call"
                for item in evidence.get("trace", [])
            )
            and any("response" in item for item in evidence.get("trace", []))
        )
    return bool(
        evidence.get("backend") == "stub"
        and evidence.get("status") == "passed"
        and evidence.get("simulated") is True
        and isinstance(identity, str)
        and identity
        and any(
            item.get("operation") == "execute"
            and item.get("simulated") is True
            and item.get("result", {}).get("execution_id") == identity
            and item.get("result", {}).get("backend") == "stub"
            for item in evidence.get("trace", [])
        )
    )
