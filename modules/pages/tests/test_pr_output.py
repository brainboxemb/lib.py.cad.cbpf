import io
import json
import os
import subprocess
import zipfile
from pathlib import Path

import pytest

from forge_dev_tools.pr_output import (
    PROutput,
    StaleEvidence,
    extract_evidence,
    main,
    resolve_claim,
)

REPO = "owner/repo"
SHA = "a" * 40


def test_claim_validation() -> None:
    pr = {
        "number": 7,
        "state": "open",
        "labels": [{"name": "pr-output"}],
        "head": {"repo": {"full_name": REPO}, "sha": SHA},
        "base": {"ref": "dev", "sha": SHA},
    }
    assert resolve_claim(pr, REPO, SHA)["status"] == "claimed"
    assert resolve_claim(pr, REPO, "")["status"] == "waiting"
    pr["head"]["repo"]["full_name"] = "fork/repo"
    assert resolve_claim(pr, REPO, SHA)["status"] == "ineligible"
    pr["head"]["repo"]["full_name"] = REPO
    pr["state"] = "closed"
    assert resolve_claim(pr, REPO, SHA)["status"] == "ineligible"


def test_exclusive_claim(monkeypatch, tmp_path: Path) -> None:
    publisher = PROutput(REPO, tmp_path)
    monkeypatch.setattr(publisher, "_api", lambda *a, **k: [[]])
    assert publisher.claim() == {"status": "unclaimed", "claims": []}
    monkeypatch.setattr(
        publisher,
        "_api",
        lambda *a, **k: [
            [
                {"number": 1, "pull_request": {}},
                {"number": 2, "pull_request": {}},
            ]
        ],
    )
    assert publisher.claim() == {"status": "conflict", "claims": [1, 2]}


def test_evidence_revision_and_path_validation(tmp_path: Path) -> None:
    entries = {
        "summary.json": json.dumps({"source_sha": SHA, "mode": "qualification"}),
        "step0001/manifest.json": json.dumps({"source_sha": SHA}),
        "step0001/tests/unit.xml": "<testsuite/>",
    }
    extract_evidence(_archive(entries), tmp_path, SHA)
    assert (tmp_path / "step0001/tests/unit.xml").is_file()
    with pytest.raises(StaleEvidence):
        extract_evidence(_archive(entries), tmp_path, "b" * 40)
    with pytest.raises(ValueError, match="Unexpected evidence path"):
        extract_evidence(
            _archive({**entries, "lib/cbpf/__init__.py": "not evidence"}),
            tmp_path,
            SHA,
        )
    with pytest.raises(ValueError, match="Unexpected evidence path"):
        extract_evidence(
            _archive({**entries, "step0001/../../outside": "unsafe"}), tmp_path, SHA
        )
    with pytest.raises(ValueError, match="Unexpected evidence path"):
        extract_evidence(
            _archive({**entries, "step0001/.git/config": "unsafe"}), tmp_path, SHA
        )


def test_coordinate_named_candidate_evidence_is_data_only(tmp_path: Path) -> None:
    name = "step0107/examples/inferred_hole_0_(0, 0, -5)/native-sessions/launch.log"
    entries = {
        "summary.json": json.dumps({"source_sha": SHA, "mode": "qualification"}),
        "step0107/manifest.json": json.dumps({"source_sha": SHA}),
        name: "native log",
    }
    extract_evidence(_archive(entries), tmp_path, SHA)
    assert (tmp_path / name).read_text() == "native log"
    for unsafe in (
        "step0107/examples/../outside",
        "step0107/examples//alias",
        "step0107/examples/./alias",
        "step0107/examples/ trailing",
        "step0107/examples/trailing ",
        "step0107/examples/.git/config",
        "step0107/examples/a;command",
        "lib/cbpf/__init__.py",
    ):
        with pytest.raises(ValueError, match="Unexpected evidence path"):
            extract_evidence(_archive({**entries, unsafe: "unsafe"}), tmp_path, SHA)


def test_replacement_isolated_and_claim_guard(monkeypatch, tmp_path: Path) -> None:
    origin = tmp_path / "origin.git"
    root = tmp_path / "source"
    output = tmp_path / "evidence"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "main", str(root))
    _git(root, "config", "user.name", "Test")
    _git(root, "config", "user.email", "test@example.invalid")
    (root / "source.txt").write_text("source", encoding="utf-8")
    _git(root, "add", ".")
    _git(root, "commit", "-m", "source")
    _git(root, "remote", "add", "origin", str(origin))
    _git(root, "push", "origin", "HEAD:main", "HEAD:build/main", "HEAD:build/dev")
    output.mkdir()
    (output / "owner.json").write_text("first", encoding="utf-8")
    (output / "old.json").touch()
    publisher = PROutput(REPO, root)
    claim = {"status": "claimed", "pr": 1}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    assert publisher.replace(output, claim, project=_project) is True
    assert _git(origin, "show", "build/test:owner.json") == "first"
    first = _git(origin, "rev-parse", "build/test")
    assert _doc_identity(origin) == first
    assert publisher.replace(output, claim, project=_project) is False
    assert _git(origin, "rev-parse", "build/test") == first
    (output / "old.json").unlink()
    (output / "owner.json").write_text("second", encoding="utf-8")
    assert publisher.replace(output, claim, project=_project) is True
    assert _git(origin, "show", "build/test:owner.json") == "second"
    assert _doc_identity(origin) == _git(origin, "rev-parse", "build/test")
    assert "old.json" not in _git(origin, "ls-tree", "--name-only", "build/test")
    for lane in ("main", "dev"):
        assert _git(origin, "show", f"build/{lane}:source.txt") == "source"
    monkeypatch.setattr(publisher, "claim", lambda: {"status": "unclaimed"})
    (output / "owner.json").write_text("rejected", encoding="utf-8")
    with pytest.raises(RuntimeError, match="claim changed"):
        publisher.replace(output, claim, project=_project)
    assert _git(origin, "show", "build/test:owner.json") == "second"


def test_publish_from_shallow_trusted_checkout(monkeypatch, tmp_path: Path) -> None:
    origin = tmp_path / "origin.git"
    source = tmp_path / "source"
    checkout = tmp_path / "checkout"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "main", str(source))
    _git(source, "config", "user.name", "Test")
    _git(source, "config", "user.email", "test@example.invalid")
    path = source / "source.txt"
    path.write_text("first", encoding="utf-8")
    _git(source, "add", ".")
    _git(source, "commit", "-m", "first")
    path.write_text("second", encoding="utf-8")
    _git(source, "commit", "-am", "second")
    _git(source, "remote", "add", "origin", str(origin))
    _git(source, "push", "origin", "HEAD:main", "HEAD:build/dev")
    _git(
        tmp_path, "clone", "--depth", "1", "-b", "main", origin.as_uri(), str(checkout)
    )
    assert _git(checkout, "rev-parse", "--is-shallow-repository") == "true"

    publisher = PROutput(REPO, checkout)
    claim = {"status": "unclaimed", "claims": []}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    assert publisher.publish() is True
    first = _git(origin, "rev-parse", "build/test")
    first_doc = _git(origin, "rev-parse", "doc/test")
    assert publisher.publish() is False
    assert _git(origin, "rev-parse", "build/test") == first
    assert _git(origin, "rev-parse", "doc/test") == first_doc
    claim = {"status": "conflict", "claims": [1, 2]}
    assert publisher.publish() is True
    assert json.loads(_git(origin, "show", "build/test:owner.json")) == claim
    assert _git(origin, "show", "build/dev:source.txt") == "second"
    assert _git(checkout, "rev-parse", "HEAD") == _git(origin, "rev-parse", "main")


@pytest.mark.parametrize("changed", [True, False])
def test_main_reports_successful_evidence_change(monkeypatch, tmp_path, changed):
    output = tmp_path / "github-output"
    output.write_text("previous=value\n", encoding="utf-8")
    monkeypatch.setenv("GITHUB_REPOSITORY", REPO)
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    monkeypatch.setattr(PROutput, "publish", lambda self: changed)
    main()
    expected = "true" if changed else "false"
    assert output.read_text(encoding="utf-8") == f"previous=value\nchanged={expected}\n"


def test_atomic_test_slot_bootstrap_refresh_release(monkeypatch, tmp_path: Path):
    origin, root, output, publisher = _slot(tmp_path)
    claim = {"status": "published", "pr": 7, "merge_sha": SHA}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    (output / "owner.json").write_text(json.dumps(claim))
    (output / "old.json").write_text("candidate result")

    # Bootstrap the new pair; a previously retained compatibility ref is
    # frozen and must not be changed by later publications.
    assert publisher.replace(output, claim, project=_project)
    legacy = _git(origin, "rev-parse", "build/test")
    _git(origin, "update-ref", "refs/heads/build/pr", legacy)
    first_doc = _git(origin, "rev-parse", "doc/test")
    assert _doc_identity(origin) == legacy
    assert not publisher.replace(output, claim, project=_project)
    assert _git(origin, "rev-parse", "doc/test") == first_doc

    # Release the claim: remove all stale evidence and replace both lanes.
    claim = {"status": "unclaimed", "claims": []}
    (output / "old.json").unlink()
    (output / "owner.json").write_text(json.dumps(claim))
    assert publisher.replace(output, claim, project=_project)
    build = _git(origin, "rev-parse", "build/test")
    assert build != legacy
    assert _git(origin, "rev-parse", "build/pr") == legacy
    assert _git(origin, "rev-parse", "build/test^") == legacy
    assert _git(origin, "rev-parse", "doc/test^") == first_doc
    assert _doc_identity(origin) == build
    assert _git(origin, "ls-tree", "--name-only", "build/test") == "owner.json"
    assert json.loads(_git(origin, "show", "build/test:owner.json")) == claim
    assert _git(root, "rev-parse", "HEAD") == _git(origin, "rev-parse", "main")
    for lane in ("main", "dev"):
        assert _git(origin, "show", f"build/{lane}:source.txt") == "source"


def test_atomic_test_slot_rejects_projection_failure_and_claim_loss(
    monkeypatch, tmp_path: Path
):
    origin, _, output, publisher = _slot(tmp_path)
    claim = {"status": "waiting", "pr": 7}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    (output / "owner.json").write_text(json.dumps(claim))
    assert publisher.replace(output, claim, project=_project)
    before = _slot_refs(origin)
    (output / "owner.json").write_text("new candidate")

    def fail(_evidence, _projection):
        raise ValueError("projection failed")

    with pytest.raises(ValueError, match="projection failed"):
        publisher.replace(output, claim, project=fail)
    assert _slot_refs(origin) == before

    def lost(evidence, projection):
        _project(evidence, projection)
        monkeypatch.setattr(publisher, "claim", lambda: {"status": "conflict"})

    with pytest.raises(RuntimeError, match="claim changed"):
        publisher.replace(output, claim, project=lost)
    assert _slot_refs(origin) == before


def test_atomic_test_slot_rejects_moved_target_tips(monkeypatch, tmp_path):
    origin, _, output, publisher = _slot(tmp_path)
    claim = {"status": "waiting", "pr": 7}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    (output / "owner.json").write_text(json.dumps(claim))
    assert publisher.replace(output, claim, project=_project)
    before = _slot_refs(origin)
    (output / "owner.json").write_text("updated")

    def moved(evidence, projection):
        _project(evidence, projection)
        _git(origin, "update-ref", "refs/heads/doc/test", "main")

    with pytest.raises(RuntimeError, match="target moved"):
        publisher.replace(output, claim, project=moved)
    assert _slot_refs(origin)[0] == before[0]
    _git(origin, "update-ref", "refs/heads/doc/test", before[1])

    def moved_build(evidence, projection):
        _project(evidence, projection)
        _git(origin, "update-ref", "refs/heads/build/test", "main")

    with pytest.raises(RuntimeError, match="target moved"):
        publisher.replace(output, claim, project=moved_build)
    assert _slot_refs(origin)[1] == before[1]


def test_atomic_test_slot_rejects_all_refs_if_doc_push_denied(monkeypatch, tmp_path):
    origin, _, output, publisher = _slot(tmp_path)
    claim = {"status": "waiting", "pr": 7}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    (output / "owner.json").write_text(json.dumps(claim))
    assert publisher.replace(output, claim, project=_project)
    before = _slot_refs(origin)
    (output / "owner.json").write_text("updated")
    hook = origin / "hooks/update"
    hook.write_text('#!/bin/sh\n[ "$1" != "refs/heads/doc/test" ]\n')
    hook.chmod(0o755)
    with pytest.raises(subprocess.CalledProcessError):
        publisher.replace(output, claim, project=_project)
    assert _slot_refs(origin) == before


def test_atomic_replacement_does_not_fetch_removed_evidence_blob(
    monkeypatch, tmp_path: Path
):
    origin, _, output, publisher = _slot(tmp_path)
    _git(origin, "config", "uploadpack.allowFilter", "true")
    claim = {"status": "published", "pr": 7}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    (output / "owner.json").write_text(json.dumps(claim))
    (output / "old.json").write_text("unique removed native evidence")
    assert publisher.replace(output, claim, project=_project)
    old = _git(origin, "rev-parse", "build/test:old.json")
    fresh = tmp_path / "fresh"
    _git(
        tmp_path,
        "clone",
        "--depth=1",
        "--single-branch",
        "-b",
        "main",
        origin.as_uri(),
        str(fresh),
    )
    publisher = PROutput(REPO, fresh)
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    (output / "old.json").unlink()
    (output / "owner.json").write_text("new result")
    assert publisher.replace(output, claim, project=_project)
    assert _git(origin, "ls-tree", "--name-only", "build/test") == "owner.json"
    assert _doc_identity(origin) == _git(origin, "rev-parse", "build/test")
    missing = subprocess.run(
        ["git", "cat-file", "-e", old],
        cwd=fresh,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
        capture_output=True,
        check=False,
    )
    assert missing.returncode != 0, "Previous evidence blob was downloaded"


def test_actual_test_projection_preserves_owner_source_and_stale_base(
    monkeypatch, tmp_path: Path
):
    origin, root, output, publisher = _slot(tmp_path)
    main_sha = _git(root, "rev-parse", "HEAD")
    _git(root, "switch", "-c", "candidate")
    (root / "README.md").write_text("exact candidate source")
    (root / "step.txt").write_text("step0107\n")
    _git(root, "add", ".")
    _git(root, "commit", "-m", "candidate")
    candidate = _git(root, "rev-parse", "HEAD")
    _git(root, "push", "origin", "HEAD:dev")
    _git(root, "switch", "main")
    claim = {
        "status": "claimed",
        "pr": 7,
        "head_sha": candidate,
        "merge_sha": candidate,
        "base": "dev",
        "base_sha": main_sha,
    }
    owner = {**claim, "status": "published", "run_id": 1, "conclusion": "success"}
    (output / "owner.json").write_text(json.dumps(owner))
    step = output / "step0107"
    step.mkdir()
    (step / "manifest.json").write_text(
        json.dumps({"source_sha": candidate, "result": "passed"})
    )
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    assert publisher.replace(output, claim, project=publisher._project)
    build = _git(origin, "rev-parse", "build/test")
    manifest = json.loads(_git(origin, "show", "doc/test:manifest.json"))
    assert manifest["inputs"] == {
        "build/test": build,
        "dev": candidate,
        "renderer": main_sha,
    }
    assert manifest["owner"] == owner
    assert manifest["source_available"] is True
    assert _git(origin, "show", "doc/test:source/README.md") == "exact candidate source"
    page = _git(origin, "show", "doc/test:content/test/_index.md")
    assert build in page
    assert "Stale: the target branch has changed" in page
    assert "Candidate evidence only" in page
    assert not publisher.replace(output, claim, project=publisher._project)

    # The current base tip must remain unchanged after projection, even if
    # a cached claim API response still describes the old base.
    before = _slot_refs(origin)

    def moved(evidence, projection):
        guards = publisher._project(evidence, projection)
        _git(origin, "update-ref", "refs/heads/dev", main_sha)
        return guards

    with pytest.raises(RuntimeError, match="source or renderer moved"):
        publisher.replace(output, claim, project=moved)
    assert _slot_refs(origin) == before

    # Release through the actual public publisher, not a synthetic callback.
    claim = {"status": "unclaimed", "claims": []}
    assert publisher.publish()
    build = _git(origin, "rev-parse", "build/test")
    manifest = json.loads(_git(origin, "show", "doc/test:manifest.json"))
    assert manifest["owner"] == claim
    assert manifest["source_available"] is False
    assert manifest["inputs"] == {"build/test": build, "renderer": main_sha}
    assert "unclaimed" in _git(origin, "show", "doc/test:content/test/_index.md")
    assert "source" not in _git(origin, "ls-tree", "--name-only", "doc/test")
    assert _git(origin, "ls-tree", "--name-only", "build/test") == "owner.json"


def test_real_three_lane_projection_composes_independent_pages_inputs(
    monkeypatch, tmp_path: Path
):
    from forge_dev_tools.pages.doc_compose import compose_lane
    from forge_dev_tools.pages.doc_projection import project_lane
    from forge_dev_tools.pages.generator import SiteGenerator
    from forge_dev_tools.pages.git_source import GitSource

    origin, root, _, publisher = _slot(tmp_path)
    _git(root, "push", "origin", "HEAD:dev")
    for ref in ("main", "dev", "build/main", "build/dev"):
        _git(root, "fetch", "origin", f"+refs/heads/{ref}:refs/remotes/origin/{ref}")
    claim = {"status": "unclaimed", "claims": []}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    assert publisher.publish()
    reader = GitSource(root)
    for lane in ("main", "dev"):
        projection = tmp_path / f"doc-{lane}"
        project_lane(reader, REPO, lane, projection, independent=True)
        commit = publisher._stage(projection, None, f"doc {lane}")
        _git(root, "push", "origin", f"{commit}:refs/heads/doc/{lane}")
    composed = tmp_path / "composed"
    expected = {}
    for lane in ("main", "dev", "test"):
        expected.update(compose_lane(root, REPO, lane, composed / lane))

    _git(
        root, "fetch", "origin", "+refs/heads/build/test:refs/remotes/origin/build/test"
    )
    combined = tmp_path / "combined"
    for lane in ("main", "dev", "test"):
        SiteGenerator(reader, REPO).generate_lane(
            lane,
            combined / "content",
            combined / "history-content",
            data_root=combined / "data",
            independent=True,
        )

    def files(directory):
        return {
            path.relative_to(directory).as_posix(): path.read_bytes()
            for path in directory.rglob("*")
            if path.is_file()
        }

    actual = {}
    for lane in ("main", "dev", "test"):
        for path, content in files(composed / lane).items():
            assert path not in actual
            actual[path] = content
    assert actual == files(combined)
    assert expected["build/test"] == _git(origin, "rev-parse", "build/test")
    assert expected["doc/test"] == _git(origin, "rev-parse", "doc/test")


def _slot(tmp_path):
    origin = tmp_path / "origin.git"
    root = tmp_path / "source"
    output = tmp_path / "evidence"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "main", str(root))
    _git(root, "config", "user.name", "Test")
    _git(root, "config", "user.email", "test@example.invalid")
    (root / "source.txt").write_text("source")
    _git(root, "add", ".")
    _git(root, "commit", "-m", "source")
    _git(root, "remote", "add", "origin", str(origin))
    _git(root, "push", "origin", "HEAD:main", "HEAD:build/main", "HEAD:build/dev")
    output.mkdir()
    return origin, root, output, PROutput(REPO, root)


def _project(evidence: str, projection: Path) -> None:
    (projection / "manifest.json").write_text(json.dumps({"build_sha": evidence}))


def _doc_identity(origin: Path) -> str:
    return json.loads(_git(origin, "show", "doc/test:manifest.json"))["build_sha"]


def _slot_refs(origin: Path) -> tuple[str, ...]:
    return tuple(_git(origin, "rev-parse", ref) for ref in ("build/test", "doc/test"))


def _archive(entries: dict[str, str]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for path, content in entries.items():
            archive.writestr(path, content)
    return buffer.getvalue()


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()
