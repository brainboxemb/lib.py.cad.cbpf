"""Build separate current and history Hugo roots and validate their boundary."""

import argparse
import html
import json
import posixpath
import shutil
import subprocess
import tomllib
from pathlib import Path
from urllib.parse import urlsplit


def main() -> None:
    """Stage both Hugo projects and assemble one verified publication tree."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path("site"))
    parser.add_argument("--build", type=Path, required=True)
    args = parser.parse_args()
    render(args.site.resolve(), args.build.resolve())


def render(site: Path, build: Path) -> None:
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
    history_project = _stage(site, projects / "history", "history")
    config = tomllib.loads((current_project / "hugo.toml").read_text())
    base = config["baseURL"].rstrip("/") + "/"
    _hugo(current_project, content, output, base)
    for lane, route in (("main", "history"), ("dev", "dev/history")):
        destination = output / route
        if destination.exists():
            raise ValueError(f"History overlaps current output: {route}")
        _hugo(history_project, history / lane, destination, base + route + "/")
        _legacy_redirects(output, route)
    audit(output, urlsplit(base).path)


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
