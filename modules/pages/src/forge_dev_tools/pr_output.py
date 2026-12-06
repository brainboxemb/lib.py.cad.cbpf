"""Publish one explicitly claimed PR evidence snapshot, without running PR code."""

import io
import json
import os
import re
import stat
import subprocess
import tempfile
import zipfile
from collections.abc import Callable
from pathlib import Path, PurePosixPath
from typing import Any

from forge_dev_tools.pages.git_snapshot import (
    fetch_tips,
    push_snapshots,
    remote_refs,
    stage,
)

LABEL = "pr-output"
BRANCH = "build/pr"
MAX_BYTES = 100 * 1024 * 1024


class PROutput:
    """Own the shared preview slot using trusted GitHub metadata."""

    def __init__(self, repository: str, root: Path) -> None:
        """Configure the repository and trusted source checkout."""
        self.repository = repository
        self.root = root

    def publish(self, *, documentation: bool = False) -> bool:
        """Resolve the live claim and report whether evidence was pushed."""
        claim = self.claim()
        with tempfile.TemporaryDirectory(prefix="forge-pr-") as directory:
            output = Path(directory) / "evidence"
            output.mkdir()
            metadata = dict(claim)
            if claim["status"] == "claimed":
                metadata.update(self.collect(claim, output))
            (output / "owner.json").write_text(
                json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
            )
            if self.claim() != claim:
                raise RuntimeError("PR claim or tested revision changed; retry.")
            return self.replace(
                output, claim, project=self._project if documentation else None
            )

    def claim(self) -> dict[str, Any]:
        """Resolve the current exclusive label owner and live merge revision."""
        pages = self._api(
            f"repos/{self.repository}/issues?state=open&labels={LABEL}&per_page=100",
            paginate=True,
        )
        numbers = [
            entry["number"]
            for page in pages
            for entry in page
            if "pull_request" in entry
        ]
        if len(numbers) != 1:
            return {
                "status": "unclaimed" if not numbers else "conflict",
                "claims": numbers,
            }
        pr = self._api(f"repos/{self.repository}/pulls/{numbers[0]}")
        return resolve_claim(pr, self.repository, self._merge_ref(numbers[0]))

    def collect(self, claim: dict[str, Any], output: Path) -> dict[str, Any]:
        """Download the most recent matching completed read-only qualification."""
        runs = self._api(
            f"repos/{self.repository}/actions/workflows/ci.yml/runs"
            f"?event=pull_request&head_sha={claim['head_sha']}&per_page=100"
        )["workflow_runs"]
        for run in runs:
            if (
                run["status"] != "completed"
                or run["conclusion"] not in {"success", "failure"}
                or (run.get("head_repository") or {}).get("full_name")
                != self.repository
                or not any(
                    pr["number"] == claim["pr"] for pr in run.get("pull_requests", [])
                )
            ):
                continue
            artifacts = self._api(
                f"repos/{self.repository}/actions/runs/{run['id']}/artifacts"
            )["artifacts"]
            candidates = [
                artifact
                for artifact in artifacts
                if artifact["name"] == "step-evidence" and not artifact["expired"]
            ]
            if len(candidates) != 1:
                continue
            artifact = candidates[0]
            if artifact["size_in_bytes"] > MAX_BYTES:
                raise ValueError("PR evidence exceeds size limit.")
            archive = subprocess.check_output(
                [
                    "gh",
                    "api",
                    f"repos/{self.repository}/actions/artifacts/{artifact['id']}/zip",
                ],
                cwd=self.root,
            )
            try:
                extract_evidence(archive, output, claim["merge_sha"])
            except StaleEvidence:
                continue
            return {
                "status": "published",
                "run_id": run["id"],
                "conclusion": run["conclusion"],
            }
        return {"status": "waiting", "conclusion": "unavailable"}

    def replace(
        self,
        output: Path,
        claim: dict[str, Any],
        *,
        project: Callable[[str, Path], dict[str, str] | None] | None = None,
    ) -> bool:
        """Replace the shared slot, optionally with its atomic doc projection.

        The trusted caller may supply the read-only projection of the staged
        evidence commit. Until migration, retain the existing build/pr route.
        """
        legacy = f"refs/heads/{BRANCH}"
        test = "refs/heads/build/test"
        doc = "refs/heads/doc/test"
        targets = (legacy, test, doc) if project is not None else (legacy,)
        expected = self._refs(targets)
        fetch_tips(self.root, expected)
        parent = expected[legacy]
        if project is not None:
            current = expected[test]
            if current is not None and parent is not None and current != parent:
                raise RuntimeError("Shared test and compatibility tips diverged.")
            parent = current or parent
            if expected[doc] is not None and parent is None:
                raise RuntimeError("Test documentation has no evidence parent.")
        evidence = self._stage(output, parent, "build: refresh shared PR output")
        commits = {legacy: evidence}
        guards: dict[str, str] = {}
        if project is not None:
            commits[test] = evidence
            with tempfile.TemporaryDirectory(prefix="forge-test-doc-") as directory:
                projection = Path(directory) / "projection"
                projection.mkdir()
                guards = project(evidence, projection) or {}
                commits[doc] = self._stage(
                    projection, expected[doc], "docs: refresh shared PR output"
                )
        if self.claim() != claim:
            raise RuntimeError("PR claim changed before publication.")
        if self._refs(targets) != expected:
            raise RuntimeError("PR output target moved before publication.")
        if guards and self._refs(tuple(guards)) != guards:
            raise RuntimeError("Test source or renderer moved before publication.")
        return push_snapshots(self.root, expected, commits)

    def _project(self, evidence: str, output: Path) -> dict[str, str]:
        """Run the existing trusted generator against the staged test commit."""
        from forge_dev_tools.pages.doc_projection import project_test
        from forge_dev_tools.pages.git_source import GitSource

        reader = GitSource(self.root)
        owner = json.loads(reader.read(evidence, "owner.json"))
        names = {"main"}
        if "base" in owner:
            base = owner["base"]
            if base not in {"main", "dev"}:
                raise ValueError("Invalid test base lane")
            names.add(base)
        refs = tuple(f"refs/heads/{name}" for name in sorted(names))
        observed = self._refs(refs)
        renderer = reader.revision("HEAD")
        if renderer is None or observed["refs/heads/main"] != renderer:
            raise RuntimeError("Test projection requires current trusted main.")
        if "base" in owner:
            name = owner["base"]
            self._git(
                self.root,
                "fetch",
                "--depth=1",
                "--no-tags",
                "origin",
                f"+refs/heads/{name}:refs/remotes/origin/{name}",
            )
            if (
                reader.revision(f"refs/remotes/origin/{name}")
                != observed[f"refs/heads/{name}"]
            ):
                raise RuntimeError("Test base moved during projection fetch.")
        project_test(reader, self.repository, evidence, output)
        guards = {}
        for ref, sha in observed.items():
            if sha is None:
                raise RuntimeError(f"Missing test projection input: {ref}")
            guards[ref] = sha
        return guards

    def _refs(self, targets: tuple[str, ...]) -> dict[str, str | None]:
        return remote_refs(self.root, targets)

    def _stage(self, output: Path, parent: str | None, message: str) -> str:
        return stage(self.root, output, parent, message)

    def _merge_ref(self, number: int) -> str:
        value = self._git(self.root, "ls-remote", "origin", f"refs/pull/{number}/merge")
        return value.split()[0] if value else ""

    def _api(self, path: str, *, paginate: bool = False) -> Any:
        args = ["gh", "api", path]
        if paginate:
            args.extend(["--paginate", "--slurp"])
        return json.loads(subprocess.check_output(args, cwd=self.root, text=True))

    @staticmethod
    def _git(root: Path, *args: str) -> str:
        return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


class StaleEvidence(ValueError):
    """The evidence was produced for a different tested revision."""


def resolve_claim(
    pr: dict[str, Any], repository: str, merge_sha: str
) -> dict[str, Any]:
    """Validate the live owner before trusting any candidate artifact."""
    if (
        pr["state"] != "open"
        or not any(label["name"] == LABEL for label in pr["labels"])
        or pr["head"]["repo"] is None
        or pr["head"]["repo"]["full_name"] != repository
        or pr["base"]["ref"] not in {"main", "dev"}
    ):
        return {"status": "ineligible", "claims": [pr["number"]]}
    return {
        "status": "claimed" if merge_sha else "waiting",
        "pr": pr["number"],
        "head_sha": pr["head"]["sha"],
        "merge_sha": merge_sha,
        "base": pr["base"]["ref"],
        "base_sha": pr["base"]["sha"],
    }


def extract_evidence(archive: bytes, output: Path, source: str) -> None:
    """Validate archive paths, size and provenance before writing data only."""
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        members = bundle.infolist()
        if sum(item.file_size for item in members) > MAX_BYTES:
            raise ValueError("PR evidence exceeds unpacked size limit.")
        names = set()
        for item in members:
            path = PurePosixPath(item.filename)
            if (
                path.is_absolute()
                or ".." in path.parts
                or "\\" in item.filename
                or any(
                    part.startswith(".") or part != part.strip()
                    for part in path.parts
                )
                or item.filename != path.as_posix() + ("/" if item.is_dir() else "")
                or stat.S_ISLNK(item.external_attr >> 16)
                or item.filename in names
                or not (
                    item.filename == "summary.json"
                    or re.fullmatch(r"step[0-9]{4}/[A-Za-z0-9_./(), -]+", item.filename)
                )
            ):
                raise ValueError(f"Unexpected evidence path: {item.filename}")
            names.add(item.filename)
        if "summary.json" not in names:
            raise StaleEvidence("No qualification summary.")
        summary = json.loads(bundle.read("summary.json"))
        if summary["source_sha"] != source or summary["mode"] != "qualification":
            raise StaleEvidence("Different tested revision.")
        for name in names:
            if name.endswith("/manifest.json"):
                manifest = json.loads(bundle.read(name))
                if manifest["source_sha"] != source:
                    raise StaleEvidence("Mixed evidence revisions.")
        for item in members:
            if item.is_dir():
                continue
            target = output / item.filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(bundle.read(item))


def main() -> None:
    """Run from the trusted default-branch workflow."""
    publisher = PROutput(os.environ["GITHUB_REPOSITORY"], Path.cwd())
    changed = (
        publisher.publish(documentation=True)
        if os.environ.get("FORGE_DOCUMENT_TEST_SLOT") == "1"
        else publisher.publish()
    )
    result = "true" if changed else "false"
    print(f"PR evidence changed: {result}")
    if output := os.environ.get("GITHUB_OUTPUT"):
        with Path(output).open("a", encoding="utf-8") as stream:
            stream.write(f"changed={result}\n")


if __name__ == "__main__":
    main()
