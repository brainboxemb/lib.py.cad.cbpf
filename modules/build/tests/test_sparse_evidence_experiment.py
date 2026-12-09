"""Temporary read-only I023 experiment; do not merge."""

import json
import os
import subprocess
import time
from pathlib import Path

import pytest

from forge_dev_tools.evidence import adopted_qualification

_URL = "https://github.com/brainboxemb/lib.py.cad.cbpf.git"
_PATHS = (
    "step0133/manifest.json",
    "step0133/runtime.json",
    "current/step0133/manifest.json",
    "current/step0133/runtime.json",
    "current/step0133/adoption.json",
    "current/step0133/tests/verification.json",
)


@pytest.mark.parametrize(
    ("evidence", "source", "adopted"),
    [
        (
            "9bf6b4bc08e5d2f462d07adf8a87c7bd37853b6a",
            "3555e92d0377154c0b580289580f858210fa4173",
            False,
        ),
        (
            "2321398d85e59bdc1493000a3ea3d9fda3eb1a90",
            "97b5eeac604b4fdcce0995fe91173678c24364ac",
            True,
        ),
    ],
)
def test_pinned_sparse_evidence(tmp_path, capsys, evidence, source, adopted):
    if os.environ.get("GITHUB_ACTIONS") != "true":
        pytest.skip("Temporary hosted-runner timing experiment")
    started = time.monotonic()
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "remote", "add", "origin", _URL)
    _git(
        tmp_path, "fetch", "--depth=1", "--no-tags", "--filter=blob:none", "origin", evidence
    )
    _git(tmp_path, "sparse-checkout", "set", "--no-cone", *(f"/{p}" for p in _PATHS))
    _git(tmp_path, "checkout", "--detach", "FETCH_HEAD")
    elapsed = time.monotonic() - started
    assert _git(tmp_path, "rev-parse", "HEAD") == evidence

    expected = set(_PATHS if adopted else _PATHS[:2])
    actual = {
        path.relative_to(tmp_path).as_posix()
        for path in tmp_path.rglob("*")
        if path.is_file() and ".git" not in path.relative_to(tmp_path).parts
    }
    assert actual == expected
    for name in actual:
        assert _git(tmp_path, "hash-object", name) == _git(
            tmp_path, "rev-parse", f"HEAD:{name}"
        )

    step = tmp_path / ("current/step0133" if adopted else "step0133")
    manifest = json.loads((step / "manifest.json").read_text())
    if adopted:
        verification = json.loads((step / "tests/verification.json").read_text())
        record = json.loads((step / "adoption.json").read_text())
        identity = adopted_qualification(manifest, verification, record)
        assert identity["source_sha"] == source
        assert identity["branch"] == "dev"
    else:
        assert manifest["source_sha"] == source
        assert manifest["branch"] == "dev"
    assert manifest["result"] == "passed"
    assert not manifest["exploratory"]
    assert manifest["native_scope"] == "primary"
    assert set(manifest["gates"]) == {"static", "unit", "integration", "docs", "backend"}
    assert set(manifest["gates"].values()) == {"passed"}
    runtime = json.loads((step / "runtime.json").read_text())
    assert {"image", "image_id", "repo_digests", "cli_version"} <= set(runtime)
    with capsys.disabled():
        print(f"I023_RESULT {evidence}: {len(actual)} files, {elapsed:.3f} s", flush=True)


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(root), *args],
        stderr=subprocess.STDOUT,
        text=True,
        timeout=120,
    ).strip()
