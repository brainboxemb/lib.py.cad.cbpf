"""Read-only historical corpus migration using the existing immutable projections."""

import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from forge_dev_tools.pages import history_capacity, history_publish
from forge_dev_tools.pages.evidence_fetch import prefetch_blobs
from forge_dev_tools.pages.git_snapshot import fetch_tips, remote_refs, stage
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.history_compact import compact_plain_code
from forge_dev_tools.pages.history_projection import (
    prefetch_step_evidence,
    project_accepted_step,
)
from forge_dev_tools.pages.history_render import _render_steps
from forge_dev_tools.pages.history_storage import measure_storage
from forge_dev_tools.pages.history_update import resolve_accepted
from forge_dev_tools.pages.history_verify import (
    _compare_legacy_routes,
    _preserve_authoring_coverage,
    _write_render_proof,
    verify_legacy_history,
    verify_source_only_history,
)
from forge_dev_tools.pages.hosting import _measure_tree
from forge_dev_tools.pages.link_audit import _Page

_TARGET = "refs/heads/gh-pages"


def verify_corpus(
    repo: Path,
    site: Path,
    repository: str,
    output: Path,
    *,
    selection: set[str] | None = None,
    pack_proof: bool = False,
) -> None:
    """Render every eligible record, retain failures, and measure one complete tree."""
    if output.exists():
        raise ValueError("Corpus proof destination already exists")
    observed = remote_refs(repo, (_TARGET,))
    published = observed[_TARGET]
    if published is None:
        raise ValueError("Published site unavailable")
    fetch_tips(repo, observed)
    reader = GitSource(repo)
    baseline = reader.root_tree(published)
    if baseline is None:
        raise ValueError("Published tree unavailable")
    inventory = json.loads(
        subprocess.check_output(
            ["gh", "api", f"repos/{repository}/git/trees/{baseline}?recursive=1"],
            text=True,
        )
    )
    before, before_count, before_lanes = _measure_tree(inventory)
    if inventory["sha"] != baseline:
        raise ValueError("Published tree inventory identity differs")
    known = history_capacity._known_sizes(repo, baseline, inventory)
    published_blobs = history_capacity._blob_entries(repo, baseline)
    candidate = baseline
    indexes = {
        lane: history_publish.read_history_records(repo, published, lane)
        for lane in ("main", "dev")
    }
    total_records = sum(len(records) for records in indexes.values())
    all_steps = {step for records in indexes.values() for step in records}
    if selection is not None and (not selection or selection - all_steps):
        raise ValueError("Selected steps are absent from published history")
    output.mkdir(parents=True)
    results: dict[str, dict] = {}
    changed_prefixes: set[str] = set()
    with TemporaryDirectory(prefix="history-corpus-") as directory:
        work = Path(directory)
        cache = work / "accepted"
        for lane, records in indexes.items():
            staged = work / lane / "public"
            receipts: list[dict] = []
            for step, record in sorted(records.items()):
                if selection is not None and step not in selection:
                    continue
                prefix = ("dev/" if lane == "dev" else "") + f"history/{step}/"
                key = f"{lane}/{step}"
                with TemporaryDirectory(prefix=f"{step}-", dir=work) as temporary:
                    scratch = Path(temporary) / "proof"
                    try:
                        selected = [
                            sha
                            for path, (_, sha) in published_blobs.items()
                            if path.startswith(prefix) and path.endswith("index.html")
                        ]
                        if selected:
                            prefetch_blobs(repo, selected)
                        _prove_record(
                            repo,
                            site,
                            repository,
                            published,
                            lane,
                            records,
                            record,
                            scratch,
                            cache,
                        )
                        receipt = json.loads(
                            (scratch / "proof.json").read_text(encoding="utf-8")
                        )
                        receipt["method"] = "projection"
                        rendered = scratch / "render/public"
                        _stage_record(reader, published, prefix, rendered, staged, step)
                    except (
                        ValueError,
                        RuntimeError,
                        subprocess.CalledProcessError,
                    ) as error:
                        reason = str(error)
                        try:
                            receipt = _stage_retained_record(
                                reader, published, lane, record, staged
                            )
                        except ValueError as fallback:
                            results[key] = {
                                "record": record,
                                "retained": reason,
                                "fallback": str(fallback),
                            }
                            print(f"{key}: retained original: {reason}", flush=True)
                            _checkpoint(output, published, results)
                            continue
                        receipt["projection_rejected"] = reason
                        print(f"{key}: retained-page compaction: {reason}", flush=True)
                    receipts.append(receipt)
                    changed_prefixes.add(prefix)
                    results[key] = receipt
                    _checkpoint(output, published, results)
                    print(
                        f"{key}: {receipt['old_bytes']:,} -> {receipt['new_bytes']:,} "
                        f"bytes ({receipt['routes']} routes)",
                        flush=True,
                    )
            if receipts:
                delta = stage(repo, staged, None, "validation-only compact corpus")
                candidate = history_capacity._compose_replacements(
                    repo, candidate, published, lane, delta, receipts
                )
            print(f"{lane}: {len(receipts)}/{len(records)} replaced", flush=True)
    changed = subprocess.check_output(
        ["git", "diff", "--name-only", "--no-renames", published, candidate],
        cwd=repo,
        text=True,
    ).splitlines()
    for path in changed:
        relative = path.removeprefix("dev/")
        if any(path.startswith(prefix) for prefix in changed_prefixes):
            continue
        if relative not in {
            "history/.forge-history-records.json",
            "history/.forge-history-migration.json",
        } and not relative.startswith(("history/css/", "history/js/")):
            raise ValueError(f"Corpus candidate changed unrelated path: {path}")
    current_published = remote_refs(repo, (_TARGET,))[_TARGET]
    after, after_count, after_lanes = _measure_tree(
        history_capacity._candidate_inventory(repo, candidate, known)
    )
    if pack_proof:
        _measure_packed_history(repo, published, candidate, results, output)
    replaced = sum("retained" not in result for result in results.values())
    (output / "candidate.json").write_text(
        json.dumps(
            {
                "published_sha": published,
                "published_tree": baseline,
                "candidate_tree": candidate,
                "current_published_sha": current_published,
                "baseline_current": current_published == published,
                "total_records": total_records,
                "full_inventory": len(results) == total_records,
                "selection": sorted(selection) if selection is not None else "all",
                "before_bytes": before,
                "after_bytes": after,
                "before_files": before_count,
                "after_files": after_count,
                "before_lanes": before_lanes,
                "after_lanes": after_lanes,
                "replaced": replaced,
                "retained": len(results) - replaced,
                "projections": sum(
                    result.get("method") == "projection" for result in results.values()
                ),
                "retained_html": sum(
                    result.get("method") == "retained-html"
                    for result in results.values()
                ),
                "records": results,
                "changed_paths": changed,
                "capacity_target_met": after <= 900_000_000,
                "publication_authorized": False,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        f"Complete corpus candidate: {before:,} -> {after:,} bytes; "
        f"{replaced}/{len(results)} records replaced; "
        f"{before_count:,} -> {after_count:,} paths; "
        f"tree {candidate}; no publication performed.",
        flush=True,
    )


def _measure_packed_history(
    repo: Path,
    published: str,
    candidate: str,
    results: dict[str, dict],
    output: Path,
) -> None:
    """Compare exact original and compact paths in a separate storage experiment."""
    reader = GitSource(repo)
    prefixes = {
        ("dev/" if lane == "dev" else "") + f"history/{step}/"
        for lane, step in (key.split("/") for key in results)
    }
    paths = sorted(
        path
        for path in reader.files(published)
        if path.endswith("index.html")
        and any(path.startswith(prefix) for prefix in prefixes)
    )
    candidate_paths = set(reader.files(candidate))
    if not set(paths) <= candidate_paths:
        raise ValueError("Storage comparison lost a selected History route")
    reports = {}
    with TemporaryDirectory(prefix="history-storage-proof-") as directory:
        for name, revision in (("original", published), ("compact", candidate)):
            reports[name] = measure_storage(
                ((path, reader.read_bytes(revision, path)) for path in paths),
                Path(directory) / name,
            )
    (output / "storage.json").write_text(
        json.dumps(
            {
                "published_sha": published,
                "candidate_tree": candidate,
                "reports": reports,
                "publication_authorized": False,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print("History storage proof (not a website): " + json.dumps(reports), flush=True)


def _checkpoint(output: Path, published: str, results: dict[str, dict]) -> None:
    """Retain measured per-step progress even if complete composition fails."""
    (output / "progress.json").write_text(
        json.dumps(
            {"published_sha": published, "records": results},
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def _stage_retained_record(
    reader: GitSource, published: str, lane: str, record: dict, staged: Path
) -> dict:
    """Compact original plain code only, preserving all other published content."""
    step = record["step"]
    prefix = ("dev/" if lane == "dev" else "") + f"history/{step}/"
    paths = [path for path in reader.files(published) if path.startswith(prefix)]
    if not paths:
        raise ValueError("No published step paths")
    old_bytes = new_bytes = routes = blocks = 0
    with TemporaryDirectory(prefix="retained-history-") as directory:
        root = Path(directory) / "step"
        root.mkdir()
        for path in paths:
            relative = Path(path.removeprefix(prefix))
            if relative.is_absolute() or ".." in relative.parts:
                raise ValueError("Unsafe published step path")
            original = reader.read_bytes(published, path)
            candidate = original
            if relative.name == "index.html":
                routes += 1
                original_html = original.decode("utf-8")
                compact, count = compact_plain_code(original_html)
                blocks += count
                candidate = compact.encode("utf-8")
                if count:
                    previous, reduced = _Page(), _Page()
                    previous.feed(original_html)
                    previous.close()
                    reduced.feed(compact)
                    reduced.close()
                    if previous.ids != reduced.ids or previous.links != reduced.links:
                        raise ValueError("Retained-page fragments or links differ")
            old_bytes += len(original)
            new_bytes += len(candidate)
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(candidate)
        if not blocks or new_bytes >= old_bytes:
            raise ValueError("No safely reducible plain code blocks")
        shutil.copytree(root, staged / "history" / step)
    return {
        "published_sha": published,
        "lane": lane,
        "record": record,
        "method": "retained-html",
        "old_bytes": old_bytes,
        "new_bytes": new_bytes,
        "routes": routes,
        "code_blocks": blocks,
    }


def _prove_record(
    repo: Path,
    site: Path,
    repository: str,
    published: str,
    lane: str,
    records: dict[str, dict],
    record: dict,
    scratch: Path,
    cache: Path,
) -> None:
    step = record["step"]
    if not re.fullmatch(r"step[0-9]{4}", step):
        raise ValueError("Invalid published step")
    status = record["row"].split(" | ")[1]
    if record.get("legacy") is True:
        if status == "passed":
            verify_legacy_history(
                repo, site, scratch, repository, step, published=published, lane=lane
            )
        elif status == "unavailable":
            verify_source_only_history(
                repo, site, scratch, repository, step, published=published, lane=lane
            )
        else:
            raise ValueError(f"Preserve historical status {status}")
        return
    if status != "passed":
        raise ValueError(f"Preserve historical status {status}")
    projection = cache / step
    if not projection.exists():
        snapshot, source, evidence = resolve_accepted(repo, step)
        if (snapshot, source, evidence) != (
            record["snapshot"],
            record["source"],
            record["evidence"],
        ):
            raise ValueError("Published record differs from accepted archive")
        prefetch_step_evidence(repo, evidence, step)
        generated = project_accepted_step(
            repo, repository, step, snapshot, source, evidence, projection
        )
    else:
        generated = json.loads((projection / "record.json").read_text(encoding="utf-8"))
    if generated != record:
        raise ValueError("Compact projection changed the accepted record")
    prefix = ("dev/" if lane == "dev" else "") + f"history/{step}/"
    projection = _preserve_authoring_coverage(
        GitSource(repo),
        published,
        prefix,
        projection,
        scratch / "coverage-projection",
        step,
    )
    build = scratch / "render"
    _render_steps(site, projection, build, lane, records, {step})
    before, after, count = _compare_legacy_routes(
        GitSource(repo), published, prefix, build / "public/history" / step
    )
    _write_render_proof(
        scratch,
        published,
        lane,
        record,
        record["source"],
        record["evidence"],
        before,
        after,
        count,
    )


def _stage_record(
    reader: GitSource,
    published: str,
    prefix: str,
    rendered: Path,
    staged: Path,
    step: str,
) -> None:
    """Require the exact published path inventory and merge immutable assets."""
    folder = rendered / "history" / step
    old = {
        path.removeprefix(prefix)
        for path in reader.files(published)
        if path.startswith(prefix)
    }
    new = {
        path.relative_to(folder).as_posix()
        for path in folder.rglob("*")
        if path.is_file()
    }
    if not old or old != new:
        raise ValueError("Published and compact step path inventories differ")
    target = staged / "history"
    for asset in ("css", "js"):
        assets = rendered / "history" / asset
        if not assets.exists():
            continue
        for path in assets.rglob("*"):
            if path.is_file():
                dest = target / asset / path.relative_to(assets)
                if dest.exists() and dest.read_bytes() != path.read_bytes():
                    raise ValueError("Immutable asset differs across renders")
    for asset in ("css", "js"):
        assets = rendered / "history" / asset
        if assets.exists():
            shutil.copytree(assets, target / asset, dirs_exist_ok=True)
    shutil.copytree(folder, target / step)


def main() -> None:
    """Run the explicit corpus capacity proof, not a publication."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--site", type=Path, default=Path("site"))
    parser.add_argument("--repository", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--selection", default="all")
    parser.add_argument("--pack-proof", action="store_true")
    args = parser.parse_args()
    selection = None if args.selection == "all" else set(args.selection.split(","))
    if selection is not None and any(
        not re.fullmatch(r"step[0-9]{4}", step) for step in selection
    ):
        parser.error("Selection must be all or comma-separated step IDs")
    verify_corpus(
        args.root.resolve(),
        args.site.resolve(),
        args.repository,
        args.output.resolve(),
        selection=selection,
        pack_proof=args.pack_proof,
    )


if __name__ == "__main__":
    main()
