"""Exercise Extended's evidence and setup boundaries without CAD."""

import json
import subprocess
import sys
from pathlib import Path
from unittest.mock import Mock

import pytest

from forge_dev_tools import extended_workflow as workflow
from forge_dev_tools.evidence import qualification_document_digest
from forge_dev_tools.source_setup import qualification_packages

STEP = "step0133"
SOURCE = "a" * 40
EVIDENCE = "b" * 40
EXECUTION = "c" * 40
RUNTIME = {
    "image": "solidcraft:test",
    "image_id": "sha256:image",
    "repo_digests": ["solidcraft@sha256:digest"],
    "cli_version": "0.57.0",
}


@pytest.fixture
def inputs() -> dict[str, str]:
    return {
        "GITHUB_REF_NAME": "dev",
        "SOURCE_SHA": SOURCE,
        "EVIDENCE_SHA": EVIDENCE,
        "STEP": STEP,
    }


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("GITHUB_REF_NAME", "issue/773"),
        ("SOURCE_SHA", "dev"),
        ("EVIDENCE_SHA", "b" * 39),
        ("STEP", "../step0133"),
    ],
)
def test_invalid_immutable_inputs(inputs, key, value):
    inputs[key] = value
    with pytest.raises(ValueError):
        workflow.validate_inputs(inputs)


@pytest.mark.parametrize("current", [False, True])
def test_exact_primary_and_pinned_checkouts(tmp_path, monkeypatch, inputs, current):
    evidence = tmp_path / "primary-evidence"
    folder = evidence / "current" / STEP if current else evidence / STEP
    _write(folder / "manifest.json", _manifest(SOURCE))
    _write(folder / "runtime.json", RUNTIME)
    head = Mock(side_effect=[SOURCE, EVIDENCE])
    monkeypatch.setattr(workflow, "_head", head)
    workflow.verify_primary(tmp_path, inputs)
    assert head.call_args_list[0].args == (tmp_path,)
    assert head.call_args_list[1].args == (evidence,)
    assert json.loads((tmp_path / "primary-runtime.json").read_text()) == RUNTIME


@pytest.mark.parametrize("wrong", [SOURCE, EVIDENCE])
def test_wrong_checkout_is_rejected(tmp_path, monkeypatch, inputs, wrong):
    head = Mock(side_effect=[wrong, wrong])
    monkeypatch.setattr(workflow, "_head", head)
    with pytest.raises(ValueError, match="checkout differs"):
        workflow.verify_primary(tmp_path, inputs)
    assert not (tmp_path / "primary-runtime.json").exists()


def test_stale_current_falls_back_to_exact_snapshot(tmp_path):
    current = tmp_path / "current" / STEP
    _write(current / "manifest.json", _manifest(EXECUTION))
    _write(tmp_path / STEP / "manifest.json", _manifest(SOURCE))
    _write(tmp_path / STEP / "runtime.json", RUNTIME)
    assert workflow.primary_runtime(tmp_path, STEP, SOURCE, "dev") == RUNTIME


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("source_sha", EXECUTION),
        ("branch", "main"),
        ("step", "step0132"),
        ("exploratory", True),
        ("result", "failed"),
        ("native_scope", "extended"),
        ("gates", {"unit": "passed"}),
    ],
)
def test_incompatible_primary_is_rejected(tmp_path, key, value):
    manifest = _manifest(SOURCE)
    manifest[key] = value
    _write(tmp_path / STEP / "manifest.json", manifest)
    _write(tmp_path / STEP / "runtime.json", RUNTIME)
    with pytest.raises(ValueError, match="No compatible passed primary"):
        workflow.primary_runtime(tmp_path, STEP, SOURCE, "dev")


def test_actual_adoption_reader_validates_original_identity(tmp_path):
    folder = tmp_path / "current" / STEP
    manifest = _manifest(EXECUTION, branch="issue/773")
    verification = {
        "schema": 1,
        "step": STEP,
        "source_sha": EXECUTION,
        "source_clean": True,
        "exploratory": False,
        "native_scope": "primary",
        "runtime": RUNTIME,
    }
    binding = {
        "source_sha": EXECUTION,
        "accepted_sha": SOURCE,
        "base_sha": "d" * 40,
        "head_sha": "e" * 40,
        "tree": "f" * 40,
        "policy_sha": "1" * 40,
        "base_ref": "dev",
        "head_ref": "issue/773",
        "run_id": 100,
        "artifact_id": 500,
        "policy_run_id": 300,
        "run_attempt": 1,
        "policy_run_attempt": 1,
        "digest": "sha256:" + "1" * 64,
    }
    adoption = {
        "schema": 1,
        "kind": "qualification-adoption",
        "test_executions": 0,
        "validation_run_id": 400,
        "binding_artifact_id": 600,
        "binding_digest": "sha256:" + "2" * 64,
        "binding": binding,
        "validation": {
            "execution_source_sha": EXECUTION,
            "accepted_source_sha": SOURCE,
            "tree": binding["tree"],
            "run_id": binding["run_id"],
            "artifact_id": binding["artifact_id"],
            "digest": binding["digest"],
            "validated": {
                "source_sha": EXECUTION,
                "step": STEP,
                "runtime": RUNTIME,
            },
        },
        "manifest_digest": qualification_document_digest(manifest),
        "verification_digest": qualification_document_digest(verification),
    }
    _write(folder / "manifest.json", manifest)
    _write(folder / "tests/verification.json", verification)
    _write(folder / "runtime.json", RUNTIME)
    _write(folder / "adoption.json", adoption)
    assert workflow.primary_runtime(tmp_path, STEP, SOURCE, "dev") == RUNTIME
    assert json.loads((folder / "manifest.json").read_text())["source_sha"] == EXECUTION

    adoption["manifest_digest"] = "sha256:" + "0" * 64
    _write(folder / "adoption.json", adoption)
    with pytest.raises(ValueError, match="Incompatible adoption identity"):
        workflow.primary_runtime(tmp_path, STEP, SOURCE, "dev")


def test_missing_primary_runtime_field_is_rejected(tmp_path):
    _write(tmp_path / STEP / "manifest.json", _manifest(SOURCE))
    _write(tmp_path / STEP / "runtime.json", {"cli_version": "0.57.0"})
    with pytest.raises(ValueError, match="Incomplete primary runtime"):
        workflow.primary_runtime(tmp_path, STEP, SOURCE, "dev")


@pytest.mark.parametrize("key", list(RUNTIME))
def test_runtime_match_requires_every_identity_field(tmp_path, key):
    _write(tmp_path / "primary-runtime.json", RUNTIME)
    actual = tmp_path / "build" / STEP / "runtime.json"
    _write(actual, RUNTIME)
    workflow.verify_runtime(tmp_path, STEP)
    changed = {**RUNTIME, key: "different"}
    _write(actual, changed)
    with pytest.raises(ValueError, match=f"Extended runtime differs: {key}"):
        workflow.verify_runtime(tmp_path, STEP)
    del changed[key]
    _write(actual, changed)
    with pytest.raises(ValueError, match=f"Extended runtime differs: {key}"):
        workflow.verify_runtime(tmp_path, STEP)


@pytest.mark.parametrize("layout", ["source", "installed", "legacy"])
def test_setup_uses_only_the_accepted_checkout(tmp_path, monkeypatch, layout):
    if layout != "legacy":
        (tmp_path / "modules/build").mkdir(parents=True)
    source_setup = tmp_path / "modules/common/src/forge_dev_tools/source_setup.py"
    if layout == "source":
        source_setup.parent.mkdir(parents=True)
        source_setup.touch()
    output = tmp_path / "github-env"
    run = Mock()
    monkeypatch.setattr(workflow.subprocess, "run", run)
    workflow.prepare_tooling(tmp_path, output)
    command = run.call_args.args[0]
    assert run.call_args.kwargs == {"cwd": tmp_path, "check": True}
    if layout == "source":
        assert command == [
            sys.executable,
            "-I",
            str(source_setup),
            "--github-env",
            str(output),
            *map(str, qualification_packages(tmp_path)),
        ]
    else:
        expected = (
            [
                "./modules/common",
                "./modules/verification",
                "./modules/documentation",
                "./modules/build",
                "./modules/archive",
                "./modules/pages",
            ]
            if layout == "installed"
            else ["./tools"]
        )
        assert command == [sys.executable, "-m", "pip", "install", *expected]
    run.side_effect = subprocess.CalledProcessError(1, command)
    with pytest.raises(subprocess.CalledProcessError):
        workflow.prepare_tooling(tmp_path, output)


def _manifest(source: str, *, branch: str = "dev") -> dict:
    return {
        "step": STEP,
        "source_sha": source,
        "branch": branch,
        "result": "passed",
        "exploratory": False,
        "native_scope": "primary",
        "gates": dict.fromkeys(
            ("static", "unit", "integration", "docs", "backend"), "passed"
        ),
    }


def _write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")
