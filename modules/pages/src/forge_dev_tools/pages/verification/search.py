"""Validate rendered search boundaries independently of Hugo execution."""

import json
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree


def audit_combined_site(output: Path, base_path: str) -> None:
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


def audit_independent_lane(output: Path, base_path: str, lane: str) -> None:
    """Keep the search index and every indexed route within its lane."""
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


def audit_google_indexing(output: Path, base_path: str, lane: str) -> None:
    """Check rendered lane metadata without changing the local search index."""
    directive = '<meta name="googlebot" content="noindex, follow">'
    for path in (output / "index.html", output / "history/index.html"):
        if path.is_file():
            count = path.read_text(encoding="utf-8").count(directive)
            if count != (0 if lane == "main" else 1):
                raise ValueError(f"Incorrect Googlebot indexing policy: {path}")
    if lane == "main":
        root = ElementTree.parse(output / "sitemap.xml").getroot()
        namespace = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        for loc in root.findall(f"{namespace}url/{namespace}loc"):
            route = urlsplit(loc.text or "").path
            relative = route.removeprefix(base_path)
            excluded = {"dev", "test", "pr", "candidate-specification-preview"}
            if not route.startswith(base_path) or relative.split("/")[0] in excluded:
                raise ValueError(f"Nonproduction URL in MAIN sitemap: {loc.text}")
