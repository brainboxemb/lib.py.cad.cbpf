"""Verify the bounded source prefetch inventory against actual Git trees."""

import subprocess

from forge_dev_tools.pages import evidence_fetch


def test_prefetch_source_only_reads_selected_step_text(tmp_path, monkeypatch):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    files = (
        "step0040/README.md",
        "step0040/examples/model.py",
        "step0040/examples/box/model.py",
        "step0040/examples/preview.png",
        "step0040/src/forge.py",
        "step0041/examples/model.py",
        "examples/model.py",
        "ci.yml",
    )
    for name in files:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(name)
    subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
    tree = subprocess.check_output(
        ["git", "write-tree"], cwd=tmp_path, text=True
    ).strip()
    calls = []

    def fetch(repo, identities):
        calls.extend(identities)
        return len(identities)

    monkeypatch.setattr(evidence_fetch, "prefetch_blobs", fetch)
    assert evidence_fetch.prefetch_source_text(tmp_path, tree, "step0040") == 4
    expected = {
        subprocess.check_output(
            ["git", "rev-parse", f"{tree}:{path}"], cwd=tmp_path, text=True
        ).strip()
        for path in (
            "step0040/README.md",
            "step0040/examples/model.py",
            "step0040/examples/box/model.py",
            "ci.yml",
        )
    }
    assert set(calls) == expected
