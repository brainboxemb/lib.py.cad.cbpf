"""Prepare and publish the TEST slot using only trusted workflow source."""

import json
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from forge_dev_tools.pages.git_snapshot import (
    fetch_tips,
    push_snapshots,
    remote_refs,
    stage,
)
from forge_dev_tools.pages.inputs.test_evidence import ClaimEvidenceSource
from forge_dev_tools.pages.test_lane import (
    _TARGETS,
    _context,
    _git,
    _import_evidence,
    _safe_tree,
    _sha256,
    _validate_projection,
)


def should_refresh(event: dict[str, Any], claim: dict[str, Any]) -> bool:
    """Ignore unrelated qualification completions; notifications are wake-ups."""
    run = event.get("workflow_run")
    if run is None or run["name"] == "PR claim change":
        return True
    if run["name"] != "Step qualification" or "pr" not in claim:
        return False
    if run["event"] == "pull_request":
        return run["head_sha"] == claim["head_sha"]
    return run["head_branch"] == claim["base"]


def prepare(root: Path, repository: str, output: Path) -> dict[str, Any]:
    """Pin the live claim and stage its evidence, without advancing remote refs."""
    evidence_source = ClaimEvidenceSource(repository, root)
    claim = evidence_source.claim()
    targets = remote_refs(root, _TARGETS)
    fetch_tips(root, targets)
    trusted = _git(root, "rev-parse", "HEAD")
    output.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix="forge-test-evidence-") as directory:
        evidence = Path(directory)
        owner = dict(claim)
        if claim["status"] == "claimed":
            owner.update(evidence_source.collect(claim, evidence))
        (evidence / "owner.json").write_text(
            json.dumps(owner, indent=2) + "\n", encoding="utf-8"
        )
        build = stage(
            root, evidence, targets[_TARGETS[0]], "build: refresh shared test output"
        )
    guards = {}
    if "base" in owner:
        if owner["base"] not in {"main", "dev"}:
            raise ValueError("Invalid TEST base")
        ref = f"refs/heads/{owner['base']}"
        guards = remote_refs(root, (ref,))
        if guards[ref] != owner["base_sha"]:
            raise RuntimeError("TEST base moved during preparation")
    renderer = owner["merge_sha"] if owner["status"] == "published" else trusted
    context = {
        "repository": repository,
        "trusted": trusted,
        "renderer": renderer,
        "build": build,
        "claim": claim,
        "owner": owner,
        "targets": targets,
        "guards": guards,
    }
    _pack_evidence(root, build, output / "evidence.pack")
    context["pack_sha256"] = _sha256(output / "evidence.pack")
    _fresh(evidence_source, context)
    (output / "context.json").write_text(
        json.dumps(context, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return context


def publish(
    root: Path,
    repository: str,
    preparation: Path,
    projection: Path,
    site: Path,
    context_sha256: str,
) -> None:
    """Accept only the prepared claim's data and publish the static TEST lane."""
    from forge_dev_tools.pages.publish import publish_lane

    context = _context(preparation, repository, context_sha256)
    if _git(root, "rev-parse", "HEAD") != context["trusted"]:
        raise RuntimeError("TEST publication is not using the prepared trusted source")
    evidence_source = ClaimEvidenceSource(repository, root)
    _fresh(evidence_source, context)
    _validate_projection(projection, context)
    _safe_tree(site)
    if not (site / "index.html").is_file():
        raise ValueError("Missing TEST landing page")
    fetch_tips(root, context["targets"])
    # Import the pack only from the trusted preparation job, never the renderer.
    _import_evidence(root, preparation, context)
    document = stage(
        root,
        projection,
        context["targets"][_TARGETS[1]],
        "docs: refresh shared test output",
    )
    _fresh(evidence_source, context)
    push_snapshots(
        root,
        context["targets"],
        {_TARGETS[0]: context["build"], _TARGETS[1]: document},
    )
    refs = {"build/test": context["build"], "doc/test": document}
    refs.update(
        {ref.removeprefix("refs/heads/"): sha for ref, sha in context["guards"].items()}
    )
    if evidence_source.claim() != context["claim"]:
        raise RuntimeError("TEST claim changed before static publication")
    publish_lane(root, site, "test", refs)


def _pack_evidence(root: Path, build: str, output: Path) -> None:
    """Pack only the staged evidence commit and its tree, not parent history."""
    objects = {
        build,
        _git(root, "rev-parse", f"{build}^{{tree}}"),
        *_git(
            root, "ls-tree", "-r", "-t", "--format=%(objectname)", build
        ).splitlines(),
    }
    with output.open("xb") as stream:
        subprocess.run(
            ["git", "pack-objects", "--stdout"],
            cwd=root,
            input=("\n".join(sorted(objects)) + "\n").encode(),
            stdout=stream,
            check=True,
        )


def _fresh(evidence_source: ClaimEvidenceSource, context: dict[str, Any]) -> None:
    if evidence_source.claim() != context["claim"]:
        raise RuntimeError("TEST claim changed during publication")
    refs = {**context["targets"], **context["guards"]}
    if remote_refs(evidence_source.root, tuple(refs)) != refs:
        raise RuntimeError("TEST target or base moved during publication")
