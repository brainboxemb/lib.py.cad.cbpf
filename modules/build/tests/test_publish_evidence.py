"""Exercise evidence publication against a real shallow Git checkout."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools import publish_evidence
from forge_dev_tools.evidence import qualification_document_digest
from forge_dev_tools.evidence_archive import plan_digest
from forge_dev_tools.publish_evidence import publish


@pytest.mark.parametrize("previous", ["step0132", "step0133"])
def test_integrated_publication_reports_acceptance_intent(
    tmp_path, monkeypatch, previous
):
    source = "a" * 40
    evidence = "b" * 40
    output = tmp_path / "github-output"
    monkeypatch.setenv("GITHUB_REF_NAME", "dev")
    monkeypatch.setenv("GITHUB_SHA", source)
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    monkeypatch.setattr(
        publish_evidence,
        "revision_step",
        lambda repo, revision: "step0133" if revision == "HEAD" else previous,
    )
    calls = []

    monkeypatch.setattr(publish_evidence, "_git", lambda *args: "c" * 40)

    def publish_stub(repo, branch, revision, *, accept_step, required_snapshot, origin):
        assert origin is None
        assert required_snapshot is None
        calls.append((repo, branch, revision, accept_step))
        return evidence

    monkeypatch.setattr(publish_evidence, "publish", publish_stub)
    publish_evidence.publish_integrated(tmp_path)
    accepted = previous != "step0133"
    assert calls == [(tmp_path, "dev", source, accepted)]
    assert output.read_text() == (
        f"evidence_sha={evidence}\naccept_step={str(accepted).lower()}\nstep=step0133\n"
    )


@pytest.fixture
def checkout(tmp_path):
    origin = tmp_path / "origin.git"
    seed = tmp_path / "seed"
    repo = tmp_path / "source"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "dev", str(seed))
    _git(seed, "config", "user.name", "Test")
    _git(seed, "config", "user.email", "test@example.invalid")
    for name in ("step0001", "step0002"):
        (seed / name).mkdir()
        (seed / name / "pyproject.toml").touch()
    (seed / "ci.yml").write_text(
        json.dumps(
            {
                "schema": 1,
                "active_step": "step0002",
                "steps": {"step0001": ["static"], "step0002": ["static"]},
            }
        )
    )
    (seed / "source.txt").write_text("source")
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "source")
    _git(seed, "remote", "add", "origin", origin.as_uri())
    _git(seed, "push", "origin", "dev")
    _git(tmp_path, "clone", "--depth=1", "-b", "dev", origin.as_uri(), str(repo))
    return origin, seed, repo, _git(repo, "rev-parse", "HEAD")


def _prepare(repo, source, scope="active-step"):
    names = ["step0002"] if scope == "active-step" else ["step0001", "step0002"]
    rows = []
    for name in names:
        folder = repo / "build" / name
        folder.mkdir(parents=True, exist_ok=True)
        manifest = {
            "step": name,
            "branch": "dev",
            "source_sha": source,
            "exploratory": False,
            "result": "passed",
            "gates": {"static": "passed"},
        }
        rows.append(manifest)
        (folder / "manifest.json").write_text(json.dumps(manifest))
    (repo / "build/summary.json").write_text(
        json.dumps(
            {
                "source_sha": source,
                "mode": "qualification",
                "scope": scope,
                "result": "passed",
                "steps": rows,
            }
        )
    )


def test_publish_preserves_history_and_source_index(checkout):
    origin, _, repo, source = checkout
    _prepare(repo, source, "all-steps")
    (repo / "build/step0001/historical.txt").write_text("history")
    old_file = repo / "build/step0002/obsolete.txt"
    old_file.write_text("obsolete")
    index = (repo / ".git/index").read_bytes()
    first = publish(repo, "dev", source)
    assert _git(origin, "rev-list", "--count", first) == "1"
    assert _git(origin, "ls-tree", "--name-only", first) == "step0001\nstep0002"
    assert publish(repo, "dev", source) == first
    shutil.rmtree(repo / "build/step0001")
    _prepare(repo, source)
    old_file.unlink()
    (repo / "build/step0002/new.txt").write_text("new")
    second = publish(repo, "dev", source)
    assert _git(origin, "rev-parse", f"{second}^") == first
    assert _git(origin, "show", f"{second}:step0001/historical.txt") == "history"
    assert _git(origin, "show", f"{second}:step0002/new.txt") == "new"
    assert "obsolete.txt" not in _git(origin, "ls-tree", "-r", second)
    assert _git(repo, "rev-parse", "HEAD") == source
    assert (repo / ".git/index").read_bytes() == index
    assert publish(repo, "dev", source) == second


def test_publish_rejects_moved_source(checkout):
    origin, seed, repo, source = checkout
    _prepare(repo, source)
    (seed / "source.txt").write_text("changed")
    _git(seed, "commit", "-am", "change")
    _git(seed, "push", "origin", "dev")
    with pytest.raises(RuntimeError, match="source moved"):
        publish(repo, "dev", source)
    assert not _git(origin, "branch", "--list", "build/dev")


def test_publish_rejects_target_race(checkout, monkeypatch):
    origin, _, repo, source = checkout
    _prepare(repo, source)
    first = publish(repo, "dev", source)
    (repo / "build/step0002/new.txt").touch()
    original = publish_evidence._git

    def race(repo, *args, **kwargs):
        if args[0] == "push":
            # Simulate another writer moving the target after freshness check.
            _git(origin, "update-ref", "refs/heads/build/dev", source, first)
        return original(repo, *args, **kwargs)

    monkeypatch.setattr(publish_evidence, "_git", race)
    with pytest.raises(subprocess.CalledProcessError):
        publish(repo, "dev", source)
    assert _git(origin, "rev-parse", "build/dev") == source


@pytest.mark.parametrize("defect", ["failed", "exploratory", "missing", "extra"])
def test_publish_rejects_invalid_evidence(checkout, defect):
    origin, _, repo, source = checkout
    _prepare(repo, source)
    path = repo / "build/summary.json"
    summary = json.loads(path.read_text())
    row = summary["steps"][0]
    if defect == "failed":
        row["gates"]["static"] = "failed"
    elif defect == "exploratory":
        row["exploratory"] = True
    elif defect == "missing":
        row["gates"] = {}
    else:
        (repo / "build/step0001").mkdir()
    path.write_text(json.dumps(summary))
    (repo / "build/step0002/manifest.json").write_text(json.dumps(row))
    with pytest.raises(ValueError):
        publish(repo, "dev", source)
    assert not _git(origin, "branch", "--list", "build/dev")


def test_ordinary_integration_preserves_accepted_step(checkout):
    origin, seed, repo, previous = checkout
    shutil.rmtree(seed / "step0001")
    shutil.rmtree(seed / "step0002")
    (seed / "pyproject.toml").touch()
    (seed / "ci.yml").write_text(
        json.dumps(
            {
                "schema": 1,
                "active_step": "step0002",
                "steps": {
                    "step0002": ["static", "unit", "integration", "docs", "backend"]
                },
            }
        )
    )
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "accepted root")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")
    accepted = _git(repo, "rev-parse", "HEAD")

    def prepare(source):
        _prepare(repo, source)
        summary_path = repo / "build/summary.json"
        summary = json.loads(summary_path.read_text())
        row = summary["steps"][0]
        row["gates"] = dict.fromkeys(
            ("static", "unit", "integration", "docs", "backend"), "passed"
        )
        row["native_scope"] = "primary"
        summary_path.write_text(json.dumps(summary))
        (repo / "build/step0002/manifest.json").write_text(json.dumps(row))

    prepare(accepted)
    evidence = publish(repo, "dev", accepted, accept_step=True)
    snapshot = _git(
        seed,
        "commit-tree",
        f"{accepted}^{{tree}}",
        "-p",
        previous,
        "-p",
        accepted,
        "-m",
        "Archive step0002",
    )
    _git(seed, "tag", "snapshot/step0002", snapshot)
    _git(seed, "push", "origin", "refs/tags/snapshot/step0002")
    original_manifest = _git(origin, "show", f"{evidence}:step0002/manifest.json")
    assert publish(repo, "dev", accepted, accept_step=True) == ""

    for filename in ("docs/report.md", "tests/test_fixture.py", "source.txt"):
        target = seed / filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("ordinary integration")
        _git(seed, "add", ".")
        _git(seed, "commit", "-m", filename)
        _git(seed, "push", "origin", "dev")
        _git(repo, "pull", "--ff-only")
        source = _git(repo, "rev-parse", "HEAD")
        prepare(source)
        result = publish(repo, "dev", source, accept_step=False)
        assert (
            _git(origin, "show", f"{result}:step0002/manifest.json")
            == original_manifest
        )
        current = json.loads(
            _git(origin, "show", f"{result}:current/step0002/manifest.json")
        )
        assert current["source_sha"] == source
        assert _git(origin, "rev-parse", "snapshot/step0002") == snapshot
        assert publish(repo, "dev", source, accept_step=False) == result
        with pytest.raises(ValueError, match="archived"):
            publish(repo, "dev", source, accept_step=True)


@pytest.mark.parametrize("archived", [True, False])
def test_synchronized_promotion_publishes_current_without_reaccepting(
    checkout, monkeypatch, archived
):
    origin, seed, repo, previous = checkout
    shutil.rmtree(seed / "step0001")
    shutil.rmtree(seed / "step0002")
    (seed / "pyproject.toml").touch()
    gates = dict.fromkeys(
        ("static", "unit", "integration", "docs", "backend"), "passed"
    )
    for step in ("step0001", "step0002"):
        (seed / "ci.yml").write_text(
            json.dumps(
                {
                    "schema": 1,
                    "active_step": step,
                    "steps": {step: list(gates)},
                }
            )
        )
        _git(seed, "add", ".")
        _git(seed, "commit", "-m", step)
        if step == "step0001":
            old_main = _git(seed, "rev-parse", "HEAD")
    accepted = _git(seed, "rev-parse", "HEAD")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")

    def prepare(source):
        _prepare(repo, source)
        summary_path = repo / "build/summary.json"
        summary = json.loads(summary_path.read_text())
        row = summary["steps"][0]
        row.update(gates=gates, native_scope="primary")
        summary_path.write_text(json.dumps(summary))
        (repo / "build/step0002/manifest.json").write_text(json.dumps(row))

    prepare(accepted)
    evidence = publish(repo, "dev", accepted, accept_step=True)
    frozen_tree = _git(origin, "rev-parse", f"{evidence}:step0002")
    snapshot = _git(
        seed,
        "commit-tree",
        f"{accepted}^{{tree}}",
        "-p",
        previous,
        "-p",
        accepted,
        "-m",
        "Archive step0002",
    )
    if archived:
        _git(seed, "tag", "snapshot/step0002", snapshot)
        _git(seed, "push", "origin", "refs/tags/snapshot/step0002")
    promotion = _git(
        seed,
        "commit-tree",
        f"{accepted}^{{tree}}",
        "-p",
        old_main,
        "-p",
        accepted,
        "-m",
        "Promote accepted DEV to MAIN",
    )
    _git(
        seed,
        "push",
        "origin",
        f"{promotion}:refs/heads/main",
        f"{promotion}:refs/heads/dev",
    )
    _git(repo, "fetch", "--depth=2", "origin", "dev")
    _git(repo, "merge", "--ff-only", "FETCH_HEAD")
    prepare(promotion)
    output = repo / "github-output"
    monkeypatch.setenv("GITHUB_REF_NAME", "dev")
    monkeypatch.setenv("GITHUB_SHA", promotion)
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    if not archived:
        with pytest.raises(ValueError, match="no archived snapshot"):
            publish_evidence.publish_integrated(repo)
        assert _git(origin, "rev-parse", "build/dev") == evidence
        assert not output.exists()
        return

    publish_evidence.publish_integrated(repo)
    current = _git(origin, "rev-parse", "build/dev")
    assert _git(origin, "rev-parse", f"{current}:step0002") == frozen_tree
    assert _git(origin, "rev-parse", "snapshot/step0002") == snapshot
    manifest = json.loads(
        _git(origin, "show", f"{current}:current/step0002/manifest.json")
    )
    assert manifest["source_sha"] == promotion
    assert output.read_text() == (
        f"evidence_sha={current}\naccept_step=false\nstep=step0002\n"
    )
    with pytest.raises(ValueError, match="Required archived snapshot differs"):
        publish(repo, "dev", promotion, accept_step=False, required_snapshot="a" * 40)
    assert _git(origin, "rev-parse", "build/dev") == current


def test_main_ordinary_integration_preserves_historical_evidence(checkout):
    origin, seed, repo, _ = checkout
    shutil.rmtree(seed / "step0001")
    shutil.rmtree(seed / "step0002")
    (seed / "pyproject.toml").touch()
    gates = dict.fromkeys(
        ("static", "unit", "integration", "docs", "backend"), "passed"
    )
    (seed / "ci.yml").write_text(
        json.dumps(
            {
                "schema": 1,
                "active_step": "step0002",
                "steps": {"step0002": list(gates)},
            }
        )
    )
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "stable source")
    _git(seed, "push", "origin", "HEAD:main")
    _git(repo, "fetch", "origin", "main")
    _git(repo, "checkout", "-b", "main", "FETCH_HEAD")

    def prepare():
        source = _git(repo, "rev-parse", "HEAD")
        _prepare(repo, source)
        summary_path = repo / "build/summary.json"
        summary = json.loads(summary_path.read_text())
        row = summary["steps"][0]
        row.update(branch="main", gates=gates, native_scope="primary")
        summary_path.write_text(json.dumps(summary))
        (repo / "build/step0002/manifest.json").write_text(json.dumps(row))
        return source

    stable = prepare()
    historical = publish(repo, "main", stable, accept_step=True)
    tree = _git(origin, "rev-parse", f"{historical}:step0002")
    (seed / "source.txt").write_text("infrastructure maintenance")
    _git(seed, "commit", "-am", "maintenance")
    _git(seed, "push", "origin", "HEAD:main")
    _git(repo, "fetch", "origin", "main")
    _git(repo, "merge", "--ff-only", "FETCH_HEAD")
    source = prepare()
    current = publish(repo, "main", source, accept_step=False)
    assert source != stable
    assert _git(origin, "rev-parse", f"{current}:step0002") == tree
    manifest = json.loads(
        _git(origin, "show", f"{current}:current/step0002/manifest.json")
    )
    assert manifest["source_sha"] == source
    assert manifest["branch"] == "main"
    assert publish(repo, "main", source, accept_step=False) == current


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def test_adoption_publishes_only_current_and_preserves_original_execution(
    checkout, monkeypatch
):
    origin, seed, repo, _ = checkout
    shutil.rmtree(seed / "step0001")
    shutil.rmtree(seed / "step0002")
    (seed / "pyproject.toml").touch()
    gates = dict.fromkeys(
        ("static", "unit", "integration", "docs", "backend"), "passed"
    )
    (seed / "ci.yml").write_text(
        json.dumps(
            {
                "schema": 1,
                "active_step": "step0002",
                "steps": {"step0002": list(gates)},
            }
        )
    )
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "modern root")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")
    base = _git(repo, "rev-parse", "HEAD")
    _prepare(repo, base)
    folder = repo / "build/step0002"
    summary_path = repo / "build/summary.json"
    manifest_path = folder / "manifest.json"
    summary = json.loads(summary_path.read_text())
    manifest = summary["steps"][0]
    manifest.update(gates=gates, native_scope="primary")
    summary_path.write_text(json.dumps(summary))
    manifest_path.write_text(json.dumps(manifest))
    history = publish(repo, "dev", base, accept_step=True)
    history_tree = _git(origin, "rev-parse", f"{history}:step0002")
    (seed / "source.txt").write_text("ordinary integration")
    _git(seed, "commit", "-am", "ordinary")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")
    accepted = _git(repo, "rev-parse", "HEAD")
    tree = _git(repo, "rev-parse", "HEAD^{tree}")
    head = _git(seed, "commit-tree", tree, "-p", base, "-m", "issue head")
    execution = _git(seed, "commit-tree", tree, "-p", base, "-p", head, "-m", "tested")
    manifest.update(
        source_sha=execution,
        branch="issue/7",
        artifacts=["runtime.json", "tests/verification.json"],
    )
    summary.update(source_sha=execution)
    summary_path.write_text(json.dumps(summary))
    manifest_path.write_text(json.dumps(manifest))
    verification = {
        "schema": 1,
        "step": "step0002",
        "source_sha": execution,
        "source_clean": True,
        "native_scope": "primary",
        "exploratory": False,
        "runtime": {"cli_version": "0.57.0"},
    }
    (folder / "tests").mkdir()
    verification_path = folder / "tests/verification.json"
    verification_path.write_text(json.dumps(verification))
    (folder / "runtime.json").write_text(json.dumps(verification["runtime"]))
    binding = {
        "source_sha": execution,
        "accepted_sha": accepted,
        "base_sha": base,
        "head_sha": head,
        "tree": tree,
        "policy_sha": "f" * 40,
        "repository": "owner/repo",
        "base_ref": "dev",
        "head_ref": "issue/7",
        "run_id": 100,
        "artifact_id": 500,
        "policy_run_id": 300,
        "run_attempt": 1,
        "policy_run_attempt": 1,
        "digest": "sha256:" + "1" * 64,
    }
    receipt = {
        "schema": 1,
        "kind": "qualification-adoption",
        "binding": binding,
        "validation_run_id": 400,
        "binding_artifact_id": 600,
        "binding_digest": "sha256:" + "2" * 64,
        "test_executions": 0,
        "setup_checks": {"install": {"status": "passed"}},
        "environment": {"runner": {"GITHUB_WORKFLOW_SHA": accepted}},
        "validation": {
            "execution_source_sha": execution,
            "accepted_source_sha": accepted,
            "tree": tree,
            "run_id": 100,
            "artifact_id": 500,
            "digest": binding["digest"],
            "validated": {
                "source_sha": execution,
                "step": "step0002",
                "runtime": verification["runtime"],
            },
        },
        "manifest_digest": qualification_document_digest(manifest),
        "verification_digest": qualification_document_digest(verification),
    }
    (folder / "adoption.json").write_text(json.dumps(receipt))
    for key, value in {
        "GITHUB_ACTIONS": "true",
        "GITHUB_EVENT_NAME": "workflow_dispatch",
        "GITHUB_RUN_ATTEMPT": "1",
        "GITHUB_REF_NAME": "dev",
        "GITHUB_SHA": accepted,
        "GITHUB_RUN_ID": "400",
        "GITHUB_REPOSITORY": "owner/repo",
    }.items():
        monkeypatch.setenv(key, value)
    result = publish(repo, "dev", accepted, accept_step=False)
    assert _git(origin, "rev-parse", f"{result}:step0002") == history_tree
    assert _git(origin, "show", f"{result}:current/step0002/manifest.json") == (
        manifest_path.read_text()
    )
    assert _git(
        origin, "show", f"{result}:current/step0002/tests/verification.json"
    ) == (verification_path.read_text())
    assert (
        json.loads(_git(origin, "show", f"{result}:current/step0002/adoption.json"))
        == receipt
    )
    with pytest.raises(ValueError, match="ordinary current DEV"):
        publish(repo, "dev", accepted, accept_step=True)
    (folder / "runtime.json").unlink()
    with pytest.raises(ValueError, match="Incomplete adopted"):
        publish(repo, "dev", accepted, accept_step=False)
    (folder / "runtime.json").write_text(json.dumps(verification["runtime"]))
    monkeypatch.setenv("GITHUB_RUN_ID", "401")
    with pytest.raises(ValueError, match="publication source"):
        publish(repo, "dev", accepted, accept_step=False)
    producer = {
        "schema": 1,
        "repository": "owner/repo",
        "event": "workflow_dispatch",
        "run_id": 400,
        "run_attempt": 1,
        "ref": "dev",
        "source_sha": accepted,
        "head_sha": accepted,
        "base_sha": base,
        "tree_sha": tree,
        "pr": None,
        "draft": False,
    }
    monkeypatch.setenv("GITHUB_REF_NAME", "main")
    monkeypatch.setenv("GITHUB_SHA", "f" * 40)
    assert publish(repo, "dev", accepted, accept_step=False, origin=producer) == result
    with pytest.raises(ValueError, match="publication source"):
        publish(
            repo,
            "dev",
            accepted,
            accept_step=False,
            origin={**producer, "run_id": 401},
        )
    assert _git(origin, "rev-parse", "build/dev") == result


def test_package_reports_publish_atomically_without_rewriting_step(
    checkout, monkeypatch
):
    # The publisher runs after permanent qualification, not in the PR that
    # may be executing this test against its temporary local Git repository.
    monkeypatch.setenv("GITHUB_EVENT_NAME", "workflow_dispatch")
    origin, seed, repo, _ = checkout
    for name in ("step0001", "step0002"):
        shutil.rmtree(seed / name)
    (seed / "pyproject.toml").touch()
    config = {
        "schema": 1,
        "active_step": "step0002",
        "steps": {"step0002": ["static"]},
        "modules": {
            "draft": "auto",
            "static": ["common"],
            "ready": {"required": ["common"], "affected": True},
            "permanent": {"required": ["common"], "affected": False},
        },
    }
    (seed / "ci.yml").write_text(json.dumps(config))
    common = seed / "modules/common"
    common.mkdir(parents=True)
    (common / "ci.yml").write_text(
        json.dumps({"schema": 1, "id": "common", "kind": "python", "impact": "self"})
    )
    (common / "pyproject.toml").write_text('[project]\nname = "forge-dev-common"\n')
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "separate package policy")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")

    def prepare(run_id):
        source = _git(repo, "rev-parse", "HEAD")
        _prepare(repo, source)
        plan = {
            "schema": 1,
            "repository": "owner/repo",
            "event": "workflow_dispatch",
            "run_id": run_id,
            "run_attempt": 1,
            "source_sha": source,
            "head_sha": source,
            "base_sha": _git(repo, "rev-parse", "HEAD^1"),
            "tree_sha": _git(repo, "rev-parse", "HEAD^{tree}"),
            "ref": "dev",
            "pr": None,
            "draft": False,
            "steps": config["steps"],
            "module_names": ["common"],
            "module_static_names": ["common"],
            "module_mode": "installed",
            "request_source": "ci.yml",
            "library_tests": [],
        }
        directory = repo / "build/module-evidence"
        owner = directory / "owners/common"
        owner.mkdir(parents=True, exist_ok=True)
        (directory / "test-plan.json").write_text(json.dumps(plan))
        (directory / "module-plan.json").write_text(
            json.dumps(
                {
                    "parent_run": f"{run_id}:1",
                    "plan_digest": plan_digest(plan),
                    "source_sha": source,
                    "tree_sha": plan["tree_sha"],
                    "module_names": ["common"],
                    "module_static_names": ["common"],
                    "module_mode": "installed",
                }
            )
        )
        (directory / "artifacts.json").write_text("{}")
        (owner / "result.json").write_text('{"result": "passed"}')
        (owner / "common.xml").write_text("<testsuite/>")
        (owner / "static.log").write_text("Static checks passed")
        return source, plan

    source, first = prepare(100)
    with pytest.raises(ValueError, match="verified publication origin"):
        publish(repo, "dev", source, accept_step=True)
    accepted = publish(repo, "dev", source, accept_step=True, origin=first)
    product = _git(origin, "rev-parse", f"{accepted}:step0002")
    packages = _git(origin, "rev-parse", f"{accepted}:module-evidence/step0002")
    assert (
        json.loads(
            _git(origin, "show", f"{accepted}:module-evidence/step0002/test-plan.json")
        )
        == first
    )
    (seed / "source.txt").write_text("ordinary integration")
    _git(seed, "commit", "-am", "ordinary")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")
    source, second = prepare(200)
    current = publish(repo, "dev", source, accept_step=False, origin=second)
    assert _git(origin, "rev-parse", f"{current}:step0002") == product
    assert _git(origin, "rev-parse", f"{current}:module-evidence/step0002") == packages
    assert (
        json.loads(
            _git(origin, "show", f"{current}:module-evidence/current/test-plan.json")
        )
        == second
    )
    assert publish(repo, "dev", source, accept_step=False, origin=second) == current
    (repo / "build/module-evidence/owners/common/static.log").unlink()
    with pytest.raises(ValueError, match="file inventory differs"):
        publish(repo, "dev", source, accept_step=False, origin=second)
    assert _git(origin, "rev-parse", "build/dev") == current
