"""Prove archive immutability and publication with a real local Git remote."""

import hashlib
import json
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools import archive, archive_workflow
from forge_dev_tools.archive import (
    archive_accepted,
    archive_index_path,
    maintenance_entries,
    verify_legacy,
)


@pytest.mark.parametrize(
    "index_path",
    [
        "modules/archive/data/legacy-snapshots.json",
        "docs/history/snapshots.json",
        "docs/dhf/history/snapshots.json",
    ],
)
def test_archive_index_path_resolves_each_layout(index_path: str) -> None:
    assert archive_index_path({index_path, "unrelated.json"}) == index_path


def test_archive_index_path_rejects_mixed_indices() -> None:
    assert archive_index_path(set()) is None
    with pytest.raises(ValueError, match="Mixed historical archive indices"):
        archive_index_path(
            {
                "docs/dhf/history/snapshots.json",
                "modules/archive/data/legacy-snapshots.json",
            }
        )


@pytest.mark.parametrize(
    "index_paths",
    [
        {"docs/history/snapshots.json", "docs/dhf/history/snapshots.json"},
        {"docs/history/snapshots.json", "modules/archive/data/legacy-snapshots.json"},
    ],
)
def test_archive_index_path_rejects_other_mixed_layouts(index_paths: set[str]) -> None:
    with pytest.raises(ValueError, match="Mixed historical archive indices"):
        archive_index_path(index_paths)


@pytest.mark.parametrize("targeted_checkout", [False, True])
@pytest.mark.parametrize("parked", [False, True])
def test_archive_exact_source_and_evidence(
    tmp_path: Path,
    targeted_checkout: bool,
    parked: bool,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _check_archive(
        tmp_path, targeted_checkout, parked, "docs/history/snapshots.json", monkeypatch
    )


@pytest.mark.parametrize("targeted_checkout", [False, True])
@pytest.mark.parametrize("parked", [False, True])
def test_archive_dhf_exact_source_and_evidence(
    tmp_path: Path,
    targeted_checkout: bool,
    parked: bool,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _check_archive(
        tmp_path,
        targeted_checkout,
        parked,
        "docs/dhf/history/snapshots.json",
        monkeypatch,
    )


@pytest.mark.parametrize("targeted_checkout", [False, True])
@pytest.mark.parametrize("parked", [False, True])
def test_archive_module_index_exact_source_and_evidence(
    tmp_path: Path,
    targeted_checkout: bool,
    parked: bool,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _check_archive(
        tmp_path,
        targeted_checkout,
        parked,
        "modules/archive/data/legacy-snapshots.json",
        monkeypatch,
    )


def test_archive_two_consecutive_nonaccepted_steps(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _check_archive(
        tmp_path,
        True,
        True,
        "modules/archive/data/legacy-snapshots.json",
        monkeypatch,
        parked_count=2,
    )


def test_current_accepted_step_order() -> None:
    assert archive._next_accepted_step("step0090") == "step0092"
    assert archive._next_accepted_step("step0132") == "step0133"
    assert archive._next_accepted_step("step0133") == "step0134"
    assert archive._next_accepted_step("step0134") == "step0135"
    assert archive._next_accepted_step("step0135") == "step0136"
    assert archive._next_accepted_step("step0136") == "step0137"


def test_explicit_recovery_archives_exact_old_source_with_current_policy(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Exercise the actual recovery subprocess without installing packages."""
    repo = tmp_path / "accepted-source"
    remote = tmp_path / "remote.git"
    repo.mkdir()
    subprocess.run(["git", "init", "--bare", str(remote)], check=True)

    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True
        ).strip()

    git("init", "-b", "dev")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    (repo / "step0090").mkdir()
    (repo / "step0090/README.md").write_text("previous accepted source")
    git("add", ".")
    git("commit", "-m", "legacy fixture")
    baseline = git("rev-parse", "HEAD")
    tree = git("rev-parse", f"{baseline}:step0090")
    parent = git("commit-tree", tree, "-p", baseline, "-m", "Archive step0090")
    git("branch", "archive/steps", parent)
    git("tag", "snapshot/step0090", parent)
    git("rm", "-r", "step0090")
    index = repo / archive.INDEX
    index.parent.mkdir(parents=True)
    index.write_text(
        json.dumps(
            {
                "schema": 1,
                "archive": "archive/steps",
                "legacy_source": baseline,
                "steps": {
                    "step0090": {
                        "commit": parent,
                        "tree": tree,
                        "legacy_source": baseline,
                        "legacy_path": "step0090",
                    }
                },
            }
        )
    )
    (repo / "ci.yml").write_text(
        "schema: 1\nactive_step: step0092\nsteps: {step0092: [static]}\n"
    )
    (repo / "pyproject.toml").write_text("[project]\nname = 'old-source'\n")
    # Neither the implicit cwd nor the old archive source may be imported.
    shadow = repo / "forge_dev_tools"
    old = repo / "modules/archive/src/forge_dev_tools"
    for folder in (shadow, old):
        folder.mkdir(parents=True)
        (folder / "__init__.py").write_text("raise RuntimeError('old source imported')")
    git("add", ".")
    git("commit", "-m", "qualified old source")
    source = git("rev-parse", "HEAD")
    git("switch", "--orphan", "build/dev")
    (repo / "step0092").mkdir()
    manifest = repo / "step0092/manifest.json"
    data = {
        "source_sha": baseline,
        "branch": "dev",
        "step": "step0092",
        "exploratory": False,
        "result": "passed",
        "native_scope": "primary",
        "gates": dict.fromkeys(
            ("static", "unit", "integration", "docs", "backend"), "passed"
        ),
    }
    manifest.write_text(json.dumps(data))
    git("add", ".")
    git("commit", "-m", "stale evidence")
    stale = git("rev-parse", "HEAD")
    data["source_sha"] = source
    manifest.write_text(json.dumps(data))
    git("add", ".")
    git("commit", "-m", "qualified evidence")
    evidence = git("rev-parse", "HEAD")
    git("switch", "--detach", source)
    git("remote", "add", "origin", str(remote))
    git("push", "origin", "dev", "archive/steps", "build/dev", "--tags")

    # The independent distribution test may import installed tooling. Point the
    # workflow entry at the actual checked-out trusted source, just as Actions does.
    modules = Path(__file__).resolve().parents[2]
    monkeypatch.setattr(
        archive_workflow,
        "__file__",
        str(modules / "archive/src/forge_dev_tools/archive_workflow.py"),
    )
    output = tmp_path / "github-output"
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    real_run = subprocess.run
    setup_calls = []

    def run(command, **kwargs):
        if command[1:2] == ["-I"]:
            assert command[2:] == [
                str(modules / "common/src/forge_dev_tools/source_setup.py"),
                str(modules / "common"),
                str(modules / "archive"),
            ]
            setup_calls.append(command)
            # PyYAML is already present in the module test environment.
            return subprocess.CompletedProcess(command, 0)
        return real_run(command, **kwargs)

    monkeypatch.setattr(archive_workflow.subprocess, "run", run)
    with pytest.raises(subprocess.CalledProcessError):
        archive_workflow.archive_checkout(repo, source, stale, recovery=True)
    assert git("ls-remote", "--refs", "origin", "refs/heads/archive/steps") == (
        f"{parent}\trefs/heads/archive/steps"
    )
    assert not output.exists()
    archive_workflow.archive_checkout(repo, source, evidence, recovery=True)
    assert len(setup_calls) == 2
    assert output.read_text() == "new_step=step0092\n"
    tag = git("ls-remote", "--refs", "origin", "refs/tags/snapshot/step0092")
    commit, ref = tag.split()
    assert ref == "refs/tags/snapshot/step0092"
    assert git("rev-parse", f"{commit}^1") == parent
    assert git("rev-parse", f"{commit}^2") == source
    assert git("rev-parse", f"{commit}^{{tree}}") == git(
        "rev-parse", f"{source}^{{tree}}"
    )
    assert git("rev-parse", "HEAD") == source
    assert not git("status", "--porcelain")
    assert set(git("ls-remote", "--tags", "origin").splitlines()) == {
        f"{parent}\trefs/tags/snapshot/step0090",
        f"{commit}\trefs/tags/snapshot/step0092",
    }


def test_archive_index_rejects_missing_or_multiple_paths(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="exactly one legacy snapshot index"):
        verify_legacy(tmp_path)
    for path in (
        "docs/dhf/history/snapshots.json",
        "modules/archive/data/legacy-snapshots.json",
    ):
        target = tmp_path / path
        target.parent.mkdir(parents=True)
        target.write_text("{}")
    with pytest.raises(ValueError, match="exactly one legacy snapshot index"):
        verify_legacy(tmp_path)


def _check_archive(
    tmp_path: Path,
    targeted_checkout: bool,
    parked: bool,
    index_path: str,
    monkeypatch: pytest.MonkeyPatch,
    *,
    parked_count: int = 1,
) -> None:
    step_name = f"step{2 + (parked_count if parked else 0):04d}"
    parked_steps = frozenset(f"step{n:04d}" for n in range(2, 2 + parked_count))
    repo = tmp_path / "source"
    remote = tmp_path / "remote.git"
    repo.mkdir()
    subprocess.run(["git", "init", "--bare", str(remote)], check=True)

    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True
        ).strip()

    git("init", "-b", "dev")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    for step in ("step0000", "step0001"):
        (repo / step).mkdir()
        (repo / step / "README.md").write_text(step)
    git("add", ".")
    git("commit", "-m", "legacy")
    baseline = git("rev-parse", "HEAD")
    rows = {}
    parent = baseline
    for step in ("step0000", "step0001"):
        tree = git("rev-parse", f"{baseline}:{step}")
        parent = git("commit-tree", tree, "-p", parent, "-m", f"Archive {step}")
        rows[step] = {
            "commit": parent,
            "tree": tree,
            "legacy_source": baseline,
            "legacy_path": step,
        }
    git("branch", "archive/steps", parent)
    git("rm", "-r", "step0000", "step0001")
    (repo / "step.txt").write_text(f"{step_name}\n")
    index = repo / index_path
    index.parent.mkdir(parents=True)
    index.write_text(
        json.dumps(
            {
                "schema": 1,
                "archive": "archive/steps",
                "legacy_source": baseline,
                "steps": rows,
            }
        )
    )
    git("add", ".")
    git("commit", "-m", "active source")
    source = git("rev-parse", "HEAD")
    git("switch", "--orphan", "build/dev")
    (repo / step_name).mkdir()
    manifest = repo / step_name / "manifest.json"
    manifest.write_text(
        json.dumps(
            {
                "source_sha": source,
                "branch": "dev",
                "step": step_name,
                "exploratory": False,
                "result": "passed",
                "native_scope": "primary",
                "gates": dict.fromkeys(
                    ("static", "unit", "integration", "docs", "backend"), "passed"
                ),
            }
        )
    )
    git("add", ".")
    git("commit", "-m", "published qualification")
    evidence = git("rev-parse", "HEAD")
    valid_manifest = manifest.read_text()
    stale = json.loads(valid_manifest)
    stale["source_sha"] = baseline
    manifest.write_text(json.dumps(stale))
    git("add", ".")
    git("commit", "-m", "stale qualification")
    stale_evidence = git("rev-parse", "HEAD")
    manifest.write_text(valid_manifest)
    git("add", ".")
    git("commit", "-m", "restore qualification")
    git("switch", "dev")
    git("remote", "add", "origin", str(remote))
    git("push", "origin", "dev", "archive/steps", "build/dev")

    if targeted_checkout:
        subprocess.run(
            ["git", "-C", str(remote), "config", "uploadpack.allowFilter", "true"],
            check=True,
        )
        subprocess.run(
            [
                "git",
                "-C",
                str(remote),
                "config",
                "uploadpack.allowAnySHA1InWant",
                "true",
            ],
            check=True,
        )
        repo = tmp_path / "targeted"
        subprocess.run(
            [
                "git",
                "clone",
                "--branch",
                "dev",
                "--single-branch",
                "--depth=1",
                "--no-tags",
                "--filter=blob:none",
                remote.as_uri(),
                str(repo),
            ],
            check=True,
        )
        assert git("rev-parse", "--is-shallow-repository") == "true"
        git(
            "fetch",
            "--unshallow",
            "--no-tags",
            "--filter=blob:none",
            "origin",
            "+refs/heads/dev:refs/remotes/origin/dev",
            "+refs/heads/build/dev:refs/remotes/origin/build/dev",
            "+refs/heads/archive/steps:refs/remotes/origin/archive/steps",
        )
        assert git("rev-parse", "--is-shallow-repository") == "false"
        assert not git("tag", "--list")
        git("config", "user.name", "Test")
        git("config", "user.email", "test@example.invalid")

    assert verify_legacy(repo) == rows
    with pytest.raises(ValueError, match="Only fully qualified development evidence"):
        archive_accepted(repo, source, stale_evidence)
    with pytest.raises(ValueError, match="checkout differs"):
        archive_accepted(repo, baseline, evidence)
    with monkeypatch.context() as patch:
        patch.setattr(archive, "PARKED_STEPS", frozenset({step_name}))
        with pytest.raises(ValueError, match="Cannot archive parked milestone"):
            archive_accepted(repo, source, evidence)
    if parked:
        with pytest.raises(ValueError, match="accepted step order"):
            archive_accepted(repo, source, evidence)
        monkeypatch.setattr(archive, "PARKED_STEPS", parked_steps)
        for skipped in sorted(parked_steps):
            git("push", "origin", f"{parent}:refs/tags/snapshot/{skipped}")
            with pytest.raises(ValueError, match="must not have snapshot tags"):
                archive_accepted(repo, source, evidence)
            git("push", "origin", f":refs/tags/snapshot/{skipped}")
    commit = archive_accepted(repo, source, evidence)
    assert git("rev-parse", f"{commit}^{{tree}}") == git(
        "rev-parse", f"{source}^{{tree}}"
    )
    assert git("rev-parse", f"{commit}^1") == parent
    assert git("rev-parse", f"{commit}^2") == source
    assert archive_accepted(repo, source, evidence) == commit
    tags = git("ls-remote", "--tags", "origin").splitlines()
    assert {line.split()[1] for line in tags} == {
        "refs/tags/snapshot/step0000",
        "refs/tags/snapshot/step0001",
        f"refs/tags/snapshot/{step_name}",
    }
    assert [row["step"] for row in maintenance_entries(repo, "all")] == [
        "step0000",
        "step0001",
        step_name,
    ]
    assert [row["step"] for row in maintenance_entries(repo, "all", qualify=True)] == [
        "step0001",
        step_name,
    ]
    if parked:
        for skipped in sorted(parked_steps):
            with pytest.raises(ValueError, match="Unknown archived step"):
                maintenance_entries(repo, skipped)
        with monkeypatch.context() as patch:
            patch.setattr(archive, "PARKED_STEPS", frozenset())
            with pytest.raises(ValueError, match="Invalid archived milestone"):
                maintenance_entries(repo, "all")
    assert maintenance_entries(repo, step_name) == [
        {"step": step_name, "archive": commit, "source": source}
    ]
    assert maintenance_entries(repo, "step0001") == [
        {"step": "step0001", "archive": rows["step0001"]["commit"], "source": baseline}
    ]
    with pytest.raises(ValueError, match="not executable"):
        maintenance_entries(repo, "step0000", qualify=True)

    git("push", "origin", ":refs/tags/snapshot/step0001")
    with pytest.raises(ValueError, match="Missing or different immutable tag"):
        maintenance_entries(repo, "all")
    git("push", "origin", f"{rows['step0001']['commit']}:refs/tags/snapshot/step0001")
    git("push", "origin", f":refs/tags/snapshot/{step_name}")
    with pytest.raises(ValueError, match="Archive tip differs"):
        maintenance_entries(repo, "all")


def test_archive_keeps_published_investigations_and_rejects_missing_history(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Keep the archived research evidence and refuse to skip missing steps."""
    repo = tmp_path / "source"
    remote = tmp_path / "remote.git"
    repo.mkdir()
    subprocess.run(["git", "init", "--bare", str(remote)], check=True)

    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True
        ).strip()

    git("init", "-b", "dev")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    (repo / "step0133").mkdir()
    (repo / "step0133/README.md").write_text("previous accepted source")
    git("add", ".")
    git("commit", "-m", "legacy fixture")
    baseline = git("rev-parse", "HEAD")
    tree = git("rev-parse", f"{baseline}:step0133")
    previous = git("commit-tree", tree, "-p", baseline, "-m", "Archive step0133")
    git("branch", "archive/steps", previous)
    git("tag", "snapshot/step0133", previous)
    git("rm", "-r", "step0133")
    index = repo / archive.INDEX
    index.parent.mkdir(parents=True)
    index.write_text(
        json.dumps(
            {
                "schema": 1,
                "archive": "archive/steps",
                "legacy_source": baseline,
                "steps": {
                    "step0133": {
                        "commit": previous,
                        "tree": tree,
                        "legacy_source": baseline,
                        "legacy_path": "step0133",
                    }
                },
            }
        )
    )
    marker = repo / "step.txt"
    marker.write_text("step0133\n")
    investigations = {}
    payloads = {}
    for number, status, results in (
        (134, "research", ("failed", "passed (focused)")),
        (135, "design", ("passed (focused)",)),
    ):
        (repo / "closure.md").write_text(f"Original {status} closure")
        git("add", ".")
        git("commit", "-m", f"Close S{number}")
        source = git("rev-parse", "HEAD")
        tree = git("rev-parse", f"{source}^{{tree}}")
        artifacts = []
        for ordinal, result in enumerate(results):
            identifier = number * 10 + ordinal
            head = git("commit-tree", tree, "-p", source, "-m", f"Probe {identifier}")
            checkout = git(
                "commit-tree",
                tree,
                "-p",
                source,
                "-p",
                head,
                "-m",
                f"Tested merge {identifier}",
            )
            git("branch", f"research/{identifier}", checkout)
            payload = f"original evidence {identifier}: {result}".encode()
            payloads[identifier] = payload
            artifacts.append(
                archive.EvidenceArtifact(
                    identifier,
                    identifier,
                    hashlib.sha256(payload).hexdigest(),
                    head,
                    checkout,
                    result,
                )
            )
        investigations[f"step{number:04d}"] = archive.Investigation(
            status, source, tree, tuple(artifacts)
        )
    marker.write_text("step0136\n")
    git("add", ".")
    git("commit", "-m", "Accept S136")
    source = git("rev-parse", "HEAD")
    git("switch", "--orphan", "build/dev")
    manifest = repo / "step0136/manifest.json"
    manifest.parent.mkdir()
    manifest.write_text(
        json.dumps(
            {
                "source_sha": source,
                "branch": "dev",
                "step": "step0136",
                "exploratory": False,
                "result": "passed",
                "native_scope": "primary",
                "gates": dict.fromkeys(
                    ("static", "unit", "integration", "docs", "backend"), "passed"
                ),
            }
        )
    )
    git("add", ".")
    git("commit", "-m", "Original qualified evidence")
    evidence = git("rev-parse", "HEAD")
    (repo / "other.txt").write_text("different evidence identity")
    git("add", ".")
    git("commit", "-m", "Other evidence")
    other = git("rev-parse", "HEAD")
    git("switch", "--detach", source)
    git("remote", "add", "origin", str(remote))
    git("push", "origin", "--all")
    git("push", "origin", "--tags")
    monkeypatch.setattr(archive, "INVESTIGATIONS", investigations)
    monkeypatch.setattr(archive, "_RECOVERY", (source, evidence))
    before = git("ls-remote", "--refs", "origin")
    for candidate in (other, evidence):
        with pytest.raises(ValueError, match="advance in accepted step order"):
            archive_accepted(repo, source, candidate)
    assert git("ls-remote", "--refs", "origin") == before

    # These are already published historical records, not an execution route.
    # Construct them in the disposable Git remote and exercise the reader.
    parent = previous
    for step, record in investigations.items():
        for corrupt in (True, False):
            files = {"identity.json": archive._identity(record).encode()}
            files.update(
                {
                    archive._artifact_name(item): (
                        b"corrupt" if corrupt else payloads[item.artifact]
                    )
                    for item in record.artifacts
                }
            )
            entries = []
            for name, payload in sorted(files.items()):
                blob = (
                    subprocess.check_output(
                        ["git", "-C", str(repo), "hash-object", "-w", "--stdin"],
                        input=payload,
                    )
                    .decode()
                    .strip()
                )
                entries.append(f"100644 blob {blob}\t{name}\n")
            tree = subprocess.check_output(
                ["git", "-C", str(repo), "mktree"],
                input="".join(entries),
                text=True,
            ).strip()
            parents = [
                argument
                for item in record.artifacts
                for argument in ("-p", item.checkout)
            ]
            proof = git("commit-tree", tree, *parents, "-m", "Retained evidence")
            snapshot = git(
                "commit-tree",
                record.tree,
                "-p",
                parent,
                "-p",
                record.source,
                "-p",
                proof,
                "-m",
                archive._investigation_message(step, record, proof),
            )
            if corrupt:
                with pytest.raises(ValueError, match="evidence digest differs"):
                    archive.validate_investigation(repo, step, snapshot)
            else:
                archive.validate_investigation(repo, step, snapshot)
        git(
            "push",
            "--atomic",
            "origin",
            f"{snapshot}:refs/heads/archive/steps",
            f"{snapshot}:refs/tags/snapshot/{step}",
        )
        parent = snapshot

    final = archive_accepted(repo, source, evidence)
    rows = maintenance_entries(repo, "all")
    assert [row["step"] for row in rows] == [
        "step0133",
        "step0134",
        "step0135",
        "step0136",
    ]
    assert [row.get("status") for row in rows] == [None, "research", "design", None]
    parent = previous
    for row in rows[1:3]:
        step = row["step"]
        snapshot = row["archive"]
        record = investigations[step]
        assert git("rev-parse", f"{snapshot}^1") == parent
        assert git("rev-parse", f"{snapshot}^2") == record.source
        assert git("rev-parse", f"{snapshot}^{{tree}}") == record.tree
        retained = archive.validate_investigation(repo, step, snapshot)
        assert git("show", "-s", "--format=%P", retained).split() == [
            item.checkout for item in record.artifacts
        ]
        for item in record.artifacts:
            data = subprocess.check_output(
                ["git", "show", f"{retained}:{archive._artifact_name(item)}"],
                cwd=repo,
            )
            assert data == payloads[item.artifact]
        with pytest.raises(ValueError, match="not an accepted software milestone"):
            maintenance_entries(repo, step, qualify=True)
        parent = snapshot
    assert git("rev-parse", f"{final}^1") == parent
    assert git("rev-parse", f"{final}^2") == source
    assert git("rev-parse", f"{final}^{{tree}}") == git(
        "rev-parse", f"{source}^{{tree}}"
    )
    assert [row["step"] for row in maintenance_entries(repo, "all", qualify=True)] == [
        "step0133",
        "step0136",
    ]
    published = git("ls-remote", "--refs", "origin")
    assert archive_accepted(repo, source, evidence) == final
    assert git("ls-remote", "--refs", "origin") == published
    assert git("rev-parse", "HEAD") == source
    assert not git("status", "--porcelain")
