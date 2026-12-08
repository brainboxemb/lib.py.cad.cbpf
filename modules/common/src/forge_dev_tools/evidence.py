"""Shared validation for observed and scripted execution evidence."""

import hashlib
import json
import re
from pathlib import Path
from typing import Any


def qualification_document_digest(document: dict[str, Any]) -> str:
    """Bind the JSON data independently of whitespace in a Git reader."""
    data = json.dumps(document, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(data).hexdigest()


def adopted_qualification(
    manifest: dict[str, Any],
    verification: dict[str, Any],
    record: dict[str, Any],
) -> dict[str, str]:
    """Resolve applicability of a validated current-only adoption record.

    The durable build publisher owns trusted service authentication and
    environment validation. This offline reader checks the explicit record
    and original document identity; it is not an acceptance authority.
    Never use this for historical snapshot acceptance.
    """
    try:
        binding = record["binding"]
        proof = record["validation"]
        observed = proof["validated"]
        execution = binding["source_sha"]
        accepted = binding["accepted_sha"]
        if (
            type(record.get("schema")) is not int
            or record["schema"] != 1
            or record.get("kind") != "qualification-adoption"
            or type(record.get("test_executions")) is not int
            or record["test_executions"] != 0
            or binding["base_ref"] != "dev"
            or not binding["head_ref"].startswith("issue/")
            or binding["run_attempt"] != 1
            or binding["policy_run_attempt"] != 1
            or any(
                type(value) is not int or value < 1
                for value in (
                    binding["run_id"],
                    binding["artifact_id"],
                    binding["policy_run_id"],
                    record["validation_run_id"],
                    record["binding_artifact_id"],
                )
            )
            or any(
                not isinstance(value, str) or not re.fullmatch(r"[a-f0-9]{40}", value)
                for value in (
                    execution,
                    accepted,
                    binding["base_sha"],
                    binding["head_sha"],
                    binding["tree"],
                    binding["policy_sha"],
                )
            )
            or len({execution, accepted, binding["base_sha"], binding["head_sha"]}) != 4
            or not re.fullmatch(r"sha256:[a-f0-9]{64}", binding["digest"])
            or not re.fullmatch(r"sha256:[a-f0-9]{64}", record["binding_digest"])
            or manifest["source_sha"] != execution
            or manifest["branch"] != binding["head_ref"]
            or verification["source_sha"] != execution
            or verification["step"] != manifest["step"]
            or manifest.get("result") != "passed"
            or manifest.get("native_scope") != "primary"
            or manifest.get("exploratory") is not False
            or manifest.get("gates")
            != dict.fromkeys(
                ("static", "unit", "integration", "docs", "backend"), "passed"
            )
            or verification.get("schema") != 1
            or verification.get("source_clean") is not True
            or verification.get("exploratory") is not False
            or verification.get("native_scope") != "primary"
            or proof["execution_source_sha"] != execution
            or proof["accepted_source_sha"] != accepted
            or proof["tree"] != binding["tree"]
            or proof["run_id"] != binding["run_id"]
            or proof["artifact_id"] != binding["artifact_id"]
            or proof["digest"] != binding["digest"]
            or observed["source_sha"] != execution
            or observed["step"] != manifest["step"]
            or observed["runtime"] != verification["runtime"]
            or record["manifest_digest"] != qualification_document_digest(manifest)
            or record["verification_digest"]
            != qualification_document_digest(verification)
        ):
            raise ValueError("Incompatible adoption identity")
    except (AttributeError, KeyError, TypeError) as error:
        raise ValueError("Incomplete adoption identity") from error
    return {
        "source_sha": accepted,
        "execution_source_sha": execution,
        "branch": "dev",
        "execution_branch": binding["head_ref"],
    }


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
