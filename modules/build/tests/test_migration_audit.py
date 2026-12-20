"""Exercise exact migration evidence without launching a CAD runtime."""

import hashlib
import io
import json
import xml.etree.ElementTree as ET
import zipfile
from copy import deepcopy
from dataclasses import replace
from pathlib import Path

import pytest

from forge_dev_tools import runner
from forge_dev_tools.checks import Check, CheckResult
from forge_dev_tools.migration_audit import (
    audit_migration,
    validate_adoption_receipt,
    validate_primary_receipt,
)
from forge_dev_tools.native_parallel import junit_identity
from forge_dev_tools.selection import LAYERS, RunSelection

SHA = "a" * 40
OTHER = "b" * 40
OLD = "tests/native_legacy/test_probe.py"
NEW = "tests/integration/forge/test_probe.py"
COMMON = "tests/integration/forge/test_other.py::test_other"
HOLD = "tests/integration/retired/test_hold.py::test_hold"
RUNTIME = {"cli_version": "solidcraft-cli 0.54.1"}


def _write(root: Path, name: str, data: dict) -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")


def _read(root: Path, name: str) -> dict:
    return json.loads((root / name).read_text(encoding="utf-8"))


def _xml(root: Path, name: str, nodes: list[str], status: str = "passed") -> None:
    suite = ET.Element(
        "testsuite",
        tests=str(len(nodes)),
        errors=str(len(nodes) if status == "error" else 0),
        failures=str(len(nodes) if status == "failure" else 0),
        skipped=str(len(nodes) if status == "skipped" else 0),
    )
    for node in nodes:
        owner, member = junit_identity(node).split("::", 1)
        case = ET.SubElement(suite, "testcase", classname=owner, name=member)
        if status != "passed":
            ET.SubElement(case, status)
    ET.ElementTree(suite).write(root / "tests" / name, encoding="utf-8")


@pytest.fixture
def pair(tmp_path: Path) -> tuple[Path, Path]:
    before, after = tmp_path / "before", tmp_path / "after"
    for root, sha, path, branch in (
        (before, SHA, OLD, "dev"),
        (after, OTHER, NEW, "candidate"),
    ):
        node = path + "::test_case[one]"
        identity = junit_identity(node)
        _write(
            root,
            "manifest.json",
            {
                "step": "step0089",
                "source_sha": sha,
                "branch": branch,
                "result": "passed",
                "exploratory": False,
                "native_scope": "primary",
                "gates": dict.fromkeys(
                    ("static", "unit", "integration", "docs", "backend"), "passed"
                ),
                "native_batch": {
                    "observed_cli_launches": 2,
                    "batch_container_starts": 1,
                },
            },
        )
        _write(root, "runtime.json", RUNTIME)
        _write(
            root,
            "tests/verification.json",
            {
                "schema": 1,
                "step": "step0089",
                "source_sha": sha,
                "source_clean": True,
                "exploratory": False,
                "native_scope": "primary",
                "runtime": RUNTIME,
            },
        )
        _write(
            root,
            "tests/model-selection.json",
            {
                "collected": [node, COMMON, HOLD],
                "selected": [node, COMMON],
                "omitted": [HOLD],
                "retired": [HOLD],
            },
        )
        _xml(root, "backend.xml", [node, COMMON])
        for name in (
            "api-active.xml",
            "docs.xml",
            "integration.xml",
            "static.xml",
            "tooling.xml",
            "unit.xml",
        ):
            _xml(root, name, ["tests/test_common.py::test_common"])
        _write(
            root,
            "composition.json",
            {
                "schema": 1,
                "source_sha": sha,
                "exploratory": False,
                "native_scope": "primary",
                "require_all": True,
                "result": "passed",
                "runtimes": {},
                "cases": [
                    {
                        "id": "probe",
                        "evidence": {
                            "solidcraft": {
                                "tests": [identity],
                                "observed_tests": {identity: "passed"},
                                "checks": ["geometry"],
                            }
                        },
                    }
                ],
                "gaps": [],
            },
        )
    return before, after


def test_relocation_preserves_inventory(pair: tuple[Path, Path]) -> None:
    report = audit_migration(*pair, SHA, OTHER, {OLD: NEW})
    assert report["inventory_equal"]
    assert report["runtime_equal"]
    assert report["composition"] == {
        "added": [],
        "removed": [],
        "changed": [],
        "gaps_equal": True,
        "scope_equal": True,
    }
    assert report["session_counts"]["observed_cli_launches"] == [2, 2]
    assert report["advisory_only"]


def test_reports_lost_node_and_changed_outcome(pair: tuple[Path, Path]) -> None:
    _, after = pair
    data = _read(after, "tests/model-selection.json")
    data["collected"].remove(COMMON)
    data["selected"].remove(COMMON)
    _write(after, "tests/model-selection.json", data)
    _xml(after, "backend.xml", data["selected"])
    _xml(after, "tooling.xml", ["tests/test_common.py::test_common"], "skipped")
    report = audit_migration(*pair, SHA, OTHER, {OLD: NEW})
    assert not report["inventory_equal"]
    assert report["selection_deltas"]["selected"]["removed"] == [COMMON]
    assert report["suite_deltas"]["backend.xml"]["removed"] == [junit_identity(COMMON)]
    assert report["suite_deltas"]["tooling.xml"]["changed_outcomes"] == [
        {
            "id": "tests.test_common::test_common",
            "before": "passed",
            "after": "skipped",
        }
    ]


def test_stale_composition_reference_is_not_normalized_in_candidate(
    pair: tuple[Path, Path],
) -> None:
    _, after = pair
    data = _read(after, "composition.json")
    data["cases"][0]["evidence"]["solidcraft"]["tests"] = [
        junit_identity(OLD + "::test_case[one]")
    ]
    _write(after, "composition.json", data)
    report = audit_migration(*pair, SHA, OTHER, {OLD: NEW})
    assert report["inventory_equal"]
    assert report["composition"]["changed"] == ["probe"]


@pytest.mark.parametrize(
    "moves",
    [
        {},
        {OLD: OLD},
        {"tests/unknown.py": NEW},
        {OLD: "tests/../test_probe.py"},
        {OLD: NEW, "tests/other.py": NEW},
    ],
)
def test_reject_invalid_move(pair: tuple[Path, Path], moves: dict[str, str]) -> None:
    with pytest.raises(ValueError):
        audit_migration(*pair, SHA, OTHER, moves)


@pytest.mark.parametrize(
    ("name", "key", "value"),
    [
        ("manifest.json", "source_sha", SHA),
        ("tests/verification.json", "source_clean", False),
        ("manifest.json", "exploratory", True),
        ("composition.json", "source_sha", SHA),
    ],
)
def test_reject_stale_or_partial_evidence(
    pair: tuple[Path, Path], name: str, key: str, value: str | bool
) -> None:
    _, after = pair
    data = _read(after, name)
    data[key] = value
    _write(after, name, data)
    with pytest.raises(ValueError):
        audit_migration(*pair, SHA, OTHER, {OLD: NEW})


def test_reject_missing_suite(pair: tuple[Path, Path]) -> None:
    _, after = pair
    (after / "tests/unit.xml").unlink()
    with pytest.raises(ValueError, match="Missing required"):
        audit_migration(*pair, SHA, OTHER, {OLD: NEW})


def test_reject_duplicate_case(pair: tuple[Path, Path]) -> None:
    _, after = pair
    _xml(after, "backend.xml", [COMMON, COMMON])
    with pytest.raises(ValueError, match="Duplicate JUnit"):
        audit_migration(*pair, SHA, OTHER, {OLD: NEW})


CHECKS = {
    "lint": "static",
    "unit": "unit",
    "integration": "integration",
    "docs": "docs",
    "backend": "backend",
    "install": "setup",
}


@pytest.fixture
def receipt(pair, tmp_path):
    _, after = pair
    root = tmp_path / "receipt"
    root.mkdir()
    output = root / "step0089"
    after.rename(output)
    model = {
        "requested": [],
        "effective": [],
        "feedback_only": False,
        "escalation": "",
        "reason": "Full primary inventory",
    }
    selection = _read(output, "tests/model-selection.json")
    _write(
        output,
        "tests/model-selection.json",
        {**selection, **model, "native_scope": "primary"},
    )
    record = "examples/example/session.json"
    _write(output, record, {})
    _write(
        output,
        "runtime-batch.json",
        {
            "mode": "batch",
            "runtimes": {"solidcraft": RUNTIME},
            "cleanup_errors": [],
            "preparation_errors": {},
            "incomplete_sessions": [],
            "sessions": [{"record": record}],
            "observed_cli_launches": 1,
        },
    )
    manifest = _read(output, "manifest.json")
    manifest.update(
        docs_scope="evidence",
        contract_scope="active",
        source_feedback=False,
        aggregate_tooling=True,
        model_collections=model,
        layer_status=dict.fromkeys(LAYERS, "passed"),
        checks={
            name: {"status": "passed", "duration_seconds": 1.0, "reason": ""}
            for name in CHECKS
        },
        native_batch={
            "mode": "batch",
            "observed_cli_launches": 1,
            "batch_container_starts": 1,
            "duration_seconds": 1.0,
        },
        check_plan={
            name: {"layer": layer, "needs": [], "overlap": False}
            for name, layer in CHECKS.items()
        },
        artifacts=sorted(
            p.relative_to(output).as_posix()
            for p in output.rglob("*")
            if p.is_file() and p.name != "manifest.json"
        ),
    )
    _write(output, "manifest.json", manifest)
    _write(
        root,
        "summary.json",
        {
            "source_sha": OTHER,
            "mode": "qualification",
            "scope": "active-step",
            "run_strategy": "continue-on-error",
            "strategy_source": "ci.yml",
            "duration_seconds": 12.0,
            "result": "passed",
            "steps": [manifest],
        },
    )
    return root, output


def test_validate_complete_receipt(receipt):
    root, _ = receipt
    result = validate_primary_receipt(root, "step0089", OTHER, "candidate", CHECKS)
    assert result["checks"] == len(CHECKS)
    assert result["test_counts"]["backend.xml"] == 2
    assert result["composition_cases"] == result["native_sessions"] == 1
    assert result["runtime"] == RUNTIME


@pytest.mark.parametrize(
    ("name", "key", "value"),
    [
        ("summary.json", "scope", "selected"),
        ("summary.json", "mode", "focused"),
        ("manifest.json", "branch", "wrong"),
        ("manifest.json", "source_feedback", True),
        ("manifest.json", "aggregate_tooling", False),
        ("manifest.json", "exploratory", True),
        ("manifest.json", "checks", {"backend": {"status": "passed"}}),
        ("tests/model-selection.json", "requested", ["core"]),
        ("tests/model-selection.json", "native_scope", "extended"),
        ("runtime-batch.json", "cleanup_errors", ["not clean"]),
        ("runtime-batch.json", "observed_cli_launches", 2),
        ("composition.json", "require_all", False),
    ],
)
def test_receipt_rejects_non_equivalent_evidence(receipt, name, key, value):
    root, output = receipt
    owner = root if name == "summary.json" else output
    data = _read(owner, name)
    data[key] = value
    _write(owner, name, data)
    if name == "manifest.json":
        summary = _read(root, "summary.json")
        summary["steps"] = [data]
        _write(root, "summary.json", summary)
    with pytest.raises(ValueError):
        validate_primary_receipt(root, "step0089", OTHER, "candidate", CHECKS)


@pytest.mark.parametrize(
    "failure", ["missing", "extra", "duplicate", "nonpassing", "lost", "source-lost"]
)
def test_receipt_rejects_invalid_file_or_node_inventory(receipt, failure):
    root, output = receipt
    node = NEW + "::test_case[one]"
    if failure == "missing":
        (output / "tests/unit.xml").unlink()
    elif failure == "extra":
        (output / "unexpected.json").write_text("{}")
    elif failure == "duplicate":
        _xml(output, "backend.xml", [node, node])
    elif failure == "nonpassing":
        _xml(output, "unit.xml", [node], "failure")
    elif failure == "source-lost":
        report = output / "tests/unit.xml"
        document = ET.parse(report)
        document.getroot().remove(document.getroot()[0])
        document.write(report, encoding="utf-8")
    else:
        _xml(output, "backend.xml", [node])
    with pytest.raises((ValueError, RuntimeError)):
        validate_primary_receipt(root, "step0089", OTHER, "candidate", CHECKS)


def test_receipt_cannot_replace_a_changed_check_plan(receipt):
    root, _ = receipt
    with pytest.raises(ValueError, match="check plan"):
        validate_primary_receipt(
            root, "step0089", OTHER, "candidate", {**CHECKS, "extra": "static"}
        )


@pytest.fixture
def ready_candidate(receipt, tmp_path, monkeypatch):
    retained, output = receipt
    identity = {"schema": 1, "available": True, "runner": {"image": "fixture"}}
    name = "qualification-environment.json"
    _write(output, name, identity)
    manifest = _read(output, "manifest.json")
    manifest["artifacts"].append(name)
    _write(output, "manifest.json", manifest)
    summary = _read(retained, "summary.json")
    summary["steps"] = [manifest]
    _write(retained, "summary.json", summary)
    candidate = tmp_path / "candidate"
    candidate.mkdir()
    with zipfile.ZipFile(candidate / "artifact.zip", "w") as archive:
        for path in retained.rglob("*"):
            if path.is_file():
                archive.write(path, path.relative_to(retained).as_posix())
    data = (candidate / "artifact.zip").read_bytes()
    source = tmp_path / "source"
    source.mkdir()
    (source / "step.txt").write_text("step0089\n")
    (source / "pyproject.toml").touch()
    (source / "modules/build").mkdir(parents=True)
    (source / "build").mkdir()
    event = tmp_path / "event.json"
    event.write_text(
        json.dumps(
            {
                "action": "ready_for_review",
                "pull_request": {
                    "draft": False,
                    "number": 7,
                    "head": {"sha": SHA},
                    "base": {"sha": OTHER},
                },
            }
        )
    )
    _write(
        candidate,
        "provenance.json",
        {
            "schema": 1,
            "source_sha": OTHER,
            "tree": SHA,
            "pr": 7,
            "head_sha": SHA,
            "base_sha": OTHER,
            "repository": "owner/repo",
            "current_run_id": 101,
            "run_id": 100,
            "run_attempt": 1,
            "artifact_id": 500,
            "size_in_bytes": len(data),
            "digest": "sha256:" + hashlib.sha256(data).hexdigest(),
        },
    )
    for key, value in {
        "GITHUB_ACTIONS": "true",
        "GITHUB_EVENT_NAME": "pull_request",
        "GITHUB_RUN_ATTEMPT": "1",
        "GITHUB_EVENT_PATH": str(event),
        "GITHUB_REPOSITORY": "owner/repo",
        "GITHUB_RUN_ID": "101",
        "RUNNER_TEMP": str(tmp_path),
        "FORGE_REUSE_CANDIDATE": str(candidate),
    }.items():
        monkeypatch.setenv(key, value)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    monkeypatch.setattr(runner, "_source_clean", lambda *args: True)
    monkeypatch.setattr(runner, "load_scope", lambda _: {"primary": ["test_probe.py"]})
    monkeypatch.setattr(runner.subprocess, "check_output", lambda *a, **k: SHA)
    monkeypatch.setattr(
        runner,
        "build_checks",
        lambda *a, **k: [
            Check(check, layer, ("unused",)) for check, layer in CHECKS.items()
        ],
    )
    monkeypatch.setattr(runner, "runner_identity", lambda: identity["runner"])
    monkeypatch.setattr(runner, "capture", lambda *args: identity)
    executions = []

    def setup(self, checks, stopped=False):
        executions.extend(check.name for check in checks)
        assert [check.name for check in checks] == ["install"]
        return {"install": CheckResult("passed")}

    def prepare(step, output):
        _write(output, "runtime.json", RUNTIME)

    monkeypatch.setattr(runner.CheckRunner, "run", setup)
    monkeypatch.setattr(runner, "prepare", prepare)
    selection = RunSelection(
        {"step0089": list(LAYERS)},
        "continue-on-error",
        "ci.yml",
        "qualification",
        "active-step",
    )
    return source, retained, candidate, selection, executions


def test_ready_reuses_original_bytes_without_running_tests(
    ready_candidate, monkeypatch
):
    source, retained, _, selection, executions = ready_candidate

    def unexpected(*args):
        pytest.fail("A validated receipt must not execute the normal qualification")

    monkeypatch.setattr(runner, "run_step", unexpected)
    summary_path = source / "build" / "report.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary_path))
    assert runner.run(source, selection, OTHER, "candidate")
    report = summary_path.read_text(encoding="utf-8")
    assert "Reused exact qualification from run 100." in report
    assert "Original execution duration: 12.0 seconds" in report
    assert "| backend | backend | passed | 1.0 |" in report
    assert executions == ["install"]
    build = source / "build"
    receipt = _read(build, "qualification-reuse.json")
    assert receipt["run_id"] == 100
    assert receipt["artifact_id"] == 500
    assert receipt["test_executions"] == 0
    assert receipt["validated"]["test_counts"]["backend.xml"] == 2
    for path in retained.rglob("*"):
        if path.is_file():
            assert (
                build / path.relative_to(retained)
            ).read_bytes() == path.read_bytes()


@pytest.mark.parametrize(
    "failure", ["digest", "base", "runner", "environment", "runtime", "focused"]
)
def test_ready_rejects_non_equivalent_candidate(ready_candidate, monkeypatch, failure):
    source, _, candidate, selection, executions = ready_candidate
    if failure == "digest":
        with (candidate / "artifact.zip").open("ab") as stream:
            stream.write(b"tamper")
    elif failure == "base":
        provenance = _read(candidate, "provenance.json")
        provenance["base_sha"] = SHA
        _write(candidate, "provenance.json", provenance)
    elif failure == "runner":
        monkeypatch.setattr(runner, "runner_identity", lambda: {"image": "different"})
    elif failure == "environment":
        monkeypatch.setattr(runner, "capture", lambda *args: {"available": False})
    elif failure == "runtime":
        monkeypatch.setattr(
            runner, "prepare", lambda step, output: _write(output, "runtime.json", {})
        )
    else:
        selection = RunSelection(
            selection.steps, selection.strategy, "build.yml", "focused", "selected"
        )
    assert not runner._reuse_primary(source, selection, OTHER, "candidate")
    assert list((source / "build").iterdir()) == []
    assert executions == (["install"] if failure in {"environment", "runtime"} else [])


def test_declined_reuse_falls_back_to_normal_runner(ready_candidate, monkeypatch):
    source, _, _, selection, executions = ready_candidate
    monkeypatch.setattr(runner, "runner_identity", lambda: {"image": "different"})
    calls = []

    def normal(*args):
        calls.append(args[1])
        return {"result": "passed"}

    monkeypatch.setattr(runner, "run_step", normal)
    monkeypatch.setattr(runner, "write_job_summary", lambda _: None)
    assert runner.run(source, selection, OTHER, "candidate")
    assert calls == ["step0089"]
    assert executions == []
    assert not (source / "build/qualification-reuse.json").exists()


@pytest.fixture
def adoption_candidate(receipt, tmp_path):
    original, output = receipt
    accepted, base, head, tree = (c * 40 for c in "cdef")
    identity = {
        "version": "3.12.16",
        "platform": "linux-x86_64",
        "implementation": "cpython",
        "executable_sha256": "1" * 64,
        "distributions": {"example": {"version": "1.0", "sha256": "2" * 64}},
    }
    prior = {
        "schema": 1,
        "available": True,
        "runner": {
            "ImageOS": "ubuntu26",
            "ImageVersion": "20261129.15.1",
            "RUNNER_OS": "Linux",
            "RUNNER_ARCH": "X64",
            "GITHUB_WORKFLOW_SHA": OTHER,
            "kernel": "7.0.0-1020-azure",
            "native_workers": "4",
        },
        "interpreters": {name: deepcopy(identity) for name in ("host", "dev", "clean")},
    }
    current = deepcopy(prior)
    current["runner"]["GITHUB_WORKFLOW_SHA"] = accepted
    _write(output, "qualification-environment.json", prior)
    manifest = _read(output, "manifest.json")
    manifest["branch"] = "issue/7"
    manifest["run_strategy"] = "continue-on-error"
    manifest["artifacts"].append("qualification-environment.json")
    _write(output, "manifest.json", manifest)
    summary = _read(original, "summary.json")
    summary["steps"] = [manifest]
    _write(original, "summary.json", summary)
    retained = tmp_path / "adoption"
    retained.mkdir()
    args = {
        "binding": {
            "schema": 1,
            "base_ref": "dev",
            "head_ref": "issue/7",
            "source_sha": OTHER,
            "accepted_sha": accepted,
            "base_sha": base,
            "head_sha": head,
            "tree": tree,
            "pr": 7,
            "run_id": 100,
            "workflow_id": 99,
            "job_id": 200,
            "artifact_id": 500,
            "run_attempt": 1,
        },
        "tested_commit": {
            "sha": OTHER,
            "tree": {"sha": tree},
            "parents": [{"sha": base}, {"sha": head}],
        },
        "accepted_commit": {
            "sha": accepted,
            "tree": {"sha": tree},
            "parents": [{"sha": base}],
        },
        "expected_checks": CHECKS,
        "expected_strategy": "continue-on-error",
        "current_environment": current,
        "current_runtime": RUNTIME,
    }
    return original, output, retained, args


def _adoption_zip(original, args):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        for path in sorted(original.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(original).as_posix())
    data = stream.getvalue()
    args["binding"]["size_in_bytes"] = len(data)
    args["binding"]["digest"] = "sha256:" + hashlib.sha256(data).hexdigest()
    return data


def test_adoption_validates_original_bytes_without_relabeling(adoption_candidate):
    original, _, retained, args = adoption_candidate
    data = _adoption_zip(original, args)
    result = validate_adoption_receipt(retained, data, "step0089", **args)
    assert result["execution_source_sha"] == OTHER
    assert result["accepted_source_sha"] == "c" * 40
    assert result["validated"]["test_counts"]["backend.xml"] == 2
    for path in original.rglob("*"):
        if path.is_file():
            other = retained / path.relative_to(original)
            assert path.read_bytes() == other.read_bytes()


@pytest.mark.parametrize(
    "defect",
    [
        "digest",
        "wrong_source",
        "wrong_target",
        "tree",
        "environment",
        "strategy",
        "runtime",
        "check_plan",
        "partial",
        "mixed_source",
        "rerun",
    ],
)
def test_adoption_declines_invalid_proof(adoption_candidate, defect):
    original, output, retained, args = adoption_candidate
    if defect == "partial":
        (output / "tests/unit.xml").unlink()
    elif defect == "mixed_source":
        _write(output, "worker.json", {"source_sha": "c" * 40})
        manifest = _read(output, "manifest.json")
        manifest["artifacts"].append("worker.json")
        _write(output, "manifest.json", manifest)
        summary = _read(original, "summary.json")
        summary["steps"] = [manifest]
        _write(original, "summary.json", summary)
    data = _adoption_zip(original, args)
    if defect == "digest":
        data += b"tampered"
    elif defect == "wrong_source":
        args["binding"]["source_sha"] = SHA
    elif defect == "wrong_target":
        args["binding"]["accepted_sha"] = SHA
    elif defect == "tree":
        args["accepted_commit"]["tree"]["sha"] = SHA
    elif defect == "environment":
        args["current_environment"]["runner"]["kernel"] = "different"
    elif defect == "strategy":
        args["expected_strategy"] = "fail-fast"
    elif defect == "runtime":
        args["current_runtime"] = {"cli_version": "different"}
    elif defect == "check_plan":
        args["expected_checks"] = {**CHECKS, "extra": "backend"}
    elif defect == "rerun":
        args["binding"]["run_attempt"] = 2
    with pytest.raises(ValueError):
        validate_adoption_receipt(retained, data, "step0089", **args)


@pytest.fixture
def permanent_candidate(adoption_candidate, tmp_path, monkeypatch):
    original, _, _, args = adoption_candidate
    binding = args["binding"]
    binding.update(
        repository="owner/repo",
        policy_run_id=300,
        policy_run_attempt=1,
        policy_sha="a" * 40,
    )
    candidate = tmp_path / "permanent"
    candidate.mkdir()
    (candidate / "artifact.zip").write_bytes(_adoption_zip(original, args))
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        archive.writestr("forge-adoption.json", json.dumps(binding))
    data = stream.getvalue()
    (candidate / "binding.zip").write_bytes(data)
    _write(
        candidate,
        "provenance.json",
        {
            "binding": binding,
            "tested_commit": args["tested_commit"],
            "accepted_commit": args["accepted_commit"],
            "current_run_id": 400,
            "binding_artifact_id": 600,
            "binding_size_in_bytes": len(data),
            "binding_digest": "sha256:" + hashlib.sha256(data).hexdigest(),
        },
    )
    root = tmp_path / "source"
    root.mkdir()
    (root / "step.txt").write_text("step0089\n")
    (root / "pyproject.toml").touch()
    (root / "modules/build").mkdir(parents=True)
    (root / "build").mkdir()
    for key, value in {
        "GITHUB_ACTIONS": "true",
        "GITHUB_EVENT_NAME": "workflow_dispatch",
        "GITHUB_REF_NAME": "dev",
        "GITHUB_SHA": binding["accepted_sha"],
        "GITHUB_RUN_ATTEMPT": "1",
        "GITHUB_REPOSITORY": binding["repository"],
        "GITHUB_RUN_ID": "400",
        "RUNNER_TEMP": str(tmp_path),
        "FORGE_ADOPTION_CANDIDATE": str(candidate),
    }.items():
        monkeypatch.setenv(key, value)
    monkeypatch.delenv("FORGE_REUSE_CANDIDATE", raising=False)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    monkeypatch.setattr(runner, "_source_clean", lambda *args: True)
    monkeypatch.setattr(runner, "revision_step", lambda *args: "step0089")
    monkeypatch.setattr(runner, "load_scope", lambda _: {"primary": ["test_probe.py"]})
    monkeypatch.setattr(
        runner.subprocess,
        "check_output",
        lambda command, **kwargs: (
            binding["tree"] if command[-1] == "HEAD^{tree}" else binding["base_sha"]
        ),
    )
    monkeypatch.setattr(
        runner,
        "build_checks",
        lambda *a, **k: [
            Check(check, layer, ("unused",)) for check, layer in CHECKS.items()
        ],
    )
    monkeypatch.setattr(runner, "capture", lambda *a: args["current_environment"])
    monkeypatch.setattr(
        runner, "runner_identity", lambda: args["current_environment"]["runner"]
    )
    monkeypatch.setattr(
        runner, "prepare", lambda step, output: _write(output, "runtime.json", RUNTIME)
    )
    executions = []

    def setup(self, checks, stopped=False):
        executions.extend(check.name for check in checks)
        assert [check.name for check in checks] == ["install"]
        return {"install": CheckResult("passed")}

    monkeypatch.setattr(runner.CheckRunner, "run", setup)
    selection = RunSelection(
        {"step0089": list(LAYERS)},
        "continue-on-error",
        "ci.yml",
        "qualification",
        "active-step",
    )
    return root, original, candidate, selection, args, executions


def test_permanent_reuse_runs_only_setup_and_retains_original_bytes(
    permanent_candidate, monkeypatch
):
    root, original, _, selection, args, executions = permanent_candidate

    def unexpected(*args):
        pytest.fail("A valid adoption must not run qualification again")

    monkeypatch.setattr(runner, "run_step", unexpected)
    assert runner.run(root, selection, args["binding"]["accepted_sha"], "dev")
    assert executions == ["install"]
    build = root / "build"
    adoption = _read(build, "step0089/adoption.json")
    assert adoption["test_executions"] == 0
    assert adoption["validation"]["execution_source_sha"] == OTHER
    for path in original.rglob("*"):
        if path.is_file():
            other = build / path.relative_to(original)
            assert path.read_bytes() == other.read_bytes()


@pytest.mark.parametrize(
    "defect",
    [
        "kernel",
        "runtime",
        "milestone",
        "tamper",
        "rerun",
        "push",
        "main",
        "explicit",
        "partial",
        "dirty",
    ],
)
def test_permanent_reuse_falls_back_to_real_qualification(
    permanent_candidate, monkeypatch, defect
):
    root, _, candidate, selection, args, executions = permanent_candidate
    if defect == "kernel":
        args["current_environment"]["runner"]["kernel"] = "different"
    elif defect == "runtime":
        monkeypatch.setattr(
            runner, "prepare", lambda step, output: _write(output, "runtime.json", {})
        )
    elif defect == "milestone":
        monkeypatch.setattr(runner, "revision_step", lambda *args: "step0088")
    elif defect == "tamper":
        with (candidate / "binding.zip").open("ab") as stream:
            stream.write(b"tamper")
    elif defect == "rerun":
        monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
    elif defect == "push":
        monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    elif defect == "main":
        monkeypatch.setenv("GITHUB_REF_NAME", "main")
    elif defect == "explicit":
        selection = replace(selection, strategy_source="explicit")
    elif defect == "partial":
        selection = replace(selection, steps={"step0089": ["static", "unit"]})
    else:
        monkeypatch.setattr(runner, "_source_clean", lambda *args: False)
    fresh = []

    def run_step(root, name, layers, selection, source, branch, stopped, cache):
        fresh.append(name)
        return {
            "step": name,
            "result": "passed",
            "layer_status": dict.fromkeys(LAYERS, "passed"),
        }

    monkeypatch.setattr(runner, "run_step", run_step)
    assert runner.run(root, selection, args["binding"]["accepted_sha"], "dev")
    assert fresh == ["step0089"]
    assert not (root / "build/step0089/adoption.json").exists()
    assert executions == (["install"] if defect == "runtime" else [])


@pytest.mark.parametrize("defect", ["order", "dependency", "overlap", "report"])
def test_receipt_requires_exact_ordered_plan_and_source_report(receipt, defect):
    root, output = receipt
    manifest = _read(output, "manifest.json")
    plan = manifest["check_plan"]
    expected = deepcopy(plan)
    expected_checks = dict(CHECKS)
    if defect == "order":
        expected = dict(reversed(list(expected.items())))
    elif defect == "dependency":
        expected["backend"]["needs"] = ["unit"]
    elif defect == "overlap":
        expected["unit"]["overlap"] = True
    else:
        expected_checks["api_contract"] = "docs"
        expected["api_contract"] = {"layer": "docs", "needs": [], "overlap": False}
        manifest["check_plan"] = expected
        manifest["checks"]["api_contract"] = {"status": "passed"}
        _write(output, "manifest.json", manifest)
        summary = _read(root, "summary.json")
        summary["steps"] = [manifest]
        _write(root, "summary.json", summary)
    with pytest.raises(ValueError, match="plan|source documentation"):
        validate_primary_receipt(
            root,
            "step0089",
            OTHER,
            "candidate",
            expected_checks,
            expected_plan=expected,
        )


def test_product_receipt_requires_explicit_separate_module_contract(receipt):
    root, output = receipt
    manifest = _read(output, "manifest.json")
    manifest["aggregate_tooling"] = False
    manifest["separate_modules"] = True
    manifest["artifacts"].remove("tests/tooling.xml")
    (output / "tests/tooling.xml").unlink()
    _write(output, "manifest.json", manifest)
    summary = _read(root, "summary.json")
    summary["steps"] = [manifest]
    _write(root, "summary.json", summary)
    with pytest.raises(ValueError, match="complete active-step"):
        validate_primary_receipt(root, "step0089", OTHER, "candidate", CHECKS)
    result = validate_primary_receipt(
        root, "step0089", OTHER, "candidate", CHECKS, separate_modules=True
    )
    assert "tooling.xml" not in result["test_counts"]
