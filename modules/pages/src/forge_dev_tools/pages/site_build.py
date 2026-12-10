"""Build separate current and history Hugo roots and validate their boundary."""

import argparse
import hashlib
import html
import json
import posixpath
import shutil
import subprocess
import tarfile
import tempfile
import tomllib
from pathlib import Path
from time import perf_counter
from urllib.parse import urlsplit


def main() -> None:
    """Stage both Hugo projects and assemble one verified publication tree."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path("site"))
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--current-only", action="store_true")
    parser.add_argument("--lane", choices=("main", "dev", "test"))
    parser.add_argument("--projection", type=Path)
    args = parser.parse_args()
    if args.lane:
        if args.projection is None or args.repo:
            parser.error("--lane requires --projection, without --repo")
        render_lane(
            args.site.resolve(),
            args.projection.resolve(),
            args.build.resolve(),
            args.lane,
            current_only=args.current_only,
        )
        return
    if args.projection is not None:
        parser.error("--projection requires --lane")
    render(
        args.site.resolve(),
        args.build.resolve(),
        repo=args.repo,
        current_only=args.current_only,
    )


def render(
    site: Path,
    build: Path,
    *,
    repo: Path | None = None,
    current_only: bool = False,
) -> None:
    """Render the current documentation and each independent history lane."""
    content = build / "content"
    history = build / "history-content"
    output = build / "public"
    projects = build / "projects"
    if output.exists():
        shutil.rmtree(output)
    if projects.exists():
        shutil.rmtree(projects)
    _exclude_candidates(content)
    current_project = _stage(site, projects / "current", "current")
    _stage_current_inputs(current_project, content, build / "data")
    config = tomllib.loads((current_project / "hugo.toml").read_text())
    base = config["baseURL"].rstrip("/") + "/"
    revision = _published_revision(repo) if repo is not None else None
    runtime = "\n".join(
        subprocess.check_output(command, text=True).strip()
        for command in (["hugo", "version"], ["go", "version"])
    )
    _hugo(current_project, content, output, base)
    if current_only:
        return
    for lane, route in (("main", "history"), ("dev", "dev/history")):
        destination = output / route
        if destination.exists():
            raise ValueError(f"History overlaps current output: {route}")
        lane_base = base + route + "/"
        source = history / lane
        # Stage a fresh project for each lane: Hugo may generate go.sum/resources.
        project = _stage(site, projects / f"history-{lane}", "history")
        key = _history_key(project, source, lane_base, runtime)
        started = perf_counter()
        reused = (
            repo is not None
            and revision is not None
            and _restore_history(repo, revision, route, destination, source, key)
        )
        if not reused:
            _hugo(project, source, destination, lane_base)
            _write_history_manifest(destination, source, key)
        print(
            f"History {lane}: {'reused' if reused else 'rendered'} "
            f"in {perf_counter() - started:.3f}s",
            flush=True,
        )
        _legacy_redirects(output, route)
    audit(output, urlsplit(base).path)


def render_lane(
    site: Path,
    projection: Path,
    build: Path,
    lane: str,
    *,
    current_only: bool = False,
) -> None:
    """Render lane-local current pages and, by default, history."""
    from forge_dev_tools.pages.chapter_audit import audit_chapters
    from forge_dev_tools.pages.reader_audit import (
        audit_navigation,
        audit_readers,
        audit_test_readers,
    )

    if lane not in {"main", "dev", "test"}:
        raise ValueError("Unknown render lane")
    if build.exists():
        raise ValueError("Independent render destination already exists")
    content = build / "content"
    data = build / "data"
    source = projection / "content"
    if lane == "dev":
        source /= "dev"
    elif lane == "test":
        choices = [source / name for name in ("test", "pr") if (source / name).is_dir()]
        if len(choices) != 1:
            raise ValueError("Expected one test projection content root")
        source = choices[0]
    if not (source / "_index.md").is_file():
        raise ValueError("Missing projected lane landing page")
    if lane == "main" and any(
        (source / name).exists() for name in ("dev", "pr", "test")
    ):
        raise ValueError("Stable projection contains another lane")
    shutil.copytree(source, content)
    if (projection / "data").is_dir():
        shutil.copytree(projection / "data", data)
    (data / "forge").mkdir(parents=True, exist_ok=True)
    (data / "forge/publication.json").write_text(
        json.dumps({"lane": lane}) + "\n", encoding="utf-8"
    )
    project = _stage(site, build / "projects/current", "current")
    _stage_current_inputs(project, content, data)
    base = _lane_configuration(project, lane, content)
    output = build / "public"
    _hugo(project, content, output, base)
    if lane != "test" and not current_only:
        source_history = projection / "history-content" / lane
        if not (source_history / "_index.md").is_file():
            raise ValueError("Missing projected lane history")
        history = _stage(site, build / "projects/history", "history")
        history_base = base + "history/"
        _hugo(history, source_history, output / "history", history_base)
        _require_history_pages(output / "history", source_history)
        _legacy_redirects(output, "history")
    base_path = urlsplit(base).path
    if lane == "test":
        audit_test_readers(output, base_path)
    else:
        audit_navigation(output, base_path, lane)
        audit_chapters(
            data,
            output,
            site / "current/data/forge/specification_chapters.yml",
            base_path=base_path,
            lane=lane,
        )
        audit_readers(data, output, base_path, lane=lane)
    _audit_independent_lane(output, urlsplit(base).path, lane)


def _lane_configuration(project: Path, lane: str, content: Path) -> str:
    """Keep lane selection global and documentation destinations lane-local."""
    config = project / "hugo.toml"
    text = config.read_text(encoding="utf-8")
    root = tomllib.loads(text)["baseURL"].rstrip("/") + "/"
    base = root if lane == "main" else root + lane + "/"
    for route, target in (
        ("/", root),
        ("/dev", root + "dev/"),
        ("/pr", root + "test/"),
    ):
        old = f'pageRef = "{route}"'
        if text.count(old) != 1:
            raise ValueError(f"Missing current navigation entry: {route}")
        text = text.replace(old, f'url = "{target}"')
    text = text.replace('name = "PR preview"', 'name = "Test"')
    for title, route, page, weight in (
        ("API Reference", "api", "api/_index.md", -2),
        ("Cheatsheet", "cheatsheet", "cheatsheet/index.md", -1),
    ):
        if (content / page).is_file():
            text += (
                f'\n[[menu.main]]\n  name = "{title}"\n'
                f'  pageRef = "/{route}/"\n  weight = {weight}\n'
            )
    if lane == "test":
        text = text.replace('home = ["HTML", "RSS", "JSON"]', 'home = ["HTML"]')
        text = text.replace(
            '[[menu.main]]\n  name = "Search"\n  weight = 5\n'
            '  [menu.main.params]\n    type = "search"\n',
            "",
        )
        text += "\n[params.search]\n  enable = false\n"
    tomllib.loads(text)
    config.write_text(text, encoding="utf-8")
    return base


def _audit_independent_lane(output: Path, base_path: str, lane: str) -> None:
    if not (output / "index.html").is_file():
        raise ValueError("Missing generated lane landing page")
    indexes = sorted(output.rglob("*search-data*.json"))
    if lane == "test":
        if indexes:
            raise ValueError("Test evidence unexpectedly contains a search index")
        return
    if not indexes:
        raise ValueError("Current lane search index is missing")
    for path in indexes:
        if path.parent != output:
            raise ValueError(f"Search index outside current lane: {path}")
        for key in json.loads(path.read_text(encoding="utf-8")):
            route = urlsplit(key).path
            if not route.startswith(base_path):
                raise ValueError(f"Search route outside lane: {key}")
            relative = route.removeprefix(base_path)
            if (
                set(relative.strip("/").split("/")).intersection(
                    {
                        "history",
                        "steps",
                        "pr",
                        "test",
                        "candidate-specification-preview",
                    }
                )
                or not (output / relative / "index.html").is_file()
            ):
                raise ValueError(f"Invalid current lane search route: {key}")


_HISTORY_MANIFEST = ".forge-history-build.json"


def _tree_digest(root: Path, *, omit: str = "") -> str:
    """Hash complete file identities and bytes, independent of file mtimes."""
    entries = []
    for path in sorted(root.rglob("*")):
        name = path.relative_to(root).as_posix()
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink in history inputs/output: {path}")
        if path.is_file() and name != omit:
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            entries.append((name, digest.hexdigest()))
    return hashlib.sha256(json.dumps(entries).encode()).hexdigest()


def _history_key(project: Path, content: Path, base: str, runtime: str) -> str:
    inputs = {
        "schema": 1,
        "project": _tree_digest(project),
        "content": _tree_digest(content),
        "base": base,
        "runtime": runtime,
        "renderer": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    return hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()


def _published_revision(repo: Path) -> str | None:
    result = subprocess.run(
        ["git", "rev-parse", "--verify", "refs/remotes/origin/gh-pages^{commit}"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else None


def _require_history_pages(output: Path, content: Path) -> None:
    for source in content.rglob("*.md"):
        relative = source.relative_to(content)
        page = output / relative.parent / "index.html"
        if relative.name not in ("index.md", "_index.md"):
            page = output / relative.with_suffix("") / "index.html"
        if not page.is_file():
            raise ValueError(f"History page missing: {relative}")


def _write_history_manifest(output: Path, content: Path, key: str) -> None:
    _require_history_pages(output, content)
    manifest = {
        "schema": 1,
        "key": key,
        "output": _tree_digest(output, omit=_HISTORY_MANIFEST),
    }
    (output / _HISTORY_MANIFEST).write_text(
        json.dumps(manifest, sort_keys=True) + "\n", encoding="utf-8"
    )


def _restore_history(
    repo: Path, revision: str, route: str, output: Path, content: Path, key: str
) -> bool:
    """Restore a matching lane only from a previously published Git commit."""
    tree = f"{revision}:{route}"
    result = subprocess.run(
        ["git", "show", f"{tree}/{_HISTORY_MANIFEST}"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return False
    try:
        manifest = json.loads(result.stdout)
        if (
            not isinstance(manifest, dict)
            or manifest.get("schema") != 1
            or manifest.get("key") != key
        ):
            return False
        with tempfile.TemporaryDirectory(prefix="forge-history-reuse-") as directory:
            archive = Path(directory) / "history.tar"
            subprocess.run(
                ["git", "archive", "--format=tar", f"--output={archive}", tree],
                cwd=repo,
                capture_output=True,
                check=True,
            )
            output.mkdir(parents=True)
            with tarfile.open(archive) as source:
                source.extractall(output, filter="data")
        _require_history_pages(output, content)
        if _tree_digest(output, omit=_HISTORY_MANIFEST) != manifest.get("output"):
            raise ValueError("Published history output digest differs")
    except (
        OSError,
        ValueError,
        tarfile.TarError,
        subprocess.CalledProcessError,
    ) as error:
        print(f"History reuse rejected: {route}: {error}", flush=True)
        if output.exists():
            shutil.rmtree(output)
        return False
    return True


def audit(output: Path, base_path: str) -> None:
    """Check that the actual search data never crosses the site boundary."""
    required = (
        "index.html",
        "dev/index.html",
        "pr/index.html",
        "history/index.html",
        "dev/history/index.html",
        "steps/index.html",
        "dev/steps/index.html",
    )
    for name in required:
        if not (output / name).is_file():
            raise ValueError(f"Missing generated page: {name}")
    indexes = sorted(output.rglob("*search-data*.json"))
    if not indexes:
        raise ValueError("Current search index is missing")
    for path in indexes:
        if "history" in path.relative_to(output).parts:
            raise ValueError(f"History unexpectedly contains a search index: {path}")
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError(f"Invalid search index: {path}")
        for key in data:
            route = urlsplit(key).path
            if not route.startswith(base_path):
                raise ValueError(f"Search route outside site: {key}")
            relative = route.removeprefix(base_path)
            parts = relative.strip("/").split("/")
            if any(
                part in ("history", "steps", "pr", "candidate-specification-preview")
                for part in parts
            ):
                raise ValueError(f"Non-current search route: {key}")
            if not (output / relative / "index.html").is_file():
                raise ValueError(f"Search page is missing: {key}")
        print(f"Current search: {len(data)} pages, {path.stat().st_size} bytes")


def _stage(site: Path, project: Path, kind: str) -> Path:
    shared = site / "shared"
    shutil.copytree(shared, project, ignore=shutil.ignore_patterns("common.toml"))
    shutil.copytree(site / kind, project, dirs_exist_ok=True)
    config = project / "hugo.toml"
    combined = (
        config.read_text(encoding="utf-8").rstrip()
        + "\n\n"
        + (shared / "common.toml").read_text(encoding="utf-8")
    )
    tomllib.loads(combined)
    config.write_text(combined, encoding="utf-8")
    return project


def _stage_current_inputs(project: Path, content: Path, data: Path) -> None:
    """Mount generated data and authored content into the current Hugo project."""
    authored = project / "content"
    if authored.is_dir():
        shutil.copytree(authored, content, dirs_exist_ok=True)
    if data.is_dir():
        shutil.copytree(data, project / "data", dirs_exist_ok=True)


def _exclude_candidates(content: Path) -> None:
    for folder in ("pr", "candidate-specification-preview"):
        for path in (content / folder).rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            if not text.startswith("---\n"):
                raise ValueError(f"Missing generated front matter: {path}")
            header, delimiter, _ = text[4:].partition("\n---\n")
            if not delimiter:
                raise ValueError(f"Missing front matter delimiter: {path}")
            if "excludeSearch: true" not in header.splitlines():
                path.write_text(
                    text.replace("---\n", "---\nexcludeSearch: true\n", 1),
                    encoding="utf-8",
                )


def _hugo(project: Path, content: Path, output: Path, base: str) -> None:
    print(f"Render {base}", flush=True)
    subprocess.run(
        [
            "hugo",
            "--source",
            str(project),
            "--contentDir",
            str(content),
            "--destination",
            str(output),
            "--baseURL",
            base,
        ],
        check=True,
    )


def _legacy_redirects(output: Path, route: str) -> None:
    history = output / route
    old = history.parent / "steps"
    if old.exists():
        raise ValueError(f"Legacy routes overlap rendered content: {old}")
    for path in sorted(history.rglob("index.html")):
        relative = path.relative_to(history)
        if relative.parts[0] != "index.html" and not (
            relative.parts[0].startswith("step")
            and relative.parts[0][4:].isdigit()
            and len(relative.parts[0]) == 8
        ):
            continue
        target = old / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        url = posixpath.relpath(path.parent, target.parent) + "/"
        escaped = html.escape(url, quote=True)
        script_url = json.dumps(url)
        target.write_text(
            '<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<link rel="canonical" href="{escaped}">'
            f"<script>location.replace(new URL({script_url}, location.href).href"
            " + location.search + location.hash);</script>"
            f'<meta http-equiv="refresh" content="0; url={escaped}">'
            f'<title>Moved to history</title></head><body><a href="{escaped}">'
            "Open historical documentation</a></body></html>\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
