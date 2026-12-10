"""Publish one explicitly claimed PR evidence snapshot, without running PR code."""

import json
import os
import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Any

from forge_dev_tools.evidence_archive import MAX_BYTES as MAX_BYTES
from forge_dev_tools.evidence_archive import StaleEvidence as StaleEvidence
from forge_dev_tools.evidence_archive import extract_evidence as extract_evidence
from forge_dev_tools.pages.git_snapshot import (
    fetch_tips,
    push_snapshots,
    remote_refs,
    stage,
)
from forge_dev_tools.pages.inputs.test_evidence import LABEL as LABEL
from forge_dev_tools.pages.inputs.test_evidence import ClaimEvidenceSource
from forge_dev_tools.pages.inputs.test_evidence import resolve_claim as resolve_claim

BRANCH = "build/test"


class PROutput(ClaimEvidenceSource):
    """Retain the original combined TEST publication entrypoint."""

    def publish(self) -> bool:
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
            return self.replace(output, claim)

    def replace(
        self,
        output: Path,
        claim: dict[str, Any],
        *,
        project: Callable[[str, Path], dict[str, str] | None] | None = None,
    ) -> bool:
        """Atomically replace test evidence and its documentation projection."""
        test = f"refs/heads/{BRANCH}"
        doc = "refs/heads/doc/test"
        targets = (test, doc)
        expected = self._refs(targets)
        fetch_tips(self.root, expected)
        parent = expected[test]
        if expected[doc] is not None and parent is None:
            raise RuntimeError("Test documentation has no evidence parent.")
        evidence = self._stage(output, parent, "build: refresh shared test output")
        commits = {test: evidence}
        with tempfile.TemporaryDirectory(prefix="forge-test-doc-") as directory:
            projection = Path(directory) / "projection"
            projection.mkdir()
            guards = (project or self._project)(evidence, projection) or {}
            commits[doc] = self._stage(
                projection, expected[doc], "docs: refresh shared test output"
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


def main() -> None:
    """Run from the trusted default-branch workflow."""
    publisher = PROutput(os.environ["GITHUB_REPOSITORY"], Path.cwd())
    changed = publisher.publish()
    result = "true" if changed else "false"
    print(f"PR evidence changed: {result}")
    if output := os.environ.get("GITHUB_OUTPUT"):
        with Path(output).open("a", encoding="utf-8") as stream:
            stream.write(f"changed={result}\n")


if __name__ == "__main__":
    main()
