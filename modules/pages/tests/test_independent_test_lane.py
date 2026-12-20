"""Prove the TEST source boundary with separate repositories and real Git refs."""

import builtins
import hashlib
import json
import runpy
import shutil
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages import site_build, test_lane
from forge_dev_tools.pages.git_snapshot import stage
from forge_dev_tools.pages.inputs.test_evidence import ClaimEvidenceSource
from forge_dev_tools.pages.workflow import test_slot

REPO = "owner/repo"


@pytest.fixture
def slot(tmp_path, monkeypatch):
    origin = tmp_path / "origin.git"
    trusted = tmp_path / "trusted"
    candidate = tmp_path / "candidate"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "main", str(trusted))
    _git(trusted, "config", "user.name", "Test")
    _git(trusted, "config", "user.email", "test@example.invalid")
    _write(trusted / "README.md", "Trusted source")
    _write(trusted / "step.txt", "step0136\n")
    _site(trusted, "trusted-template")
    _git(trusted, "add", ".")
    _git(trusted, "commit", "-m", "trusted")
    _git(trusted, "remote", "add", "origin", str(origin))
    _git(trusted, "push", "origin", "HEAD:main", "HEAD:dev")
    main = _git(trusted, "rev-parse", "HEAD")
    _git(tmp_path, "clone", "-b", "main", str(origin), str(candidate))
    _git(candidate, "config", "user.name", "Test")
    _git(candidate, "config", "user.email", "test@example.invalid")
    _write(candidate / "README.md", "Exact candidate source")
    _site(candidate, "candidate-only-template")
    _git(candidate, "add", ".")
    _git(candidate, "commit", "-m", "candidate")
    merge = _git(candidate, "rev-parse", "HEAD")
    claim = {
        "status": "claimed",
        "pr": 7,
        "head_sha": merge,
        "merge_sha": merge,
        "base": "dev",
        "base_sha": main,
    }
    monkeypatch.setattr(ClaimEvidenceSource, "claim", lambda self: dict(claim))

    def collect(self, selected, output):
        assert selected == claim
        _write(
            output / "step0136/manifest.json",
            json.dumps({"source_sha": merge, "result": "passed"}),
        )
        return {"status": "published", "run_id": 1, "conclusion": "success"}

    monkeypatch.setattr(ClaimEvidenceSource, "collect", collect)
    published = tmp_path / "published"
    _write(published / "index.html", "stable bytes")
    _write(published / "dev/index.html", "development bytes")
    _write(published / "test/index.html", "old candidate")
    commit = stage(trusted, published, None, "pages baseline")
    _git(trusted, "push", "origin", f"{commit}:refs/heads/gh-pages")
    return origin, trusted, candidate, claim


@pytest.mark.parametrize("actual_hugo", [False, True])
def test_candidate_produces_its_own_site(slot, tmp_path, monkeypatch, actual_hugo):
    origin, trusted, candidate, claim = slot
    if actual_hugo and shutil.which("hugo") is None:
        pytest.skip("Hugo is not installed")
    if not actual_hugo:
        monkeypatch.setattr(site_build, "render_lane", _render_fixture)
    preparation = tmp_path / "preparation"
    before = _git(origin, "show-ref")
    context = test_slot.prepare(trusted, REPO, preparation)
    digest = hashlib.sha256((preparation / "context.json").read_bytes()).hexdigest()
    assert context["renderer"] == claim["merge_sha"]
    assert context["trusted"] != context["renderer"]
    assert _git(origin, "show-ref") == before

    # The trusted driver runs against the selected source. An older
    # candidate need not have the new trusted-only claim/evidence reader.
    real_import = builtins.__import__

    def candidate_import(name, *args, **kwargs):
        if name in {
            "forge_dev_tools.pages.inputs.test_evidence",
            "forge_dev_tools.pages.workflow.test_slot",
            "forge_dev_tools.pages.git_snapshot",
            "forge_dev_tools.pages.publish",
            "forge_dev_tools.pr_output",
        }:
            raise AssertionError(f"Trusted claim reader imported by renderer: {name}")
        return real_import(name, *args, **kwargs)

    with monkeypatch.context() as render_only:
        render_only.setattr(builtins, "__import__", candidate_import)
        trusted_driver = runpy.run_path(str(Path(test_lane.__file__)))
        trusted_driver["render"](candidate, REPO, preparation, digest)
    projection = candidate / "build/projection"
    site = candidate / "build/lane/public"
    manifest = json.loads((projection / "manifest.json").read_text())
    assert manifest["inputs"] == {
        "build/test": context["build"],
        "dev": claim["base_sha"],
        "renderer": claim["merge_sha"],
    }
    assert manifest["source_available"] is True
    assert (projection / "source/README.md").read_text() == "Exact candidate source"
    assert "candidate-only-template" in (site / "index.html").read_text()
    assert "trusted-template" not in (site / "index.html").read_text()
    if actual_hugo:
        assert '<meta name="googlebot" content="noindex, follow">' in (
            site / "index.html"
        ).read_text()
    assert _git(origin, "show-ref") == before

    main_blob = _git(origin, "rev-parse", "gh-pages:index.html")
    dev_tree = _git(origin, "rev-parse", "gh-pages:dev")
    test_slot.publish(trusted, REPO, preparation, projection, site, digest)
    assert _git(origin, "rev-parse", "build/test") == context["build"]
    assert json.loads(_git(origin, "show", "doc/test:manifest.json")) == manifest
    assert "candidate-only-template" in _git(origin, "show", "gh-pages:test/index.html")
    assert _git(origin, "rev-parse", "gh-pages:index.html") == main_blob
    assert _git(origin, "rev-parse", "gh-pages:dev") == dev_tree
    assert _git(origin, "rev-parse", "main") == context["trusted"]
    assert _git(origin, "rev-parse", "dev") == claim["base_sha"]


def test_rejects_moved_claim_and_mismatched_data(slot, tmp_path, monkeypatch):
    origin, trusted, candidate, claim = slot
    monkeypatch.setattr(site_build, "render_lane", _render_fixture)
    preparation = tmp_path / "preparation"
    context = test_slot.prepare(trusted, REPO, preparation)
    digest = hashlib.sha256((preparation / "context.json").read_bytes()).hexdigest()
    with pytest.raises(ValueError, match="preparation digest differs"):
        test_lane.render(candidate, REPO, preparation, "0" * 64)
    pack = preparation / "evidence.pack"
    contents = pack.read_bytes()
    pack.write_bytes(contents + b"changed")
    with pytest.raises(ValueError, match="pack digest differs"):
        test_lane.render(candidate, REPO, preparation, digest)
    pack.write_bytes(contents)
    with pytest.raises(RuntimeError, match="checkout differs"):
        test_lane.render(trusted, REPO, preparation, digest)
    test_lane.render(candidate, REPO, preparation, digest)
    projection = candidate / "build/projection"
    site = candidate / "build/lane/public"
    path = projection / "manifest.json"
    original = path.read_text()
    manifest = json.loads(original)
    manifest["inputs"]["renderer"] = context["trusted"]
    path.write_text(json.dumps(manifest))
    before = _git(origin, "show-ref")
    with pytest.raises(ValueError, match="projection differs"):
        test_slot.publish(trusted, REPO, preparation, projection, site, digest)
    path.write_text(original)
    (site / ".gitmodules").write_text("unsafe")
    with pytest.raises(ValueError, match="Unsafe TEST"):
        test_slot.publish(trusted, REPO, preparation, projection, site, digest)
    (site / ".gitmodules").unlink()
    assert _git(origin, "show-ref") == before

    # Moving the base or either target rejects the complete publication.
    _git(candidate, "push", "origin", "HEAD:dev")
    with pytest.raises(RuntimeError, match="target or base moved"):
        test_slot.publish(trusted, REPO, preparation, projection, site, digest)
    _git(origin, "update-ref", "refs/heads/dev", claim["base_sha"])
    _git(origin, "update-ref", "refs/heads/doc/test", context["trusted"])
    with pytest.raises(RuntimeError, match="target or base moved"):
        test_slot.publish(trusted, REPO, preparation, projection, site, digest)
    _git(origin, "update-ref", "-d", "refs/heads/doc/test")
    claim["head_sha"] = "b" * 40
    with pytest.raises(RuntimeError, match="claim changed"):
        test_slot.publish(trusted, REPO, preparation, projection, site, digest)
    assert _git(origin, "show-ref") == before


def test_unclaimed_slot_uses_status_only_source(slot, tmp_path, monkeypatch):
    origin, trusted, _, claim = slot
    claim.clear()
    claim.update({"status": "unclaimed", "claims": []})
    monkeypatch.setattr(site_build, "render_lane", _render_fixture)
    preparation = tmp_path / "preparation"
    context = test_slot.prepare(trusted, REPO, preparation)
    digest = hashlib.sha256((preparation / "context.json").read_bytes()).hexdigest()
    assert context["renderer"] == context["trusted"]
    test_lane.render(trusted, REPO, preparation, digest)
    projection = trusted / "build/projection"
    manifest = json.loads((projection / "manifest.json").read_text())
    assert manifest["source_available"] is False
    assert not (projection / "source").exists()
    assert "unclaimed" in (projection / "content/test/_index.md").read_text()
    test_slot.publish(
        trusted, REPO, preparation, projection, trusted / "build/lane/public", digest
    )
    assert _git(origin, "ls-tree", "--name-only", "build/test") == "owner.json"
    assert "trusted-template" in _git(origin, "show", "gh-pages:test/index.html")


def test_only_matching_qualification_wakes_test():
    claim = {"pr": 7, "head_sha": "a" * 40, "base": "dev"}
    run = {
        "name": "Step qualification",
        "event": "pull_request",
        "head_sha": claim["head_sha"],
        "head_branch": "issue/7",
    }
    assert test_slot.should_refresh({}, {})
    assert test_slot.should_refresh({"workflow_run": {"name": "PR claim change"}}, {})
    assert test_slot.should_refresh({"workflow_run": run}, claim)
    assert not test_slot.should_refresh({"workflow_run": run}, {})
    run["head_sha"] = "b" * 40
    assert not test_slot.should_refresh({"workflow_run": run}, claim)
    run.update(event="push", head_branch="main")
    assert not test_slot.should_refresh({"workflow_run": run}, claim)
    run["head_branch"] = "dev"
    assert test_slot.should_refresh({"workflow_run": run}, claim)


def _site(root: Path, marker: str) -> None:
    _write(root / "site/shared/common.toml", "")
    partial = Path("site/shared/layouts/_partials/custom/head-end.html")
    _write(root / partial, (Path(__file__).resolve().parents[3] / partial).read_text())
    _write(
        root / "site/current/hugo.toml",
        'baseURL = "https://example.invalid/cbpf/"\n'
        '[outputs]\nhome = ["HTML", "RSS", "JSON"]\n'
        '[[menu.main]]\nname = "Stable"\npageRef = "/"\n'
        '[[menu.main]]\nname = "Development"\npageRef = "/dev"\n'
        '[[menu.main]]\nname = "PR preview"\npageRef = "/pr"\n',
    )
    _write(
        root / "site/current/layouts/home.html",
        '<!doctype html><html><head>{{ partial "custom/head-end.html" . }}</head>'
        f"<body>{marker} {{{{ .Content }}}}</body></html>",
    )
    _write(root / "site/current/layouts/section.html", "{{ .Content }}")
    _write(
        root / "site/current/layouts/shortcodes/forge-home-info.html",
        "{{ .Inner | markdownify }}",
    )


def _render_fixture(site, projection, build, lane):
    assert lane == "test"
    assert (projection / "content/test/_index.md").is_file()
    _write(
        build / "public/index.html",
        (site / "current/layouts/home.html").read_text(),
    )


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()
