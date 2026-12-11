"""Build the current Hugo site and validate its lane boundaries."""

import argparse
import json
import shutil
import subprocess
import tomllib
from pathlib import Path
from urllib.parse import urlsplit

from forge_dev_tools.pages.verification.search import (
    audit_combined_site,
    audit_independent_lane,
)


def main() -> None:
    """Render the selected current documentation."""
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
    """Render the current documentation only."""
    content = build / "content"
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
    _hugo(current_project, content, output, base)
    if not current_only:
        audit_combined_site(output, urlsplit(base).path)


def render_lane(
    site: Path,
    projection: Path,
    build: Path,
    lane: str,
    *,
    current_only: bool = False,
) -> None:
    """Render lane-local current pages."""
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
    audit_independent_lane(output, urlsplit(base).path, lane)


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


if __name__ == "__main__":
    main()
