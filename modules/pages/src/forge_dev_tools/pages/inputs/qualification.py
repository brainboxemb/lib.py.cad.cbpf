"""Resolve source and qualification evidence without generating pages."""

import json
import re
from dataclasses import dataclass
from typing import Any

from forge_dev_tools.archive import archive_index_path
from forge_dev_tools.evidence import adopted_qualification
from forge_dev_tools.pages.git_source import GitSource


@dataclass(frozen=True)
class LaneInputs:
    """Selected permanent lane source, evidence inventory and qualification."""

    head: str | None
    build: str | None
    source_files: set[str]
    evidence: set[str]
    steps: list[str]
    latest: str | None
    current_root: str | None
    manifest: dict[str, Any]


@dataclass(frozen=True)
class StepInputs:
    """Selected step source, observed manifest and qualification status."""

    manifest: dict[str, Any]
    status: str
    source: str | None
    files: set[str]


@dataclass(frozen=True)
class CandidateInputs:
    """Published TEST metadata and exact source/evidence selection."""

    build: str | None
    evidence: set[str]
    owner: dict[str, Any] | None = None
    status: str = "unavailable"
    number: int | None = None
    run: int | None = None
    stale: bool = False
    steps: tuple[str, ...] = ()


class QualificationInputs:
    """Read exact historical and current qualification identities."""

    def __init__(self, source: GitSource) -> None:
        """Use an immutable Git source reader."""
        self._source = source

    def lane(self, lane: str) -> LaneInputs:
        """Select current qualification or the latest passed historical step."""
        head = self._source.revision(f"refs/remotes/origin/{lane}")
        build = self._source.revision(f"refs/remotes/origin/build/{lane}")
        source_files = set(self._source.files(head)) if head else set()
        evidence = set(self._source.files(build)) if build else set()
        step_ids = {
            path.split("/")[0]
            for path in source_files | evidence
            if re.match(r"^step[0-9]{4}/", path)
        }
        active = self._source.active_step(head) if head else None
        if head and active:
            step_ids.add(active)
            step_ids.update(self.archive_index(head, source_files))
        steps = sorted(step_ids)
        manifest: dict[str, Any] = {}
        latest = None
        current_root = None
        if build and active and f"current/{active}/manifest.json" in evidence:
            current_root = f"current/{active}"
            manifest = json.loads(
                self._source.read(build, f"{current_root}/manifest.json")
            )
            if manifest.get("step") == active and manifest.get("result") == "passed":
                latest = active
            else:
                raise ValueError("Invalid current qualification manifest")
        if build and latest is None:
            for step in reversed(steps):
                manifest_path = f"{step}/manifest.json"
                if manifest_path not in evidence:
                    continue
                manifest = json.loads(self._source.read(build, manifest_path))
                gates = manifest.get("gates", {})
                status = manifest.get("result") or (
                    "passed"
                    if gates and all(v == "passed" for v in gates.values())
                    else "unavailable"
                )
                if status == "passed":
                    latest = step
                    break
        return LaneInputs(
            head, build, source_files, evidence, steps, latest, current_root, manifest
        )

    def candidate(self, build: str | None = None) -> CandidateInputs:
        """Read the published claim and select only its exact tested source."""
        build = build or self._source.revision("refs/remotes/origin/build/test")
        evidence = set(self._source.files(build)) if build else set()
        if not build or "owner.json" not in evidence:
            return CandidateInputs(build, evidence)
        owner = json.loads(self._source.read(build, "owner.json"))
        status = owner.get("status", "unavailable")
        number = int(owner["pr"]) if "pr" in owner else None
        if status != "published":
            return CandidateInputs(build, evidence, owner, status, number)
        base = owner["base"]
        current_base = self._source.revision(f"refs/remotes/origin/{base}")
        stale = current_base != owner.get("base_sha")
        run = int(owner["run_id"])
        self._source.candidate_revision(int(owner["pr"]), owner["merge_sha"])
        steps = tuple(
            sorted(
                {
                    path.split("/")[0]
                    for path in evidence
                    if re.match(r"^step[0-9]{4}/manifest\.json$", path)
                }
            )
        )
        return CandidateInputs(
            build, evidence, owner, status, number, run, stale, steps
        )

    def step(
        self,
        step: str,
        head: str | None,
        build: str | None,
        evidence: set[str],
        *,
        candidate: bool = False,
    ) -> StepInputs:
        """Resolve the source and retained qualification for one step."""
        manifest_path = f"{step}/manifest.json"
        manifest: dict[str, Any] = {}
        qualified = None
        if build and manifest_path in evidence:
            manifest = json.loads(self._source.read(build, manifest_path))
            revision = manifest.get("source_sha")
            if isinstance(revision, str) and re.fullmatch(r"[a-f0-9]{40}", revision):
                qualified = self._source.revision(revision)
        gates = manifest.get("gates", {})
        status = manifest.get("result") or (
            "passed"
            if gates and all(v == "passed" for v in gates.values())
            else "unavailable"
        )
        if manifest and not self.matches_step(step, qualified, head, candidate):
            status = f"{status} (stale)"
        if candidate:
            source = qualified if qualified == head else None
        else:
            source = qualified or (
                self.step_source(head, step) if not manifest else None
            )
        files = set(self._source.files(source)) if source else set()
        return StepInputs(manifest, status, source, files)

    def matches_step(
        self, step: str, qualified: str | None, head: str | None, candidate: bool
    ) -> bool:
        """Determine whether retained evidence matches the selected step source."""
        if not qualified or not head:
            return False
        if qualified == head:
            return True
        if candidate:
            return False
        current = self.step_source(head, step)
        if current is None:
            return False
        original = self._source.tree(qualified, step)
        if original is not None:
            tree = self._source.tree(current, step) or self._source.root_tree(current)
            return original == tree
        if (
            self._source.active_step(qualified) == step
            and self._source.active_step(current) == step
        ):
            return self._source.active_signature(qualified) == (
                self._source.active_signature(current)
            )
        return False

    def archive_index(self, head: str, files: set[str]) -> dict[str, dict[str, str]]:
        """Read the exact source revision’s historical snapshot register."""
        path = archive_index_path(files)
        if path is None:
            return {}
        data = json.loads(self._source.read(head, path))
        if data.get("schema") != 1 or data.get("archive") != "archive/steps":
            raise ValueError("Invalid historical snapshot index")
        return {
            name: row
            for name, row in data["steps"].items()
            if re.fullmatch(r"step[0-9]{4}", name)
        }

    def step_source(self, head: str | None, step: str) -> str | None:
        """Resolve a historical step without substituting a different source."""
        if not head:
            return None
        if self._source.tree(head, step):
            return head
        files = set(self._source.files(head))
        active = self._source.active_step(head)
        if active is None:
            return None
        if step == active:
            return head
        if step > active:
            return None
        row = self.archive_index(head, files).get(step)
        if row:
            revision = self._source.revision(row["commit"])
            if revision and self._source.root_tree(revision) == row["tree"]:
                return revision
            return None
        revision = self._source.revision(f"refs/tags/snapshot/{step}")
        if revision and self._source.active_step(revision) == step:
            return revision
        return None

    def adopted_identity(
        self, build: str, root: str, manifest: dict[str, Any]
    ) -> dict[str, str]:
        """Validate adoption against the original execution evidence."""
        verification = json.loads(
            self._source.read(build, f"{root}/tests/verification.json")
        )
        record = json.loads(self._source.read(build, f"{root}/adoption.json"))
        return adopted_qualification(manifest, verification, record)
