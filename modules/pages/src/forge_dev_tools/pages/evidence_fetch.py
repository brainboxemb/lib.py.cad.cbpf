"""Fetch selected immutable text evidence without downloading archived binaries."""

import os
import re
import subprocess
from pathlib import Path

_ROOT = re.compile(r"(?:(?:current/)?step[0-9]{4}|agent)")
_SHA = re.compile(r"[0-9a-f]{40}")


def evidence_blobs(repo: Path, evidence: str, root: str) -> dict[str, str]:
    """List blob metadata under exactly one selected evidence directory."""
    if not _ROOT.fullmatch(root) or not _SHA.fullmatch(evidence):
        raise ValueError("Invalid evidence selection")
    raw = subprocess.check_output(
        ["git", "ls-tree", "-r", "-z", evidence, "--", root], cwd=repo
    )
    blobs = {}
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        header, name = entry.split(b"\t", 1)
        mode, kind, sha = header.decode().split()
        path = name.decode("utf-8")
        if (
            mode != "100644"
            or kind != "blob"
            or not _SHA.fullmatch(sha)
            or not path.startswith(root + "/")
        ):
            raise ValueError("Invalid selected evidence entry")
        blobs[path] = sha
    return blobs


def prefetch_evidence_text(
    repo: Path, evidence: str, root: str, *, required: bool = True
) -> None:
    """Batch-fetch missing text in one directory, without old or binary blobs."""
    blobs = evidence_blobs(repo, evidence, root)
    identities = sorted(
        {
            sha
            for path, sha in blobs.items()
            if Path(path).suffix.lower() in {".json", ".md", ".xml"}
        }
    )
    if not identities:
        if required:
            raise ValueError("Selected step has no documentation evidence")
        return
    fetched = prefetch_blobs(repo, identities)
    print(
        f"{root}: selected {len(identities)} unique text blobs; "
        f"fetched {fetched} missing blobs in one batch.",
        flush=True,
    )


def prefetch_blobs(repo: Path, identities: list[str]) -> int:
    """Fetch missing selected blobs in one batch and return their count."""
    if not identities or any(not _SHA.fullmatch(sha) for sha in identities):
        raise ValueError("Invalid selected blob identities")
    identities = sorted(set(identities))
    missing = _missing_blobs(repo, identities)
    if missing:
        subprocess.run(
            [
                "git",
                "-c",
                "fetch.negotiationAlgorithm=noop",
                "fetch",
                "--stdin",
                "--no-tags",
                "--no-write-fetch-head",
                "--no-recurse-submodules",
                "--filter=blob:none",
                "origin",
            ],
            cwd=repo,
            input="\n".join(missing) + "\n",
            text=True,
            check=True,
        )
        if _missing_blobs(repo, missing):
            raise RuntimeError("Selected evidence blob fetch is incomplete")
    return len(missing)


def _missing_blobs(repo: Path, identities: list[str]) -> list[str]:
    requested = "\n".join(identities) + "\n"
    results = subprocess.check_output(
        ["git", "cat-file", "--batch-check=%(objectname) %(objecttype)"],
        cwd=repo,
        input=requested,
        text=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
    )
    missing = []
    seen = set()
    for line in results.splitlines():
        sha, kind = line.split()
        if sha in seen or sha not in identities or kind not in {"blob", "missing"}:
            raise ValueError("Invalid selected evidence blob identity")
        seen.add(sha)
        if kind == "missing":
            missing.append(sha)
    if seen != set(identities):
        raise ValueError("Incomplete selected evidence blob inspection")
    return missing
