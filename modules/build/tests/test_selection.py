import json
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.selection import resolve_library_tests, select


def test_selection(tmp_path: Path) -> None:
    for name in ("step0001", "step0002"):
        owner = tmp_path / name
        owner.mkdir()
        (owner / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nrun_strategy: continue-on-error\n"
        "steps: {step0001: [static, unit], step0002: [unit]}\n",
        encoding="utf-8",
    )
    override = tmp_path / "build.yml"
    override.write_text(
        "schema: 1\nbranch: issue/3\nsteps: [step0001]\nlayers: [unit]\n"
        "run_strategy: fail-fast\n",
        encoding="utf-8",
    )
    full = {"step0001": ["static", "unit"], "step0002": ["unit"]}
    focused = select(tmp_path, "issue/3", True)
    assert focused.steps == {"step0001": ["unit"]}
    assert focused.strategy == "fail-fast"
    assert focused.strategy_source == "build.yml"
    normal = select(tmp_path, "issue/3", False)
    assert normal.steps == full
    assert normal.strategy == "continue-on-error"
    assert normal.strategy_source == "ci.yml"
    permanent = select(tmp_path, "dev", False)
    assert permanent.steps == full
    assert permanent.strategy == "continue-on-error"
    regression = select(tmp_path, "issue/4", False, all_steps=True)
    assert regression.steps == full
    assert regression.strategy == "continue-on-error"
    assert regression.mode == "all-steps"
    explicit = select(tmp_path, "issue/3", True, strategy="continue-on-error")
    assert explicit.strategy_source == "explicit"
    assert explicit.strategy == "continue-on-error"
    with pytest.raises(ValueError):
        select(tmp_path, "issue/4", True)
    override.write_text(
        "schema: 1\nbranch: issue/3\nsteps: [step0001]\nlayers: [unit, unit]\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        select(tmp_path, "issue/3", True)
    with pytest.raises(ValueError):
        select(tmp_path, "dev", False, strategy="invalid")
    (tmp_path / "step0002/pyproject.toml").unlink()
    with pytest.raises(ValueError, match="Step owner mismatch"):
        select(tmp_path, "dev", False)


def test_explicit_and_missing_focus(tmp_path: Path) -> None:
    for name in ("step0001", "step0003"):
        owner = tmp_path / name
        owner.mkdir()
        (owner / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nsteps: {step0001: [unit, integration], "
        "step0003: [static, unit, integration, docs, backend]}\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="requires"):
        select(tmp_path, "issue/17", True)
    full_step = select(tmp_path, "issue/17", False, selected_steps=["step0003"])
    assert full_step.mode == "focused"
    assert full_step.strategy == "fail-fast"
    assert full_step.steps == {
        "step0003": ["static", "unit", "integration", "docs", "backend"]
    }
    (tmp_path / "build.yml").write_text(
        "schema: 1\nbranch: issue/17\nsteps: [step0003]\nlayers: [backend]\n",
        encoding="utf-8",
    )
    direct = select(
        tmp_path,
        "issue/17",
        False,
        selected_steps=["step0003"],
        selected_layers=["unit", "integration"],
    )
    assert direct.steps == {"step0003": ["unit", "integration"]}
    assert direct.mode == "focused"
    assert direct.strategy == "fail-fast"
    assert direct.strategy_source == "focused default"
    manual = select(
        tmp_path, "dev", False, selected_steps=["step0003"], selected_layers=["unit"]
    )
    assert manual.steps == {"step0003": ["unit"]}
    assert manual.mode == "focused"
    assert "step0001" in select(tmp_path, "dev", False).steps
    with pytest.raises(ValueError):
        select(tmp_path, "dev", False, selected_steps=["unknown"])
    with pytest.raises(ValueError):
        select(
            tmp_path,
            "dev",
            False,
            selected_steps=["step0001"],
            selected_layers=["backend"],
        )
    with pytest.raises(ValueError):
        select(tmp_path, "dev", False, all_steps=True, selected_steps=["step0003"])


def test_active_step_is_complete_qualification(tmp_path: Path) -> None:
    for name in ("step0001", "step0012"):
        owner = tmp_path / name
        owner.mkdir()
        (owner / "pyproject.toml").touch()
    config = tmp_path / "ci.yml"
    content = "schema: 1\nsteps: {step0001: [unit], step0012: [static, unit, docs]}\n"
    config.write_text(content, encoding="utf-8")
    active = select(tmp_path, "issue/69", False, active_step=True)
    assert active.steps == {"step0012": ["static", "unit", "docs"]}
    assert active.mode == "qualification"
    assert active.strategy == "continue-on-error"
    assert active.scope == "active-step"
    config.write_text(content + "active_step: step0001\n", encoding="utf-8")
    assert select(tmp_path, "dev", False, active_step=True).steps == {
        "step0001": ["unit"]
    }
    assert len(select(tmp_path, "dev", False, all_steps=True).steps) == 2
    assert len(select(tmp_path, "dev", False).steps) == 2
    with pytest.raises(ValueError, match="cannot be combined"):
        select(tmp_path, "dev", False, active_step=True, all_steps=True)
    config.write_text(content + "active_step: step9999\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Unknown active step"):
        select(tmp_path, "dev", False, active_step=True)


def test_active_steps_qualify_all_corrected_snapshots(tmp_path: Path) -> None:
    for name in ("step0001", "step0002", "step0003"):
        owner = tmp_path / name
        owner.mkdir()
        (owner / "pyproject.toml").touch()
    config = tmp_path / "ci.yml"
    content = (
        "schema: 1\n"
        "steps: {step0001: [unit], step0002: [static, unit], step0003: [backend]}\n"
    )
    config.write_text(content + "active_steps: [step0002, step0003]\n")
    active = select(tmp_path, "dev", False, active_step=True)
    assert active.mode == "qualification"
    assert active.steps == {"step0002": ["static", "unit"], "step0003": ["backend"]}
    assert len(select(tmp_path, "dev", False, all_steps=True).steps) == 3
    for invalid in ("[]", "[step0002, step0002]", "[step9999]"):
        config.write_text(content + f"active_steps: {invalid}\n")
        with pytest.raises(ValueError):
            select(tmp_path, "dev", False, active_step=True)
    config.write_text(
        content + "active_step: step0003\nactive_steps: [step0002, step0003]\n"
    )
    with pytest.raises(ValueError, match="Choose active_step or active_steps"):
        select(tmp_path, "dev", False, active_step=True)


def test_model_collections_are_focused_only(tmp_path):
    owner = tmp_path / "step0001"
    owner.mkdir()
    (owner / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text("schema: 1\nsteps: {step0001: [backend]}\n")
    override = tmp_path / "build.yml"
    body = (
        "schema: 1\nbranch: issue/201\nsteps: [step0001]\nlayers: [backend]\n"
        "model_collections: [core, edges]\n"
    )
    override.write_text(body)
    with pytest.raises(ValueError, match="risk reason"):
        select(tmp_path, "issue/201", True)
    override.write_text(body + "risk_reason: Local edge modifier work\n")
    focused = select(tmp_path, "issue/201", True)
    assert focused.model_collections == ("core", "edges")
    assert focused.risk_reason == "Local edge modifier work"
    assert (
        select(tmp_path, "issue/201", False, active_step=True).model_collections == ()
    )


def test_full_qualification_ignores_stale_exploratory_override(tmp_path):
    owner = tmp_path / "step0001"
    owner.mkdir()
    (owner / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text("schema: 1\nsteps: {step0001: [docs, backend]}\n")
    (tmp_path / "build.yml").write_text(
        "schema: 1\nbranch: stale\nsteps: [step0001]\nlayers: [docs]\n"
        "risk_reason: stale draft override\n"
    )
    result = select(tmp_path, "issue/1", False, active_step=True)
    assert result.mode == "qualification"
    assert result.steps == {"step0001": ["docs", "backend"]}
    assert not result.model_collections and not result.targeted_feedback
    explicit = select(
        tmp_path, "issue/1", True, selected_steps=["step0001"], selected_layers=["docs"]
    )
    assert explicit.steps == {"step0001": ["docs"]}
    with pytest.raises(ValueError, match="branch mismatch"):
        select(tmp_path, "issue/1", True)


def test_targeted_feedback_only_on_exploratory_selection(tmp_path):
    owner = tmp_path / "step0001"
    owner.mkdir()
    (owner / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text("schema: 1\nsteps: {step0001: [backend]}\n")
    (tmp_path / "build.yml").write_text(
        "schema: 1\nbranch: issue/1\nsteps: [step0001]\nlayers: [backend]\n"
        "model_collections: [edges]\nrisk_reason: Edge feedback\n"
    )
    result = select(tmp_path, "issue/1", True, targeted_feedback=True)
    assert result.mode == "focused" and result.targeted_feedback
    assert result.model_collections == ("edges",)
    assert not select(tmp_path, "issue/1", True).targeted_feedback
    with pytest.raises(ValueError, match="exploratory"):
        select(tmp_path, "issue/1", False, active_step=True, targeted_feedback=True)


@pytest.fixture
def draft_root(tmp_path):
    for name in ("step0001", "step0080"):
        owner = tmp_path / name
        owner.mkdir()
        (owner / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nsteps: {step0001: [unit], "
        "step0080: [static, unit, integration, docs, backend]}\n"
    )
    return tmp_path


def test_automatic_draft_without_request_is_cheap_and_exploratory(draft_root):
    result = select(draft_root, "issue/1", False, auto_focus=True)
    assert result.mode == "focused" and result.strategy == "fail-fast"
    assert result.strategy_source == "automatic draft default"
    assert result.automatic_draft
    assert result.steps == {"step0080": ["static", "unit", "docs"]}
    final = select(draft_root, "issue/1", False, active_step=True)
    assert final.mode == "qualification"
    assert not final.automatic_draft
    assert final.steps == {
        "step0080": ["static", "unit", "integration", "docs", "backend"]
    }


def test_automatic_draft_only_ignores_verified_inherited_request(
    draft_root, monkeypatch
):
    body = "schema: 1\nbranch: old-branch\nsteps: [step0001]\nlayers: [unit]\n"
    request = draft_root / "build.yml"
    request.write_text(body)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")

    base = "a" * 40

    def git(args, **kwargs):
        if args[1] == "rev-list":
            return f"merge {base} head"
        assert args == ["git", "show", f"{base}:build.yml"]
        return body.encode()

    monkeypatch.setattr(subprocess, "check_output", git)
    result = select(draft_root, "issue/1", False, auto_focus=True)
    assert result.steps == {"step0080": ["static", "unit", "docs"]}
    with pytest.raises(ValueError, match="branch mismatch"):
        select(draft_root, "issue/1", True)
    request.write_text(body + "# changed\n")
    with pytest.raises(ValueError, match="branch mismatch"):
        select(draft_root, "issue/1", False, auto_focus=True)
    request.write_text(body.replace("old-branch", "issue/1"))
    explicit = select(draft_root, "issue/1", False, auto_focus=True)
    assert explicit.steps == {"step0001": ["unit"]}
    assert explicit.mode == "focused"


def test_automatic_draft_does_not_ignore_unproven_request(draft_root, monkeypatch):
    (draft_root / "build.yml").write_text(
        "schema: 1\nbranch: wrong\nsteps: [step0080]\nlayers: [docs]\n"
    )
    monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    with pytest.raises(ValueError, match="branch mismatch"):
        select(draft_root, "issue/1", False, auto_focus=True)


@pytest.mark.parametrize("body", ["", "[]", "schema: 1\n"])
def test_automatic_draft_rejects_malformed_request(draft_root, body):
    (draft_root / "build.yml").write_text(body)
    with pytest.raises(ValueError, match="override keys"):
        select(draft_root, "issue/1", False, auto_focus=True)


def test_single_active_source_selection(tmp_path: Path) -> None:
    from forge_dev_tools.layout import step_name, step_path

    (tmp_path / "step.txt").write_text("step0083\n")
    (tmp_path / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0083\nsteps: {step0083: [static, unit]}\n"
    )
    result = select(tmp_path, "dev", False, active_step=True)
    assert result.steps == {"step0083": ["static", "unit"]}
    assert step_name(tmp_path) == "step0083"
    assert step_path(tmp_path, "step0083") == tmp_path
    with pytest.raises(ValueError):
        step_path(tmp_path, "step0082")
    old = tmp_path / "step0082"
    old.mkdir()
    (old / "pyproject.toml").touch()
    with pytest.raises(ValueError, match="Mixed"):
        select(tmp_path, "dev", False, active_step=True)


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_automatic_draft_respects_explicit_full_request(draft_root, strategy):
    (draft_root / "build.yml").write_text(
        "schema: 1\nbranch: issue/1\nsteps: [step0080]\n"
        "layers: [static, unit, integration, docs, backend]\n"
        f"run_strategy: {strategy}\n"
    )
    result = select(draft_root, "issue/1", False, auto_focus=True)
    assert result.automatic_draft
    assert result.mode == "focused"
    assert result.strategy == strategy
    assert result.steps == {
        "step0080": ["static", "unit", "integration", "docs", "backend"]
    }


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_modern_complete_draft_uses_canonical_ready_scope(tmp_path, strategy):
    (tmp_path / "step.txt").write_text("step0119\n")
    (tmp_path / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0119\n"
        "steps: {step0119: [static, unit, integration, docs, backend]}\n"
    )
    request = tmp_path / "build.yml"
    request.write_text(
        "schema: 1\nbranch: issue/623\nsteps: [step0119]\n"
        "layers: [backend, docs, unit, static, integration]\n"
        f"run_strategy: {strategy}\n"
    )
    draft = select(tmp_path, "issue/623", False, auto_focus=True)
    ready = select(tmp_path, "issue/623", False, active_step=True)
    assert draft.steps == ready.steps
    assert draft.mode == ready.mode == "qualification"
    assert draft.scope == ready.scope == "active-step"
    assert draft.strategy == strategy
    assert draft.automatic_draft
    assert not draft.model_collections and not draft.targeted_feedback
    assert select(tmp_path, "issue/623", True).mode == "focused"

    (tmp_path / "model-collections.yml").touch()
    request.write_text(
        request.read_text() + "model_collections: [core]\nrisk_reason: targeted\n"
    )
    targeted = select(tmp_path, "issue/623", False, auto_focus=True)
    assert targeted.mode == "focused" and targeted.scope == "selected"
    assert targeted.model_collections == ("core",)
    assert targeted.targeted_feedback

    request.write_text(
        "schema: 1\nbranch: issue/623\nsteps: [step0119]\n"
        "layers: [static, unit, docs]\n"
    )
    partial = select(tmp_path, "issue/623", False, auto_focus=True)
    assert partial.mode == "focused" and partial.scope == "selected"
    request.unlink()
    default = select(tmp_path, "issue/623", False, auto_focus=True)
    assert default.mode == "focused" and default.scope == "selected"
    assert default.steps == partial.steps


def test_incomplete_configured_gates_are_never_canonical_full_draft(tmp_path):
    (tmp_path / "step.txt").write_text("step0119\n")
    (tmp_path / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0119\nsteps: {step0119: [static, unit, docs]}\n"
    )
    (tmp_path / "build.yml").write_text(
        "schema: 1\nbranch: issue/623\nsteps: [step0119]\n"
        "layers: [static, unit, docs]\n"
    )
    assert select(tmp_path, "issue/623", False, auto_focus=True).mode == "focused"


@pytest.mark.parametrize("branch", ["dev", "main"])
@pytest.mark.parametrize("request_kind", ["absent", "stale", "malformed", "owned"])
def test_permanent_draft_keeps_light_feedback(tmp_path, branch, request_kind):
    """Permanent-lane drafts never consume a temporary build request."""
    (tmp_path / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0126\nrun_strategy: continue-on-error\n"
        "steps: {step0126: [static, unit, integration, docs, backend]}\n"
    )
    requests = {
        "stale": (
            "schema: 1\nbranch: issue/old\nsteps: [step0125]\nlayers: [backend]\n"
        ),
        "malformed": "invalid: [",
        "owned": (
            f"schema: 1\nbranch: {branch}\nsteps: [step0126]\nlayers: [backend]\n"
        ),
    }
    if request_kind != "absent":
        (tmp_path / "build.yml").write_text(requests[request_kind])

    draft = select(tmp_path, branch, False, auto_focus=True)
    ready = select(tmp_path, branch, False, active_step=True)
    assert draft.steps == {"step0126": ["static", "unit", "docs"]}
    assert draft.mode == "focused" and draft.scope == "selected"
    assert draft.strategy == "fail-fast"
    assert draft.strategy_source == "automatic draft default"
    assert draft.automatic_draft
    assert not draft.model_collections and not draft.targeted_feedback
    assert ready.steps == {
        "step0126": ["static", "unit", "integration", "docs", "backend"]
    }
    assert ready.mode == "qualification" and ready.scope == "active-step"
    assert ready.strategy == "continue-on-error"
    assert not ready.automatic_draft


def test_active_root_priority_from_ci_and_owned_build(tmp_path):
    (tmp_path / "modules/build").mkdir(parents=True)
    (tmp_path / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0128\n"
        "steps: {step0128: [static, unit, docs, integration, backend]}\n"
    )
    request = tmp_path / "build.yml"
    request.write_text(
        "schema: 1\nbranch: issue/698\nsteps: [step0128]\n"
        "layers: [unit, static, docs, integration, backend]\n"
    )
    ready = select(tmp_path, "issue/698", False, active_step=True)
    draft = select(tmp_path, "issue/698", False, auto_focus=True)
    assert ready.steps == {
        "step0128": ["static", "unit", "docs", "integration", "backend"]
    }
    assert draft.steps == {
        "step0128": ["unit", "static", "docs", "integration", "backend"]
    }
    assert draft.mode == "focused"
    request.write_text(request.read_text().replace("unit, static", "static, unit"))
    matching = select(tmp_path, "issue/698", False, auto_focus=True)
    assert matching.steps == ready.steps
    assert matching.mode == "qualification"
    request.write_text(
        request.read_text().replace(
            "static, unit, docs, integration, backend", "backend, docs"
        )
    )
    with pytest.raises(ValueError, match="backend must follow"):
        select(tmp_path, "issue/698", False, auto_focus=True)
    request.write_text(request.read_text().replace("backend, docs", "backend"))
    assert select(tmp_path, "issue/698", False, auto_focus=True).steps == {
        "step0128": ["backend"]
    }
    assert select(tmp_path, "dev", False, active_step=True).steps == ready.steps


@pytest.fixture
def direct_root(tmp_path):
    """Provide one active source with two primary and two excluded modules."""
    (tmp_path / "pyproject.toml").touch()
    (tmp_path / "modules/build").mkdir(parents=True)
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0131\n"
        "steps: {step0131: [static, unit, docs, integration, backend]}\n"
    )
    tests = tmp_path / "tests/backend"
    tests.mkdir(parents=True)
    for name in ("box", "hole", "consumer", "retired"):
        (tests / f"test_{name}.py").touch()
    (tests / "helper.py").touch()
    (tmp_path / "tests/unit").mkdir()
    (tmp_path / "qualification.yml").write_text(
        json.dumps(
            {
                "schema": 1,
                "primary": ["test_box.py", "test_hole.py"],
                "extended": ["test_consumer.py"],
                "retired": ["test_retired.py"],
            }
        )
    )
    return tmp_path


def _direct_request(root, paths, *, layers=None, extra=None):
    data = {
        "schema": 1,
        "branch": "issue/734",
        "steps": ["step0131"],
        "layers": layers or ["static", "unit", "docs", "integration", "backend"],
        "library_tests": paths,
        **(extra or {}),
    }
    (root / "build.yml").write_text(json.dumps(data))


def test_direct_path_selection_is_exploratory(direct_root):
    _direct_request(direct_root, ["backend/test_box.py"])
    draft = select(direct_root, "issue/734", False, auto_focus=True)
    assert draft.mode == "focused" and draft.scope == "selected"
    assert draft.library_tests == ("backend/test_box.py",)
    assert resolve_library_tests(direct_root, draft.library_tests) == (
        "backend/test_box.py",
    )
    manual = select(direct_root, "issue/734", True)
    assert manual.library_tests == draft.library_tests
    for branch in ("issue/734", "dev", "main"):
        ready = select(direct_root, branch, False, active_step=True)
        assert ready.mode == "qualification" and not ready.library_tests
        assert ready.steps == draft.steps


def test_direct_paths_expand_directory_without_duplicate_modules(direct_root):
    _direct_request(direct_root, ["backend/", "backend\\test_box.py"])
    draft = select(direct_root, "issue/734", False, auto_focus=True)
    assert draft.library_tests == ("backend", "backend/test_box.py")
    assert resolve_library_tests(direct_root, draft.library_tests) == (
        "backend/test_box.py",
        "backend/test_hole.py",
    )


def test_all_library_tests_keeps_complete_draft(direct_root):
    _direct_request(direct_root, "all")
    result = select(direct_root, "issue/734", False, auto_focus=True)
    assert result.mode == "qualification" and result.scope == "active-step"
    assert not result.library_tests


@pytest.mark.parametrize(
    "paths",
    [
        [],
        None,
        "backend/test_box.py",
        [""],
        [True],
        ["."],
        ["../tests/backend/test_box.py"],
        ["/backend/test_box.py"],
        ["C:/backend/test_box.py"],
        ["backend/test_box.py", "backend\\test_box.py"],
        ["backend/test_box.py", "backend/test_missing.py"],
        ["backend/test_consumer.py"],
        ["backend/test_box.py", "backend/test_retired.py"],
        ["backend/helper.py"],
        ["unit"],
        ["backend/test_box.py::test_box"],
        ["backend/test_*.py"],
    ],
)
def test_direct_paths_fail_closed(direct_root, paths):
    _direct_request(direct_root, paths)
    with pytest.raises(ValueError):
        select(direct_root, "issue/734", False, auto_focus=True)


def test_direct_paths_require_backend_and_reject_groups(direct_root):
    _direct_request(direct_root, ["backend/test_box.py"], layers=["unit"])
    with pytest.raises(ValueError, match="backend layer"):
        select(direct_root, "issue/734", False, auto_focus=True)
    _direct_request(
        direct_root,
        "all",
        extra={"model_collections": ["core"], "risk_reason": "old request"},
    )
    with pytest.raises(ValueError, match="instead of model collections"):
        select(direct_root, "issue/734", False, auto_focus=True)
    data = json.loads((direct_root / "build.yml").read_text())
    del data["library_tests"]
    (direct_root / "build.yml").write_text(json.dumps(data))
    with pytest.raises(ValueError, match="Use library_tests"):
        select(direct_root, "issue/734", False, auto_focus=True)


def test_direct_path_rejects_symlink_alias(direct_root):
    alias = direct_root / "tests/alias"
    alias.symlink_to(direct_root / "tests/backend", target_is_directory=True)
    _direct_request(direct_root, ["alias/test_box.py"])
    with pytest.raises(ValueError, match="Unsafe library test path"):
        select(direct_root, "issue/734", False, auto_focus=True)


@pytest.fixture
def package_request_root(tmp_path):
    (tmp_path / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0131\n"
        "steps: {step0131: [static, unit, docs, integration, backend]}\n"
        "modules:\n"
        "  draft: auto\n"
        "  static: [common, build]\n"
        "  ready: {required: [build], affected: true}\n"
        "  permanent: {required: [build], affected: false}\n"
    )
    for name, deps in (("common", []), ("build", ["forge-dev-common==0.1.0"])):
        folder = tmp_path / "modules" / name
        folder.mkdir(parents=True)
        (folder / "ci.yml").write_text(
            json.dumps({"schema": 1, "id": name, "kind": "python", "impact": "self"})
        )
        (folder / "pyproject.toml").write_text(
            f'[project]\nname = "forge-dev-{name}"\ndependencies = {json.dumps(deps)}\n'
        )
    return tmp_path


@pytest.mark.parametrize(
    ("request_fields", "expected_steps", "expected_modules"),
    [
        ({"modules": ["build"]}, {}, ("build",)),
        (
            {"steps": ["step0131"], "layers": ["unit"]},
            {"step0131": ["unit"]},
            (),
        ),
        (
            {"steps": ["step0131"], "layers": ["unit"], "modules": ["common"]},
            {"step0131": ["unit"]},
            ("common",),
        ),
    ],
)
def test_explicit_request_resolves_one_plan(
    package_request_root, monkeypatch, request_fields, expected_steps, expected_modules
):
    monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    root = package_request_root
    (root / "build.yml").write_text(
        json.dumps({"schema": 1, "branch": "issue/1140", **request_fields})
    )
    plan = select(root, "issue/1140", False, auto_focus=True)
    assert plan.steps == expected_steps
    assert plan.module_names == expected_modules
    assert plan.module_static_names == expected_modules
    assert plan.module_mode == "source"
    assert plan.request_source == "build.yml"
    assert not plan.pages_preview
    permanent = select(root, "dev", False, active_step=True)
    assert permanent.module_names == ("build",)
    assert permanent.module_static_names == ("build", "common")
    assert permanent.module_mode == "installed"
    assert permanent.steps == {
        "step0131": ["static", "unit", "docs", "integration", "backend"]
    }


def test_unknown_explicit_owner_is_rejected(package_request_root, monkeypatch):
    monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    root = package_request_root
    (root / "build.yml").write_text(
        '{"schema": 1, "branch": "issue/1140", "modules": ["missing"]}'
    )
    with pytest.raises(ValueError, match="Unknown requested module"):
        select(root, "issue/1140", False, auto_focus=True)


def test_module_only_plan_retains_exact_checkout(package_request_root, monkeypatch):
    from forge_dev_tools.runner import write_test_plan

    root = package_request_root
    monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    (root / "build.yml").write_text(
        '{"schema": 1, "branch": "issue/1140", "modules": ["build"]}'
    )
    plan = select(root, "issue/1140", True)
    assert plan.module_policy

    def git(*args, **kwargs):
        assert kwargs["cwd"] == root
        return "b" * 40 if args[0][1] == "rev-parse" else f"{'a' * 40} {'c' * 40}"

    monkeypatch.setattr(subprocess, "check_output", git)
    monkeypatch.setenv("GITHUB_RUN_ID", "123")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "workflow_dispatch")
    write_test_plan(root, plan, "a" * 40, "issue/1140")
    result = json.loads((root / "build/test-plan.json").read_text())
    assert result["steps"] == {}
    assert result["module_names"] == ["build"]
    assert result["module_static_names"] == ["build"]
    assert result["module_mode"] == "source"
    assert result["source_sha"] == "a" * 40
    assert result["tree_sha"] == "b" * 40
    assert result["base_sha"] == "c" * 40
    assert result["run_id"] == 123
    assert result["run_attempt"] == 1
