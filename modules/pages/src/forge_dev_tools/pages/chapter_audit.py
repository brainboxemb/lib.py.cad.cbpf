"""Audit native chapter routes against the exact normalized evidence."""

import argparse
import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import yaml

_ROUTES = {
    "main": "",
    "dev": "dev/",
    "candidate": "candidate-specification-preview/",
}
_PREFIXES = ("spec-", "bks-", "ver-")


def main() -> None:
    """Check all staged chapter lanes without running CAD."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--public", type=Path, required=True)
    parser.add_argument("--chapter", type=Path, required=True)
    args = parser.parse_args()
    audit_chapters(args.data, args.public, args.chapter)


def audit_chapters(data: Path, public: Path, chapter: Path) -> None:
    """Require all authored IDs once and no unqualified chapter routes."""
    keys = yaml.safe_load(chapter.read_text(encoding="utf-8"))["families"]
    for lane, prefix in _ROUTES.items():
        source = data / "forge/modeling" / f"{lane}.json"
        page = public / prefix / "specifications/solid-modeling/index.html"
        expected = None
        if source.is_file():
            payload = json.loads(source.read_text(encoding="utf-8"))
            expected = expected_records(payload["specifications"], keys)
        if expected is None:
            if page.exists():
                raise ValueError(f"Unexpected chapter without complete data: {lane}")
            continue
        parser = _Anchors()
        text = page.read_text(encoding="utf-8")
        parser.feed(text)
        actual = {
            identifier: count
            for identifier, count in parser.ids.items()
            if identifier.startswith(_PREFIXES)
        }
        wanted = {identifier.lower(): 1 for identifier in expected}
        if actual != wanted:
            raise ValueError(
                f"Chapter records differ in {lane}: missing "
                f"{sorted(wanted.keys() - actual.keys())}, extra "
                f"{sorted(actual.keys() - wanted.keys())}, duplicates "
                f"{sorted(key for key, count in actual.items() if count != 1)}"
            )
        if "Source revision:" not in text or "Qualified source:" in text:
            raise ValueError(f"Incorrect chapter provenance label: {lane}")
        if lane == "candidate" and "not an accepted release" not in text:
            raise ValueError("Missing candidate release warning")
        if parser.record_headings:
            raise ValueError(
                f"Controlled record IDs in navigation headings: {parser.record_headings}"
            )
        for field in ("step", "source_sha", "qualification"):
            if payload[field] not in text:
                raise ValueError(f"Missing chapter provenance {field}: {lane}")
        print(f"Native chapter {lane}: {len(wanted)} exact controlled record anchors")


def expected_records(specs: dict[str, Any], keys: list[str]) -> set[str] | None:
    """Independently derive the required records from canonical relations."""
    families = {family["key"]: family for family in specs["families"]}
    if not set(keys).issubset(families):
        return None
    ids: set[str] = set()
    for key in keys:
        family = families[key]
        clauses = {record["id"] for record in family["specifications"]}
        backends = {
            record["id"]
            for record in specs["backends"]
            if clauses.intersection(record["realizes"])
        }
        targets = clauses | backends | set(family["api"])
        verification = {
            record["id"]
            for record in specs["verifications"]
            if targets.intersection(record["verifies"])
        }
        selected = clauses | backends | verification
        if ids.intersection(selected):
            raise ValueError(f"Duplicate controlled records in chapter: {key}")
        ids.update(selected)
    return ids


class _Anchors(HTMLParser):
    def __init__(self) -> None:
        """Collect HTML anchor identities."""
        super().__init__()
        self.ids: Counter[str] = Counter()
        self.record_headings: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Count each rendered anchor."""
        if identifier := dict(attrs).get("id"):
            self.ids[identifier] += 1
            if tag in {"h1", "h2", "h3", "h4", "h5", "h6"} and identifier.startswith(
                _PREFIXES
            ):
                self.record_headings.append(identifier)


if __name__ == "__main__":
    main()
