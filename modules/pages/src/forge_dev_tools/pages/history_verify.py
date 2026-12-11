"""Prove the incremental migration against existing published Git trees, read-only."""

import argparse
import json
import re
import shutil
import subprocess
import tomllib
from collections import Counter
from html import unescape
from pathlib import Path
from time import perf_counter
from urllib.parse import unquote, urlsplit

from forge_dev_tools.archive import INVESTIGATIONS, PARKED_STEPS
from forge_dev_tools.pages.content.generator import SiteGenerator
from forge_dev_tools.pages.content.markdown import table_cell
from forge_dev_tools.pages.evidence_fetch import (
    evidence_blobs,
    prefetch_blobs,
    prefetch_source_text,
)
from forge_dev_tools.pages.git_snapshot import fetch_tips, remote_refs, stage
from forge_dev_tools.pages.git_source import GitSource, blob_link, source_prefix
from forge_dev_tools.pages.history.records import investigation_row
from forge_dev_tools.pages.history_bootstrap import bootstrap_index
from forge_dev_tools.pages.history_projection import (
    prefetch_step_evidence,
    project_accepted_step,
)
from forge_dev_tools.pages.history_publish import (
    compose_append,
    compose_stable_fill,
    history_identity,
    read_history_records,
)
from forge_dev_tools.pages.history_render import _render_steps, render_append
from forge_dev_tools.pages.history_update import (
    missing_stable_steps,
    prepare_stable_history,
    resolve_accepted,
)
from forge_dev_tools.pages.inputs.qualification import QualificationInputs
from forge_dev_tools.pages.link_audit import _Page
from forge_dev_tools.pages.publish import _tree_entries

_TARGET = "refs/heads/gh-pages"


def verify_published_history(
    repo: Path, site: Path, scratch: Path, lane: str, repository: str | None = None
) -> None:
    """Validate real stable gaps or incremental append without pushing refs."""
    if lane not in {"main", "dev"} or scratch.exists():
        raise ValueError("Invalid history validation destination")
    observed = remote_refs(repo, (_TARGET,))
    parent = observed[_TARGET]
    if parent is None:
        raise RuntimeError("Published history unavailable")
    fetch_tips(repo, observed)
    prefix = "dev/" if lane == "dev" else ""
    bootstrap = bootstrap_index(repo, parent, lane)
    paths = _git(repo, "diff", "--name-only", "--no-renames", parent, bootstrap)
    if paths not in ("", prefix + "history/.forge-history-records.json"):
        raise ValueError(f"History bootstrap modified existing output: {paths}")
    records = read_history_records(repo, bootstrap, lane)
    if not records:
        raise ValueError("Existing history index is empty")
    history, aliases = history_identity(repo, bootstrap, lane)
    old_steps = {
        route: {
            name: entry
            for name, entry in _tree_entries(repo, revision).items()
            if name.decode() in records
        }
        for route, revision in (("history", history), ("steps", aliases))
    }
    if lane == "main" and repository:
        names = ("refs/heads/main",)
        refs = remote_refs(repo, names)
        fetch_tips(repo, refs)
        source = refs[names[0]]
        boundary = GitSource(repo).active_step(source) if source else None
        if boundary is None:
            raise ValueError("Stable source has no milestone")
        missing = missing_stable_steps(boundary, records)
        if missing:
            verify_stable_gap(repo, scratch, repository, boundary, bootstrap, records)
            return
    number = int(max(records)[4:]) + 1
    while f"step{number:04d}" in PARKED_STEPS or (
        lane == "main" and f"step{number:04d}" in INVESTIGATIONS
    ):
        number += 1
    step = f"step{number:04d}"
    projection = scratch / "projection"
    page = projection / "content" / step / "_index.md"
    page.parent.mkdir(parents=True)
    page.write_text(
        f'---\ntitle: "{step}"\n---\n\nSynthetic history validation.\n',
        encoding="utf-8",
    )
    record = {
        "step": step,
        "snapshot": "a" * 40,
        "source": "b" * 40,
        "evidence": "c" * 40,
        "row": "Synthetic qualification | passed | 1 | 0 | 0",
    }
    if step in INVESTIGATIONS:
        record["source"] = INVESTIGATIONS[step].source
        record["row"] = investigation_row(step)
    build = scratch / "render"
    render_append(site, projection, build, lane, records, record)
    delta = stage(repo, build / "public", None, "validation only")
    combined = compose_append(repo, bootstrap, lane, delta, record)
    after = read_history_records(repo, combined, lane)
    if after != {**records, step: record}:
        raise ValueError("History append changed existing index records")
    for route, old in old_steps.items():
        new = _tree_entries(repo, f"{combined}:{prefix}{route}")
        if any(new.get(name) != entry for name, entry in old.items()):
            raise ValueError(f"History append changed existing {route} step trees")
        if step.encode() not in new:
            raise ValueError(f"Missing newly appended {route} step")
    changed = _git(repo, "diff", "--name-only", "--no-renames", bootstrap, combined)
    if any(
        not path.startswith((prefix + "history/", prefix + "steps/"))
        for path in changed.splitlines()
    ):
        raise ValueError("History append modified current publication")
    if compose_append(repo, combined, lane, delta, record) != combined:
        raise ValueError("History append is not idempotent")
    print(
        f"{lane}: {len(records)} old step trees and redirects preserved; "
        f"one synthetic {step} appended; no publication performed.",
        flush=True,
    )


def verify_stable_gap(
    repo: Path,
    scratch: Path,
    repository: str,
    boundary: str,
    parent: str,
    records: dict,
) -> None:
    """Exercise the actual missing stable inventory and Git composition read-only."""
    bundle = scratch / "bundle"
    prepare_stable_history(repo, repository, boundary, bundle)
    metadata = json.loads((bundle / "manifest.json").read_text())
    additions = metadata["records"]
    missing = missing_stable_steps(boundary, records)
    if [row["step"] for row in additions] != missing:
        raise ValueError("Stable gap proof inventory differs")
    delta = stage(repo, bundle / "public", None, "validation only")
    combined = compose_stable_fill(repo, parent, delta, additions)
    after = read_history_records(repo, combined, "main")
    if missing_stable_steps(boundary, after):
        raise ValueError("Stable history gap remains")
    for route in ("history", "steps"):
        old = _tree_entries(repo, f"{parent}:{route}")
        new = _tree_entries(repo, f"{combined}:{route}")
        if any(new.get(name.encode()) != old[name.encode()] for name in records):
            raise ValueError("Existing stable step trees changed")
    changed = _git(repo, "diff", "--name-only", "--no-renames", parent, combined)
    if any(
        not path.startswith(("history/", "steps/")) for path in changed.splitlines()
    ):
        raise ValueError("Stable gap repair changed another publication scope")
    print(
        f"main: real stable gap proof filled {len(missing)} missing pages; "
        f"{len(after)} total records; no publication performed.",
        flush=True,
    )


def verify_accepted_history(
    repo: Path, site: Path, scratch: Path, repository: str, step: str
) -> None:
    """Project and render a real archived milestone with its exact evidence."""
    if scratch.exists():
        raise ValueError("Invalid history validation destination")
    started = perf_counter()
    snapshot, source, evidence = resolve_accepted(repo, step)
    prefetch_step_evidence(repo, evidence, step)
    fetched = perf_counter()
    projection = scratch / "projection"
    record = project_accepted_step(
        repo, repository, step, snapshot, source, evidence, projection
    )
    generated = perf_counter()
    if record["row"].split(" | ")[1] != "passed":
        raise ValueError("Archived step is not rendered as accepted")
    observed = remote_refs(repo, (_TARGET,))
    parent = observed[_TARGET]
    if parent is None:
        raise RuntimeError("Published history unavailable")
    fetch_tips(repo, observed)
    bootstrap = bootstrap_index(repo, parent, "dev")
    records = {
        name: row
        for name, row in read_history_records(repo, bootstrap, "dev").items()
        if name < step
    }
    build = scratch / "render"
    render_started = perf_counter()
    render_append(site, projection, build, "dev", records, record)
    elapsed = perf_counter() - render_started
    folder = build / "public/history" / step
    page = (folder / "index.html").read_text(encoding="utf-8")
    if (
        source not in page
        or evidence not in page
        or "Qualification checks" not in page
        or "Test results" not in page
        or not (folder / "api/index.html").is_file()
        or not (folder / "cheatsheet/index.html").is_file()
    ):
        raise ValueError("Real archived source/evidence output is incomplete")
    if (build / "public/history" / max(records)).exists():
        raise ValueError("Previous step was rendered again")
    count = sum(1 for _ in folder.rglob("index.html"))
    full_projection = scratch / "full-projection"
    full_record = project_accepted_step(
        repo,
        repository,
        step,
        snapshot,
        source,
        evidence,
        full_projection,
        compact=False,
    )
    if full_record != record:
        raise ValueError("Compact history changed the accepted qualification record")
    full_build = scratch / "full-render"
    render_append(site, full_projection, full_build, "dev", records, full_record)
    full_folder = full_build / "public/history" / step
    _compare_compact_history(full_folder, folder)
    print(
        f"{step}: accepted archive {snapshot}, source {source}, evidence {evidence}; "
        f"{count} HTML pages, {record['row']}; "
        f"input {fetched - started:.2f}s, generation {generated - fetched:.2f}s, "
        f"render {elapsed:.2f}s; no publication performed.",
        flush=True,
    )


def verify_legacy_history(
    repo: Path,
    site: Path,
    scratch: Path,
    repository: str,
    step: str,
    *,
    published: str | None = None,
    lane: str = "dev",
) -> None:
    """Compare one published legacy qualification with a compact projection."""
    if scratch.exists() or not re.fullmatch(r"step[0-9]{4}", step):
        raise ValueError("Invalid legacy history comparison")
    if lane not in {"main", "dev"}:
        raise ValueError("Invalid history lane")
    parent = published
    if parent is None:
        observed = remote_refs(repo, (_TARGET,))
        parent = observed[_TARGET]
        if parent is None:
            raise RuntimeError("Published history unavailable")
        fetch_tips(repo, observed)
    records = read_history_records(repo, parent, lane)
    record = records.get(step)
    if not record or record.get("legacy") is not True:
        raise ValueError("Expected a published legacy record")
    reader = GitSource(repo)
    prefix = ("dev/" if lane == "dev" else "") + f"history/{step}/"
    source, evidence = _legacy_inputs(
        reader.read(parent, prefix + "index.html"), repository, step
    )
    missing = [sha for sha in {source, evidence} if reader.revision(sha) != sha]
    if missing:
        _git(
            repo,
            "fetch",
            "--depth=1",
            "--no-tags",
            "--filter=blob:none",
            "origin",
            *missing,
        )
    if any(reader.revision(sha) != sha for sha in (source, evidence)):
        raise ValueError("Published legacy input unavailable")
    prefetch_source_text(repo, source, step)
    prefetch_step_evidence(repo, evidence, step)
    artifacts = set(evidence_blobs(repo, evidence, step))
    manifest = json.loads(reader.read(evidence, f"{step}/manifest.json"))
    if (
        manifest.get("step") != step
        or manifest.get("source_sha") != source
        or manifest.get("branch") != lane
        or manifest.get("result") != "passed"
        or set(manifest.get("gates", {}))
        != {"static", "unit", "integration", "docs", "backend"}
        or set(manifest["gates"].values()) != {"passed"}
    ):
        raise ValueError("Legacy source or qualification identity differs")
    projection = scratch / "projection"
    row = SiteGenerator(reader, repository)._step(
        step,
        source,
        evidence,
        set(reader.files(source)),
        artifacts,
        projection / "content",
        section="",
        compact_history=True,
    )
    if row != record["row"]:
        raise ValueError("Compact legacy projection changed the qualification row")
    projection = _preserve_authoring_coverage(
        reader, parent, prefix, projection, scratch / "coverage-projection", step
    )
    build = scratch / "render"
    _render_steps(site, projection, build, lane, records, {step})
    folder = build / "public/history" / step
    old_bytes, new_bytes, count = _compare_legacy_routes(reader, parent, prefix, folder)
    _write_render_proof(
        scratch, parent, lane, record, source, evidence, old_bytes, new_bytes, count
    )
    print(
        f"{step}: legacy source {source}, evidence {evidence}; "
        f"{old_bytes:,} -> {new_bytes:,} bytes, "
        f"{count} old routes retained; no publication performed.",
        flush=True,
    )


def verify_source_only_history(
    repo: Path,
    site: Path,
    scratch: Path,
    repository: str,
    step: str,
    *,
    published: str | None = None,
    lane: str = "main",
) -> None:
    """Compare a legacy Stable source-only record without adding evidence."""
    if scratch.exists() or not re.fullmatch(r"step[0-9]{4}", step):
        raise ValueError("Invalid source-only history comparison")
    if lane not in {"main", "dev"}:
        raise ValueError("Invalid history lane")
    parent = published
    if parent is None:
        observed = remote_refs(repo, (_TARGET,))
        parent = observed[_TARGET]
        if parent is None:
            raise RuntimeError("Published history unavailable")
        fetch_tips(repo, observed)
    records = read_history_records(repo, parent, lane)
    record = records.get(step)
    if (
        not record
        or record.get("legacy") is not True
        or record["row"].split(" | ")[1] != "unavailable"
    ):
        raise ValueError("Expected a published source-only legacy record")
    reader = GitSource(repo)
    prefix = ("dev/" if lane == "dev" else "") + f"history/{step}/"
    original = reader.read(parent, prefix + "index.html")
    source = _legacy_source_only(original, repository, step)
    if reader.revision(source) != source:
        _git(
            repo,
            "fetch",
            "--depth=1",
            "--no-tags",
            "--filter=blob:none",
            "origin",
            source,
        )
    inputs = QualificationInputs(reader)
    # Legacy standalone archives have no active-step marker. Resolve the
    # published pin through the existing archive register, never a substitute.
    head: str | None = source
    if inputs.step_source(head, step) != source:
        head = reader.revision("HEAD")
    if (
        head is None
        or reader.revision(source) != source
        or inputs.step_source(head, step) != source
    ):
        raise ValueError("Published source-only step identity differs")
    prefetch_source_text(repo, source, step)
    projection = scratch / "projection"
    row = SiteGenerator(reader, repository)._step(
        step,
        head,
        None,
        set(reader.files(head)),
        set(),
        projection / "content",
        section="",
        compact_history=True,
    )
    if row != record["row"]:
        raise ValueError("Compact source-only projection changed the qualification row")
    source_path = source_prefix(step, set(reader.files(source))) + "examples/model.py"
    source_url = blob_link(f"https://github.com/{repository}/blob", source, source_path)
    page = projection / "content" / step / "_index.md"
    text = page.read_text(encoding="utf-8")
    page.write_text(
        _retain_legacy_root_title(original, text, source_url), encoding="utf-8"
    )
    projection = _preserve_authoring_coverage(
        reader, parent, prefix, projection, scratch / "coverage-projection", step
    )
    build = scratch / "render"
    _render_steps(site, projection, build, lane, records, {step})
    folder = build / "public/history" / step
    old_bytes, new_bytes, count = _compare_legacy_routes(reader, parent, prefix, folder)
    _write_render_proof(
        scratch, parent, lane, record, source, None, old_bytes, new_bytes, count
    )
    print(
        f"{step}: Stable source-only {source}; qualification unavailable; "
        f"{old_bytes:,} -> {new_bytes:,} bytes, "
        f"{count} old routes retained; no publication performed.",
        flush=True,
    )


def verify_shared_history(repo: Path, site: Path, scratch: Path, step: str) -> None:
    """Measure compatible detail routes for one explicitly equal record pair."""
    if scratch.exists() or not re.fullmatch(r"step[0-9]{4}", step):
        raise ValueError("Invalid shared history comparison")
    observed = remote_refs(repo, (_TARGET,))
    parent = observed[_TARGET]
    if parent is None:
        raise RuntimeError("Published history unavailable")
    fetch_tips(repo, observed)
    stable = read_history_records(repo, parent, "main").get(step)
    development = read_history_records(repo, parent, "dev").get(step)
    if not stable or stable.get("legacy") or stable != development:
        raise ValueError("Shared detail comparison requires equal explicit records")

    stable_blobs = _detail_blobs(repo, parent, step, "main")
    dev_blobs = _detail_blobs(repo, parent, step, "dev")
    common = stable_blobs.keys() & dev_blobs.keys()
    if not common:
        raise ValueError("Shared history has no corresponding detail routes")
    prefetch_blobs(
        repo,
        [
            blobs[route]
            for route in sorted(common)
            for blobs in (stable_blobs, dev_blobs)
        ],
    )
    config = tomllib.loads((site / "current/hugo.toml").read_text())
    base = urlsplit(config["baseURL"]).path.rstrip("/") + "/"
    reader = GitSource(repo)
    rows = _shared_rows(reader, parent, step, base, stable_blobs, dev_blobs)
    compatible = [row for row in rows if row["reason"] is None]
    gross = sum(row["dev_bytes"] for row in compatible)
    scratch.mkdir(parents=True)
    (scratch / "comparison.json").write_text(
        json.dumps(
            {"published_sha": parent, "record": stable, "details": rows},
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    if not compatible:
        raise ValueError("Shared history has no compatible detail routes")
    for row in rows:
        if row["reason"]:
            print(f"{row['route']}: {row['reason']}", flush=True)
    print(
        f"{step}: {len(compatible)}/{len(rows)} compatible DEV detail routes; "
        f"{gross:,} gross DEV bytes, not realized savings; "
        f"published {parent}; no publication performed.",
        flush=True,
    )


def verify_shared_inventory(
    repo: Path, site: Path, scratch: Path, repository: str
) -> None:
    """Compare every identity-supported history pair without publishing."""
    if scratch.exists():
        raise ValueError("Invalid shared history inventory destination")
    observed = remote_refs(repo, (_TARGET,))
    parent = observed[_TARGET]
    if parent is None:
        raise RuntimeError("Published history unavailable")
    fetch_tips(repo, observed)
    stable = read_history_records(repo, parent, "main")
    development = read_history_records(repo, parent, "dev")
    reader = GitSource(repo)
    selected, rejected = _shared_candidates(stable, development)
    legacy = {}
    evidence_commits: set[str] = set()
    for step, kind in selected.items():
        if kind != "legacy":
            continue
        try:
            source, evidence = _legacy_inputs(
                reader.read(parent, f"dev/history/{step}/index.html"),
                repository,
                step,
            )
        except ValueError as exc:
            rejected[step] = str(exc)
            continue
        if source != stable[step]["source"]:
            rejected[step] = "Legacy source differs"
            continue
        legacy[step] = evidence
        evidence_commits.update((evidence, stable[step]["evidence"]))
    missing = sorted(sha for sha in evidence_commits if reader.revision(sha) != sha)
    if missing:
        _git(
            repo,
            "fetch",
            "--depth=1",
            "--no-tags",
            "--filter=blob:none",
            "origin",
            *missing,
        )
    for step, evidence in legacy.items():
        original = reader.tree(evidence, step)
        target = reader.tree(stable[step]["evidence"], step)
        if not original or original != target:
            rejected[step] = "Legacy evidence subtree differs or is unavailable"
    config = tomllib.loads((site / "current/hugo.toml").read_text())
    base = urlsplit(config["baseURL"]).path.rstrip("/") + "/"
    reports = {}
    steps = sorted(selected.keys() - rejected.keys())
    # Restrict the transfer to HTML detail blobs for a bounded set of steps.
    for offset in range(0, len(steps), 5):
        group = steps[offset : offset + 5]
        pairs = {
            step: (
                _detail_blobs(repo, parent, step, "main"),
                _detail_blobs(repo, parent, step, "dev"),
            )
            for step in group
        }
        identities = sorted(
            {
                blobs[route]
                for main_blobs, dev_blobs in pairs.values()
                for route in main_blobs.keys() & dev_blobs.keys()
                for blobs in (main_blobs, dev_blobs)
            }
        )
        for start in range(0, len(identities), 256):
            prefetch_blobs(repo, identities[start : start + 256])
        for step, (main_blobs, dev_blobs) in pairs.items():
            rows = _shared_rows(reader, parent, step, base, main_blobs, dev_blobs)
            compatible = [row for row in rows if row["reason"] is None]
            gross = sum(row["dev_bytes"] for row in compatible)
            reports[step] = {
                "identity": selected[step],
                "stable_record": stable[step],
                "dev_record": development[step],
                "legacy_evidence": legacy.get(step),
                "details": rows,
                "compatible_routes": len(compatible),
                "gross_dev_bytes": gross,
            }
            reasons = Counter(row["reason"] for row in rows if row["reason"])
            print(
                f"{step} ({selected[step]}): {len(compatible)}/{len(rows)} "
                f"compatible detail routes, {gross:,} gross DEV bytes; "
                f"rejected: {dict(reasons)}",
                flush=True,
            )
    compatible_count = sum(report["compatible_routes"] for report in reports.values())
    route_count = sum(len(report["details"]) for report in reports.values())
    gross = sum(report["gross_dev_bytes"] for report in reports.values())
    scratch.mkdir(parents=True)
    (scratch / "comparison.json").write_text(
        json.dumps(
            {
                "published_sha": parent,
                "reports": reports,
                "rejected_steps": rejected,
                "compatible_routes": compatible_count,
                "detail_routes": route_count,
                "gross_dev_bytes": gross,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        f"Complete shared inventory: {len(reports)} identity-supported steps, "
        f"{len(rejected)} rejected; {compatible_count}/{route_count} "
        f"compatible DEV detail routes; {gross:,} gross DEV bytes; "
        f"published {parent}; no publication performed.",
        flush=True,
    )


def main() -> None:
    """Run the read-only migration and append qualification."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--site", type=Path, default=Path("site"))
    parser.add_argument("--scratch", type=Path, required=True)
    parser.add_argument("--lane", choices=("main", "dev"), required=True)
    step_group = parser.add_mutually_exclusive_group()
    step_group.add_argument("--accepted-step")
    step_group.add_argument("--legacy-step")
    step_group.add_argument("--source-only-step")
    step_group.add_argument("--shared-step")
    parser.add_argument("--repository")
    args = parser.parse_args()
    if args.accepted_step:
        if args.lane != "dev" or not args.repository:
            parser.error("Accepted archive validation requires dev and repository")
        verify_accepted_history(
            args.root.resolve(),
            args.site.resolve(),
            args.scratch.resolve(),
            args.repository,
            args.accepted_step,
        )
    elif args.legacy_step:
        if args.lane != "dev" or not args.repository:
            parser.error("Legacy history validation requires dev and repository")
        verify_legacy_history(
            args.root.resolve(),
            args.site.resolve(),
            args.scratch.resolve(),
            args.repository,
            args.legacy_step,
        )
    elif args.source_only_step:
        if args.lane != "main" or not args.repository:
            parser.error("Source-only history validation requires main and repository")
        verify_source_only_history(
            args.root.resolve(),
            args.site.resolve(),
            args.scratch.resolve(),
            args.repository,
            args.source_only_step,
        )
    elif args.shared_step == "all":
        if args.lane != "dev" or not args.repository:
            parser.error(
                "Complete shared history validation requires dev and repository"
            )
        verify_shared_inventory(
            args.root.resolve(),
            args.site.resolve(),
            args.scratch.resolve(),
            args.repository,
        )
    elif args.shared_step:
        if args.lane != "dev":
            parser.error("Shared history validation requires dev")
        verify_shared_history(
            args.root.resolve(),
            args.site.resolve(),
            args.scratch.resolve(),
            args.shared_step,
        )
    else:
        verify_published_history(
            args.root.resolve(),
            args.site.resolve(),
            args.scratch.resolve(),
            args.lane,
            args.repository,
        )


def _shared_candidates(
    stable: dict[str, dict], development: dict[str, dict]
) -> tuple[dict[str, str], dict[str, str]]:
    """Select explicit identities and legacy rows that still need proof."""
    selected = {}
    rejected = {}
    for step in sorted(development):
        left = stable.get(step)
        right = development[step]
        if not left:
            rejected[step] = "Stable step missing"
        elif not left.get("legacy") and left == right:
            selected[step] = "explicit"
        elif (
            not left.get("legacy")
            and right.get("legacy")
            and left["row"] == right["row"]
        ):
            selected[step] = "legacy"
        else:
            rejected[step] = "Published records differ"
    return selected, rejected


def _shared_rows(
    reader: GitSource,
    parent: str,
    step: str,
    base: str,
    stable_blobs: dict[str, str],
    dev_blobs: dict[str, str],
) -> list[dict]:
    rows: list[dict] = []
    for route in sorted(dev_blobs):
        if route not in stable_blobs:
            rows.append({"route": route, "reason": "Stable route missing"})
            continue
        old = reader.read_bytes(parent, f"dev/history/{step}/{route}")
        target = reader.read_bytes(parent, f"history/{step}/{route}")
        reason = _shared_detail_reason(target.decode(), old.decode(), base)
        rows.append({"route": route, "reason": reason, "dev_bytes": len(old)})
    return rows


def _detail_blobs(repo: Path, parent: str, step: str, lane: str) -> dict[str, str]:
    prefix = ("dev/" if lane == "dev" else "") + f"history/{step}/"
    raw = subprocess.check_output(
        ["git", "ls-tree", "-r", "-z", parent, "--", prefix], cwd=repo
    )
    blobs = {}
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        header, name = entry.split(b"\t", 1)
        mode, kind, sha = header.decode().split()
        route = name.decode("utf-8").removeprefix(prefix)
        if route == "api/index.html" or not route.endswith("/index.html"):
            continue
        if mode != "100644" or kind != "blob" or not re.fullmatch(r"[a-f0-9]{40}", sha):
            raise ValueError("Invalid historical detail blob")
        blobs[route] = sha
    return blobs


def _shared_detail_reason(stable: str, development: str, base: str) -> str | None:
    """Reject any difference except the generated step navigation."""
    parts = []
    for html in (stable, development):
        main = re.findall(r"<main\b[^>]*>.*?</main>", html, re.S)
        if len(main) != 1:
            return "Main HTML unavailable or ambiguous"
        nav = re.findall(
            r'<nav class="forge-history-nav"[^>]*>.*?</nav>', main[0], re.S
        )
        if len(nav) != 1:
            return "Step navigation unavailable or ambiguous"
        parts.append((main[0].replace(nav[0], "", 1), nav[0]))
    if parts[0][0] != parts[1][0]:
        return "Main content differs"
    stable_links = set(re.findall(r'href="([^"]+)"', parts[0][1]))
    dev_links = {
        base + "history/" + href.removeprefix(base + "dev/history/")
        if href.startswith(base + "dev/history/")
        else href
        for href in re.findall(r'href="([^"]+)"', parts[1][1])
    }
    if not dev_links or not dev_links <= stable_links:
        return "Step navigation destinations differ"
    pages = []
    for html in (stable, development):
        page = _Page()
        page.feed(html)
        page.close()
        pages.append(page)
    if pages[1].ids.keys() - pages[0].ids.keys():
        return "Stable fragments missing"
    return None


def _preserve_authoring_coverage(
    reader: GitSource,
    published: str,
    prefix: str,
    projection: Path,
    destination: Path,
    step: str,
) -> Path:
    """Do not introduce a guide that the exact original lane did not publish."""
    root = projection / "content" / step
    guide = root / "model-authoring"
    if not guide.exists() or reader.tree(published, prefix + "model-authoring"):
        return projection
    if {path.relative_to(guide).as_posix() for path in guide.rglob("*")} != {
        "index.md"
    }:
        raise ValueError("Unexpected authoring projection inventory")
    overview = root / "_index.md"
    text = overview.read_text(encoding="utf-8")
    link = "- [Model Authoring Guide](model-authoring/)\n"
    if text.count(link) != 1:
        raise ValueError("Expected generated authoring guide overview link")
    shutil.copytree(projection, destination)
    target = destination / "content" / step
    shutil.rmtree(target / "model-authoring")
    (target / "_index.md").write_text(text.replace(link, ""), encoding="utf-8")
    return destination


def _compare_legacy_routes(
    reader: GitSource, parent: str, prefix: str, folder: Path
) -> tuple[int, int, int]:
    """Require every published route and fragment before counting reduction."""
    old_routes = {
        Path(path.removeprefix(prefix))
        for path in reader.files(parent)
        if path.startswith(prefix) and path.endswith("index.html")
    }
    new_routes = {path.relative_to(folder) for path in folder.rglob("index.html")}
    if not old_routes or not old_routes <= new_routes:
        raise ValueError(f"Missing legacy routes: {sorted(old_routes - new_routes)}")
    old_bytes = 0
    for route in sorted(old_routes):
        original = reader.read(parent, prefix + route.as_posix())
        old_page = _Page()
        old_page.feed(original)
        old_page.close()
        candidate = _read_page(folder / route)
        missing_ids = old_page.ids.keys() - candidate.ids.keys()
        if missing_ids:
            raise ValueError(
                f"Missing legacy fragments at {route}: {sorted(missing_ids)}"
            )
        old_bytes += len(original.encode("utf-8"))
    new_bytes = sum((folder / route).stat().st_size for route in new_routes)
    if new_bytes >= old_bytes:
        raise ValueError("Legacy projection did not reduce the complete step")
    return old_bytes, new_bytes, len(old_routes)


def _write_render_proof(
    scratch: Path,
    parent: str,
    lane: str,
    record: dict,
    source: str,
    evidence: str | None,
    old_bytes: int,
    new_bytes: int,
    routes: int,
) -> None:
    (scratch / "proof.json").write_text(
        json.dumps(
            {
                "published_sha": parent,
                "lane": lane,
                "record": record,
                "source": source,
                "evidence": evidence,
                "old_bytes": old_bytes,
                "new_bytes": new_bytes,
                "routes": routes,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def _retain_legacy_root_title(original: str, markdown: str, source_url: str) -> str:
    """Preserve the published root example label only for its exact source."""
    pattern = (
        r'<h3 data-hextra-search-id="([^"]+)">([^<]+)'
        r'<span[^>]* id="([^"]+)"[^>]*></span>\s*<a[^>]*></a></h3>'
        r'\s*<p><a href="([^"]+)"[^>]*>Model source</a></p>'
    )
    matches = [
        (fragment, title, identifier)
        for fragment, title, identifier, href in re.findall(pattern, original)
        if unescape(href) == source_url
    ]
    if not matches:
        return markdown
    if len(matches) != 1 or matches[0][0] != matches[0][2]:
        raise ValueError("Ambiguous published root model heading")
    title = table_cell(unescape(matches[0][1]))
    current = f"### Root model\n\n[Model source]({source_url})"
    if markdown.count(current) != 1:
        raise ValueError("Compact root model source link differs")
    return markdown.replace(current, f"### {title}\n\n[Model source]({source_url})")


def _legacy_source_only(html: str, repository: str, step: str) -> str:
    """Recover the source pin without inventing qualified evidence."""
    if (
        "Qualification: <strong>unavailable</strong>" not in html
        or "Qualified source: <code>Unavailable</code>" not in html
    ):
        raise ValueError("Published record is not source-only")
    pattern = (
        rf'<a href="https://github\.com/{re.escape(repository)}/blob/'
        rf'([a-f0-9]{{40}})/(?:{re.escape(step)}/)?README\.md"[^>]*>'
        r"Step design and README</a>"
    )
    sources = set(re.findall(pattern, html))
    if len(sources) != 1:
        raise ValueError("Published source-only identity is ambiguous")
    return sources.pop()


def _legacy_inputs(html: str, repository: str, step: str) -> tuple[str, str]:
    """Recover only explicit source and manifest identities from the old page."""
    source = re.findall(r"Qualified source:\s*<code>([a-f0-9]{40})</code>", html)
    page = _Page()
    page.feed(html)
    page.close()
    pattern = re.compile(
        rf"https://github\.com/{re.escape(repository)}/blob/"
        rf"([a-f0-9]{{40}})/{re.escape(step)}/manifest\.json"
    )
    evidence = {match[1] for href in page.links if (match := pattern.fullmatch(href))}
    if len(set(source)) != 1 or len(evidence) != 1:
        raise ValueError("Published legacy source/evidence identity is ambiguous")
    return source[0], evidence.pop()


def _compare_compact_history(full: Path, compact: Path) -> None:
    """Compare rendered routes, heading fragments and compact reference targets."""
    full_routes = {path.relative_to(full) for path in full.rglob("index.html")}
    compact_routes = {path.relative_to(compact) for path in compact.rglob("index.html")}
    if full_routes != compact_routes:
        raise ValueError("Compact history changed the rendered page inventory")
    for route in (Path("index.html"), Path("api/index.html")):
        original = (full / route).read_text(encoding="utf-8")
        reduced_html = (compact / route).read_text(encoding="utf-8")
        headings = r'data-hextra-search-id="([^"]+)"'
        if set(re.findall(headings, original)) != set(
            re.findall(headings, reduced_html)
        ):
            raise ValueError(f"Compact history changed heading fragments: {route}")
        if len(reduced_html.encode()) >= len(original.encode()):
            raise ValueError(f"Compact history did not reduce {route}")
        print(
            f"{route}: {len(original.encode()):,} -> {len(reduced_html.encode()):,} bytes",
            flush=True,
        )
    pages = {route: _read_page(compact / route) for route in compact_routes}
    for route in sorted(full_routes):
        previous = _read_page(full / route)
        reduced = pages[route]
        missing = previous.ids.keys() - reduced.ids.keys()
        if missing:
            raise ValueError(
                f"Compact history lost fragments at {route}: {sorted(missing)}"
            )
        for href in set(reduced.links) - set(previous.links):
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path or not url.fragment:
                continue
            if url.path.startswith("/"):
                continue
            target = (compact / route.parent / unquote(url.path)).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(compact.resolve()):
                raise ValueError(f"Compact detail link leaves milestone: {href}")
            relative = target.relative_to(compact.resolve())
            if (
                relative not in pages
                or unquote(url.fragment) not in pages[relative].ids
            ):
                raise ValueError(f"Compact detail link is missing: {route}: {href}")
    root = pages[Path("api/index.html")]
    targets: dict[Path, _Page] = {}
    for href in root.links:
        url = urlsplit(href)
        if url.scheme or url.netloc or not url.path or not url.fragment:
            continue
        if url.path.startswith(("/", "../")):
            continue
        target = (compact / "api" / unquote(url.path) / "index.html").resolve()
        fragment = unquote(url.fragment)
        if not target.is_relative_to(compact.resolve()) or not target.is_file():
            raise ValueError(f"Compact history reference target is missing: {href}")
        if target not in targets:
            targets[target] = _read_page(target)
        if fragment not in root.ids or fragment not in targets[target].ids:
            raise ValueError(f"Compact history reference fragment is missing: {href}")
    if not targets:
        raise ValueError("Compact history reference has no detail links")
    full_size = sum((full / route).stat().st_size for route in full_routes)
    compact_size = sum((compact / route).stat().st_size for route in compact_routes)
    if compact_size >= full_size:
        raise ValueError("Compact history did not reduce the complete step")
    print(
        f"Complete step HTML: {full_size:,} -> {compact_size:,} bytes "
        f"({len(full_routes)} routes); exact qualification record retained.",
        flush=True,
    )


def _read_page(path: Path) -> _Page:
    page = _Page()
    page.feed(path.read_text(encoding="utf-8"))
    page.close()
    return page


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
