"""Publish one explicitly claimed PR evidence snapshot, without running PR code."""

import io
import json
import os
import re
import shutil
import stat
import subprocess
import tempfile
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

LABEL = "pr-output"
BRANCH = "build/pr"
MAX_BYTES = 100 * 1024 * 1024


class PROutput:
    """Own the shared preview slot using trusted GitHub metadata."""

    def __init__(self, repository: str, root: Path) -> None:
        """Configure the repository and trusted source checkout."""
        self.repository = repository
        self.root = root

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

    def replace(self, output: Path, claim: dict[str, Any]) -> bool:
        """Replace only build/pr; return False for an identical tree."""
        target = f"refs/heads/{BRANCH}"
        existing = self._git(self.root, "ls-remote", "--heads", "origin", target)
        with tempfile.TemporaryDirectory(prefix="forge-pr-publish-") as directory:
            work = Path(directory) / "work"
            try:
                if existing:
                    self._git(self.root, "fetch", "--no-tags", "origin", target)
                    self._git(
                        self.root,
                        "worktree",
                        "add",
                        "--detach",
                        str(work),
                        "FETCH_HEAD",
                    )
                else:
                    self._git(
                        self.root, "worktree", "add", "--detach", str(work), "HEAD"
                    )
                    self._git(work, "switch", "--orphan", "pr-output-bootstrap")
                for child in work.iterdir():
                    if child.name == ".git":
                        continue
                    if child.is_dir():
                        shutil.rmtree(child)
                    else:
                        child.unlink()
                shutil.copytree(output, work, dirs_exist_ok=True)
                self._git(work, "config", "user.name", "github-actions[bot]")
                self._git(
                    work,
                    "config",
                    "user.email",
                    "41898282+github-actions[bot]@users.noreply.github.com",
                )
                self._git(work, "add", "-A")
                if not self._git(work, "diff", "--cached", "--name-only"):
                    return False
                self._git(work, "commit", "-m", "build: refresh shared PR output")
                if self.claim() != claim:
                    raise RuntimeError("PR claim changed before publication.")
                self._git(work, "push", "origin", f"HEAD:{target}")
                return True
            finally:
                subprocess.run(
                    ["git", "worktree", "remove", "--force", str(work)],
                    cwd=self.root,
                    check=False,
                    capture_output=True,
                )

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
                or any(part.startswith(".") for part in path.parts)
                or stat.S_ISLNK(item.external_attr >> 16)
                or item.filename in names
                or not (
                    item.filename == "summary.json"
                    or re.fullmatch(r"step[0-9]{4}/[A-Za-z0-9_./-]+", item.filename)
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
    changed = PROutput(os.environ["GITHUB_REPOSITORY"], Path.cwd()).publish()
    result = "true" if changed else "false"
    print(f"PR evidence changed: {result}")
    if output := os.environ.get("GITHUB_OUTPUT"):
        with Path(output).open("a", encoding="utf-8") as stream:
            stream.write(f"changed={result}\n")


if __name__ == "__main__":
    main()
