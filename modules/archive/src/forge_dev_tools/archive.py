"""Verify immutable historical trees and archive accepted development revisions."""

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from forge_dev_tools.layout import revision_step, step_name

ARCHIVE = "refs/heads/archive/steps"
TAG_PREFIX = "refs/tags/snapshot/"
INDEX = "modules/archive/data/legacy-snapshots.json"
LEGACY_INDICES = ("docs/history/snapshots.json", "docs/dhf/history/snapshots.json")
STEP = re.compile(r"step[0-9]{4}")
SHA = re.compile(r"[0-9a-f]{40}")
# S91 remains the existing parked historical exception.
PARKED_STEPS = frozenset({"step0091"})


@dataclass(frozen=True)
class EvidenceArtifact:
    """Original research run, tested checkout and exact ZIP identity."""

    run: int
    artifact: int
    digest: str
    head: str
    checkout: str
    result: str


@dataclass(frozen=True)
class Investigation:
    """Immutable closeout and original research evidence identity."""

    status: str
    source: str
    tree: str
    artifacts: tuple[EvidenceArtifact, ...]


INVESTIGATIONS = {
    "step0134": Investigation(
        "research",
        "9a0900da24c7ba1a045ec890f1c3857aa93a5851",
        "16d92beeb884f828d423adc1c5df221b9f2e6ff5",
        (
            EvidenceArtifact(
                48288054335,
                16274294982,
                "e606a00eed65aea91e0c014243a653e17e40a98fd7ff432425f0a6830c4987e9",
                "48401bebc1417050ed1162c49e891d5c10a4f3cb",
                "11ec6f3babd2b6707a1da0c0b4a5ca47670b9e69",
                "failed",
            ),
            EvidenceArtifact(
                48288904640,
                16276601334,
                "d457e893d4fe581bdea73f7efc1ee88cf0ef803f44f17b839f68f4e0a9b0d079",
                "9fa792725b5d38df5675f1d88e32b40dc516dbd2",
                "8158b26f12aea11a80cb30c3db4932f900ca4882",
                "incomplete",
            ),
            EvidenceArtifact(
                48308060333,
                16287821862,
                "28eed79104414a61f804fee73264a2be6eb00580723a339453f3aa9fb9fa0cab",
                "9d21af667ba2e5dc9f4e3ec34c69fbc167b6eb1f",
                "e30378c5005b35d29052bf3d7edc090f3fcb0e53",
                "failed",
            ),
            EvidenceArtifact(
                48308535095,
                16287307039,
                "487e60e312f0698717b5337d90034a4b9c14b8231e58c39e74743f4a3a50db31",
                "7a9ad4627073d461949a72f1a4e8b1a655d7e782",
                "6406e174446bb484375d5f9f082ad78344f67b2d",
                "passed (focused)",
            ),
        ),
    ),
    "step0135": Investigation(
        "design",
        "06e1b2f7ec704fd406d49c7834db79278db2125a",
        "f239aa3830f8ff34fb18735ccdbdba691d308352",
        (
            EvidenceArtifact(
                48330779800,
                16298129641,
                "42bbce09f374e2983f020dbe76772545fd8f859b01528feb4541bfcb2e6dff2b",
                "690bc2f387f9c7c0bee6ce718d9e96a23e27e4a3",
                "518796f55dac4a4dd6672005383ce91b340fe873",
                "passed (focused)",
            ),
        ),
    ),
}
_RECOVERY = (
    "154e257e8fbe91a8156857102e8d8748defd9530",
    "ee89af50624466d03eab3dc40994c0133157d395",
)


def verify_legacy(repo: Path) -> dict[str, dict[str, str]]:
    """Prove the complete ordered migration against the original Git trees."""
    paths = [
        repo / path for path in (INDEX, *LEGACY_INDICES) if (repo / path).is_file()
    ]
    if len(paths) != 1:
        raise ValueError("Expected exactly one legacy snapshot index")
    data = json.loads(paths[0].read_text(encoding="utf-8"))
    baseline = data["legacy_source"]
    steps = data["steps"]
    if data["schema"] != 1 or data["archive"] != "archive/steps":
        raise ValueError("Invalid archive index")
    _require_sha(baseline)
    names = [
        name
        for name in _git(repo, "ls-tree", "--name-only", baseline).splitlines()
        if STEP.fullmatch(name)
    ]
    if sorted(steps) != sorted(names):
        raise ValueError("Archive index differs from original inventory")
    parent = baseline
    for name in sorted(steps):
        row = steps[name]
        commit, tree = row["commit"], row["tree"]
        _require_sha(commit)
        _require_sha(tree)
        if (
            row["legacy_source"] != baseline
            or row["legacy_path"] != name
            or _git(repo, "rev-parse", f"{baseline}:{name}") != tree
            or _git(repo, "rev-parse", f"{commit}^{{tree}}") != tree
            or _git(repo, "rev-parse", f"{commit}^1") != parent
            or _git(repo, "show", "-s", "--format=%s", commit) != f"Archive {name}"
        ):
            raise ValueError(f"Historical snapshot mismatch: {name}")
        parent = commit
    return steps


def archive_accepted(repo: Path, source: str, evidence: str) -> str:
    """Append an accepted milestone, including the pinned historical recovery."""
    _require_sha(source)
    _require_sha(evidence)
    if _git(repo, "rev-parse", "HEAD") != source:
        raise ValueError("Archive checkout differs from accepted source")
    name = step_name(repo)
    if not STEP.fullmatch(name):
        raise ValueError("Invalid active milestone")
    if name in PARKED_STEPS:
        raise ValueError(f"Cannot archive parked milestone: {name}")
    if name in INVESTIGATIONS:
        raise ValueError("Investigation is not an accepted software milestone")
    manifest = json.loads(_git(repo, "show", f"{evidence}:{name}/manifest.json"))
    if (
        manifest["source_sha"] != source
        or manifest["branch"] != "dev"
        or manifest["step"] != name
        or manifest["exploratory"]
        or manifest["result"] != "passed"
        or manifest["native_scope"] != "primary"
        or set(manifest["gates"])
        != {
            "static",
            "unit",
            "integration",
            "docs",
            "backend",
        }
        or set(manifest["gates"].values()) != {"passed"}
    ):
        raise ValueError("Only fully qualified development evidence can be archived")
    _git(
        repo,
        "fetch",
        "--no-tags",
        "origin",
        ARCHIVE,
        "refs/heads/dev",
        "refs/heads/build/dev",
    )
    refs = _remote_refs(repo)
    if any(f"{TAG_PREFIX}{step}" in refs for step in PARKED_STEPS):
        raise ValueError("Parked milestones must not have snapshot tags")
    _git(repo, "merge-base", "--is-ancestor", source, refs["refs/heads/dev"])
    _git(repo, "merge-base", "--is-ancestor", evidence, refs["refs/heads/build/dev"])
    parent = refs[ARCHIVE]
    legacy = verify_legacy(repo)
    _git(repo, "merge-base", "--is-ancestor", legacy[max(legacy)]["commit"], parent)
    pushes: list[str] = []
    for step, row in sorted(legacy.items()):
        _add_tag(pushes, refs, step, row["commit"])
    tree = _git(repo, "rev-parse", f"{source}^{{tree}}")
    tag = refs.get(f"{TAG_PREFIX}{name}")
    if tag:
        if (source, evidence) == _RECOVERY:
            _verify_recovery_retry(repo, refs, tag, source, evidence)
        if _git(repo, "rev-parse", f"{tag}^{{tree}}") != tree:
            raise ValueError("An archived milestone cannot be changed")
        _git(repo, "merge-base", "--is-ancestor", tag, parent)
        commit = tag
    else:
        previous = _git(repo, "show", "-s", "--format=%s", parent)
        match = re.fullmatch(r"Archive (step[0-9]{4})", previous)
        if match is None:
            raise ValueError("Archive must advance in accepted step order")
        previous_step = match[1]
        if (source, evidence) == _RECOVERY and previous_step == "step0133":
            for step in ("step0134", "step0135"):
                if step != _next_accepted_step(previous_step):
                    raise ValueError("Invalid investigation order")
                parent = _archive_investigation(
                    repo, step, parent, refs, pushes, source
                )
                previous_step = step
        if name != _next_accepted_step(previous_step):
            raise ValueError("Archive must advance in accepted step order")
        commit = _git(
            repo,
            "commit-tree",
            tree,
            "-p",
            parent,
            "-p",
            source,
            "-m",
            f"Archive {name}\n\nAccepted source {source}\nEvidence {evidence}",
        )
        pushes.append(f"{commit}:{ARCHIVE}")
        _add_tag(pushes, refs, name, commit)
    if pushes:
        _git(repo, "push", "--atomic", "origin", *pushes)
    return commit


def maintenance_entries(
    repo: Path, selection: str, *, qualify: bool = False
) -> list[dict[str, str]]:
    """Resolve explicitly selected historical sources, never a moving checkout."""
    legacy = verify_legacy(repo)
    rows = {
        name: {"step": name, "archive": row["commit"], "source": row["legacy_source"]}
        for name, row in legacy.items()
    }
    refs = _remote_refs(repo)
    tip = refs[ARCHIVE]
    _git(repo, "merge-base", "--is-ancestor", legacy[max(legacy)]["commit"], tip)
    for name, row in legacy.items():
        if refs.get(f"{TAG_PREFIX}{name}") != row["commit"]:
            raise ValueError(f"Missing or different immutable tag: {name}")
    parent = legacy[max(legacy)]["commit"]
    for ref, commit in sorted(refs.items()):
        name = ref.removeprefix(TAG_PREFIX)
        if not ref.startswith(TAG_PREFIX) or not STEP.fullmatch(name) or name in legacy:
            continue
        expected = _next_accepted_step(max(rows))
        source = _git(repo, "rev-parse", f"{commit}^2")
        if (
            name != expected
            or _git(repo, "rev-parse", f"{commit}^1") != parent
            or (name not in INVESTIGATIONS and revision_step(repo, commit) != name)
            or _git(repo, "show", "-s", "--format=%s", commit) != f"Archive {name}"
            or _git(repo, "rev-parse", f"{source}^{{tree}}")
            != _git(repo, "rev-parse", f"{commit}^{{tree}}")
        ):
            raise ValueError(f"Invalid archived milestone: {name}")
        rows[name] = {"step": name, "archive": commit, "source": source}
        if name in INVESTIGATIONS:
            validate_investigation(repo, name, commit)
            rows[name]["status"] = INVESTIGATIONS[name].status
        parent = commit
    if parent != tip:
        raise ValueError("Archive tip differs from complete tagged history")
    names = sorted(rows) if selection == "all" else [selection]
    if qualify:
        if selection == "step0000":
            raise ValueError("Step0000 is tooling documentation, not executable CAD")
        if selection in INVESTIGATIONS:
            raise ValueError("Investigation is not an accepted software milestone")
        names = [
            name for name in names if name != "step0000" and name not in INVESTIGATIONS
        ]
    if not names or any(name not in rows for name in names):
        raise ValueError(f"Unknown archived step: {selection}")
    return [rows[name] for name in names]


def validate_investigation(repo: Path, step: str, snapshot: str) -> str:
    """Verify an archived investigation and return its retained evidence commit."""
    record = INVESTIGATIONS[step]
    evidence = _git(repo, "rev-parse", f"{snapshot}^3")
    if (
        _git(repo, "rev-parse", f"{snapshot}^2") != record.source
        or _git(repo, "rev-parse", f"{snapshot}^{{tree}}") != record.tree
        or _git(repo, "rev-parse", f"{record.source}^{{tree}}") != record.tree
        or _git(repo, "show", "-s", "--format=%P", evidence).split()
        != [artifact.checkout for artifact in record.artifacts]
        or _git(repo, "show", "-s", "--format=%B", snapshot)
        != _investigation_message(step, record, evidence)
        or _git(repo, "show", f"{evidence}:identity.json") != _identity(record).strip()
    ):
        raise ValueError("Investigation archive identity differs")
    for artifact in record.artifacts:
        _verify_checkout(repo, artifact)
        payload = subprocess.check_output(
            ["git", "show", f"{evidence}:{_artifact_name(artifact)}"], cwd=repo
        )
        if hashlib.sha256(payload).hexdigest() != artifact.digest:
            raise ValueError("Investigation evidence digest differs")
    return evidence


def _verify_recovery_retry(
    repo: Path,
    refs: dict[str, str],
    snapshot: str,
    source: str,
    evidence: str,
) -> None:
    if (
        _git(repo, "rev-parse", f"{snapshot}^2") != source
        or _git(repo, "show", "-s", "--format=%B", snapshot)
        != f"Archive step0136\n\nAccepted source {source}\nEvidence {evidence}"
    ):
        raise ValueError("Recovered accepted snapshot differs")
    child = snapshot
    for step in ("step0135", "step0134"):
        parent = refs.get(f"{TAG_PREFIX}{step}")
        if parent is None or _git(repo, "rev-parse", f"{child}^1") != parent:
            raise ValueError("Recovered investigation order differs")
        validate_investigation(repo, step, parent)
        child = parent
    if _git(repo, "rev-parse", f"{child}^1") != refs.get(f"{TAG_PREFIX}step0133"):
        raise ValueError("Recovered archive predecessor differs")


def _archive_investigation(
    repo: Path,
    step: str,
    parent: str,
    refs: dict[str, str],
    pushes: list[str],
    accepted_source: str,
) -> str:
    record = INVESTIGATIONS[step]
    if f"{TAG_PREFIX}{step}" in refs:
        raise ValueError("Unexpected existing investigation tag")
    _git(repo, "merge-base", "--is-ancestor", record.source, accepted_source)
    if _git(repo, "rev-parse", f"{record.source}^{{tree}}") != record.tree:
        raise ValueError("Investigation source tree differs")
    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        identity = folder / "identity.json"
        identity.write_text(_identity(record), encoding="utf-8")
        files = [identity]
        for artifact in record.artifacts:
            _git(repo, "fetch", "--no-tags", "origin", artifact.checkout)
            _verify_checkout(repo, artifact)
            payload = folder / _artifact_name(artifact)
            _download_investigation(repo, artifact, payload)
            if hashlib.sha256(payload.read_bytes()).hexdigest() != artifact.digest:
                raise ValueError("Investigation evidence digest differs")
            files.append(payload)
        entries = "".join(
            f"100644 blob {_git(repo, 'hash-object', '-w', str(path))}\t{path.name}\n"
            for path in sorted(files)
        )
        tree = subprocess.check_output(
            ["git", "mktree"], cwd=repo, input=entries, text=True
        ).strip()
    parents = [
        argument
        for artifact in record.artifacts
        for argument in ("-p", artifact.checkout)
    ]
    evidence = _git(
        repo,
        "commit-tree",
        tree,
        *parents,
        "-m",
        f"Retain {step} investigation evidence",
    )
    snapshot = _git(
        repo,
        "commit-tree",
        record.tree,
        "-p",
        parent,
        "-p",
        record.source,
        "-p",
        evidence,
        "-m",
        _investigation_message(step, record, evidence),
    )
    validate_investigation(repo, step, snapshot)
    _add_tag(pushes, refs, step, snapshot)
    return snapshot


def _identity(record: Investigation) -> str:
    return json.dumps(asdict(record), sort_keys=True) + "\n"


def _artifact_name(artifact: EvidenceArtifact) -> str:
    return f"run-{artifact.run}-artifact-{artifact.artifact}.zip"


def _verify_checkout(repo: Path, artifact: EvidenceArtifact) -> None:
    if _git(repo, "rev-parse", f"{artifact.checkout}^2") != artifact.head:
        raise ValueError("Research checkout does not bind the original head")


def _investigation_message(step: str, record: Investigation, evidence: str) -> str:
    return (
        f"Archive {step}\n\nStatus {record.status}\n"
        f"Closeout source {record.source}\nEvidence {evidence}"
    )


def _download_investigation(repo: Path, artifact: EvidenceArtifact, path: Path) -> None:
    with path.open("wb") as stream:
        subprocess.run(
            [
                "gh",
                "api",
                f"repos/brainboxemb/lib.py.cad.cbpf/actions/artifacts/{artifact.artifact}/zip",
            ],
            cwd=repo,
            stdout=stream,
            check=True,
        )


def main() -> None:
    """Run an explicit archive or maintenance operation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("archive", "verify", "select"))
    parser.add_argument("--source")
    parser.add_argument("--evidence")
    parser.add_argument("--step", default="all")
    args = parser.parse_args()
    root = Path.cwd()
    if args.operation == "archive":
        if not args.source or not args.evidence:
            parser.error("Archive requires exact source and evidence SHAs")
        print(archive_accepted(root, args.source, args.evidence))
    else:
        rows = maintenance_entries(root, args.step, qualify=args.operation == "select")
        print(json.dumps({"include": rows}, separators=(",", ":")))


def _next_accepted_step(previous: str) -> str:
    """Advance archive order across only the existing parked exceptions."""
    number = int(previous[4:]) + 1
    while f"step{number:04d}" in PARKED_STEPS:
        number += 1
    return f"step{number:04d}"


def _require_sha(value: Any) -> None:
    if not isinstance(value, str) or not SHA.fullmatch(value):
        raise ValueError("Expected an immutable SHA")


def _remote_refs(repo: Path) -> dict[str, str]:
    lines = _git(repo, "ls-remote", "--refs", "origin")
    return {ref: sha for sha, ref in (line.split() for line in lines.splitlines())}


def _add_tag(pushes: list[str], refs: dict[str, str], step: str, commit: str) -> None:
    ref = f"{TAG_PREFIX}{step}"
    if ref in refs and refs[ref] != commit:
        raise ValueError(f"Immutable tag differs: {step}")
    if ref not in refs:
        pushes.append(f"{commit}:{ref}")


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
