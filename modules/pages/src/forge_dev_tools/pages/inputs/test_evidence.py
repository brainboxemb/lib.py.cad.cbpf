"""Read the exclusive TEST claim and collect its exact qualification evidence."""

import json
import subprocess
from pathlib import Path
from typing import Any

from forge_dev_tools.evidence_archive import (
    MAX_BYTES,
    StaleEvidence,
    extract_evidence,
    step_evidence_name,
)

LABEL = "pr-output"


class ClaimEvidenceSource:
    """Read trusted GitHub claim metadata and qualification artifacts."""

    def __init__(self, repository: str, root: Path) -> None:
        """Configure the repository and source checkout."""
        self.repository = repository
        self.root = root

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
            artifact_name = step_evidence_name(run["run_attempt"])
            candidates = [
                artifact
                for artifact in artifacts
                if artifact["name"] == artifact_name and not artifact["expired"]
            ]
            if len(candidates) != 1:
                # No product evidence for this attempt (e.g. a package-only
                # request). An older result must not substitute for it.
                return {"status": "waiting", "conclusion": "unavailable"}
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
