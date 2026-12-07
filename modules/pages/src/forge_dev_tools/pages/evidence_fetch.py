"""Fetch selected immutable text evidence without downloading archived binaries."""

import os
import re
import subprocess
from pathlib import Path

_ROOT = re.compile(r"(?:step[0-9]{4}|agent)")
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
    requested = "\n".join(identities) + "\n"
    results = subprocess.check_output(
        ["git", "cat-file", "--batch-check=%(objectname) %(objecttype)"],
        cwd=repo,
        input=requested,
        text=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
    )
    missing = []
    for line in results.splitlines():
        sha, kind = line.split()
        if sha not in identities or kind not in {"blob", "missing"}:
            raise ValueError("Invalid selected evidence blob identity")
        if kind == "missing":
            missing.append(sha)
    if missing:
        subprocess.run(
            [
                "git",
                "fetch",
                "--stdin",
                "--no-tags",
                "--no-write-fetch-head",
                "--filter=blob:none",
                "origin",
            ],
            cwd=repo,
            input="\n".join(missing) + "\n",
            text=True,
            check=True,
        )
    print(
        f"{root}: selected {len(identities)} unique text blobs; "
        f"fetched {len(missing)} missing blobs in one batch.",
        flush=True,
    )
