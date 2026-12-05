"""Verify detailed family page compatibility before replacing presentation."""

import argparse
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path


def main() -> None:
    """Compare two actual Hugo outputs for the same normalized family inventory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    args = parser.parse_args()
    payload = json.loads(args.data.read_text(encoding="utf-8"))
    keys = [family["key"] for family in payload["specifications"]["families"]]
    errors = compare_families(args.baseline, args.candidate, keys)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Rendered family compatibility passed: {len(keys)} family routes")


def compare_families(baseline: Path, candidate: Path, keys: list[str]) -> list[str]:
    """Require legacy content identities, references, code and exact local assets."""
    if not keys or len(set(keys)) != len(keys):
        raise ValueError("Invalid or duplicate family inventory")
    errors: list[str] = []
    for key in keys:
        if not re.fullmatch(r"[a-z0-9-]+(?:/[a-z0-9-]+)*", key):
            raise ValueError(f"Invalid family route: {key}")
        errors.extend(_compare_family(baseline / key, candidate / key, key))
    return errors


def _compare_family(before: Path, after: Path, key: str) -> list[str]:
    errors: list[str] = []
    if not (before / "index.html").is_file():
        return [f"{key}: missing reference family page"]
    if not (after / "index.html").is_file():
        return [f"{key}: missing candidate family page"]
    reference = _read(before / "index.html")
    rendered = _read(after / "index.html")
    for label, page in (("reference", reference), ("candidate", rendered)):
        if page.content_regions != 1:
            errors.append(f"{key}: expected one {label} content region")
        for identifier, count in sorted(page.ids.items()):
            if count > 1:
                errors.append(f"{key}: duplicate {label} anchor {identifier}")
    for label, expected, actual in (
        ("anchor", set(reference.ids), set(rendered.ids)),
        ("link", reference.links, rendered.links),
        ("image", reference.images, rendered.images),
    ):
        for value in sorted(expected - actual):
            errors.append(f"{key}: missing {label} {value}")
    for record, summary in reference.summaries.items():
        if rendered.summaries.get(record) != summary:
            errors.append(f"{key}: changed verification summary {record}")
    for record, cases in reference.cases.items():
        if rendered.cases.get(record) != cases:
            errors.append(f"{key}: changed verification cases {record}")
    for code, count in (reference.code - rendered.code).items():
        errors.append(f"{key}: missing or changed code block ({count}): {code[:80]!r}")
    for path in sorted(before.rglob("*")):
        if not path.is_file() or path.suffix == ".html":
            continue
        relative = path.relative_to(before)
        target = after / relative
        if not target.is_file() or target.read_bytes() != path.read_bytes():
            errors.append(f"{key}: missing or changed bundle asset {relative}")
    return errors


def _read(path: Path) -> "_Content":
    page = _Content()
    page.feed(path.read_text(encoding="utf-8"))
    page.close()
    return page


class _Content(HTMLParser):
    """Collect content only, excluding the theme's navigation and table of contents."""

    def __init__(self) -> None:
        super().__init__()
        self.content_regions = 0
        self.ids: Counter[str] = Counter()
        self.links: set[str] = set()
        self.images: set[str] = set()
        self.code: Counter[str] = Counter()
        self._depth = 0
        self._pre: list[str] | None = None
        self.summaries: dict[str, str] = {}
        self.cases: dict[str, Counter[tuple[str, ...]]] = {}
        self._record = False
        self._record_id: str | None = None
        self._summary: list[str] = []
        self._status = False
        self._rows: Counter[tuple[str, ...]] = Counter()
        self._row: list[str] | None = None
        self._cell: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "div":
            if self._depth:
                self._depth += 1
            elif "content" in (values.get("class") or "").split():
                self._depth = 1
                self.content_regions += 1
        if not self._depth:
            return
        if tag == "details" and "forge-record" in (
            values.get("class") or ""
        ).split():
            self._record = True
            self._record_id = None
            self._summary = []
            self._rows = Counter()
        if identifier := values.get("id"):
            self.ids[identifier] += 1
            if self._record and identifier.startswith("ver-"):
                self._record_id = identifier
        if self._record:
            if tag == "span" and "forge-status" in (
                values.get("class") or ""
            ).split():
                self._status = True
            elif tag == "tr":
                self._row = []
            elif tag == "td" and self._row is not None:
                self._cell = []
        if tag == "a" and (href := values.get("href")):
            self.links.add(href)
        if tag == "img" and (src := values.get("src")):
            self.images.add(src)
        if tag == "pre":
            self._pre = []

    def handle_endtag(self, tag: str) -> None:
        if self._record:
            if tag == "span" and self._status:
                self._status = False
            elif tag == "td" and self._cell is not None and self._row is not None:
                self._row.append(_normalized(self._cell))
                self._cell = None
            elif tag == "tr" and self._row is not None:
                if self._row:
                    self._rows[tuple(self._row)] += 1
                self._row = None
            elif tag == "details":
                if self._record_id:
                    self.summaries[self._record_id] = _normalized(self._summary)
                    self.cases[self._record_id] = self._rows
                self._record = False
                self._record_id = None
        if tag == "pre" and self._pre is not None:
            self.code["".join(self._pre).rstrip("\n")] += 1
            self._pre = None
        if tag == "div" and self._depth:
            self._depth -= 1

    def handle_data(self, data: str) -> None:
        if self._pre is not None:
            self._pre.append(data)
        if self._status:
            self._summary.append(data)
        if self._cell is not None:
            self._cell.append(data)


def _normalized(parts: list[str]) -> str:
    return " ".join("".join(parts).split())


if __name__ == "__main__":
    main()
