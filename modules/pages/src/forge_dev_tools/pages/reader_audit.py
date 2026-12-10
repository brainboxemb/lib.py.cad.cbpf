"""Verify current reader routes against canonical normalized evidence."""

import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from forge_dev_tools.pages.link_audit import audit as audit_links
from forge_dev_tools.pages.content.site_data import reader_api_category


def audit_readers(
    data: Path, public: Path, base_path: str | None = None, *, lane: str | None = None
) -> None:
    """Compare rendered matrix and guide with the same revision's data."""
    search: set[str] = set()
    if base_path is not None:
        for index in public.glob("*search-data*.json"):
            search.update(
                urlsplit(key).path
                for key in json.loads(index.read_text(encoding="utf-8"))
            )
    routes = (
        (
            ("main", ""),
            ("dev", "dev/"),
            ("candidate", "candidate-specification-preview/"),
        )
        if lane is None
        else ((lane, ""),)
    )
    for lane, prefix in routes:
        source = data / "forge/modeling" / f"{lane}.json"
        if not source.is_file():
            continue
        payload = json.loads(source.read_text(encoding="utf-8"))
        root = public / prefix
        audit_reference(root, payload)
        matrix_path = root / "specifications/verification-matrix/index.html"
        matrix = _read(matrix_path)
        text = matrix_path.read_text(encoding="utf-8")
        if matrix.h1_count != 1:
            raise ValueError(f"Expected one matrix heading: {lane}")
        if "verification-matrix" not in matrix.ids:
            raise ValueError(f"Missing matrix compatibility anchor: {lane}")
        for value in (payload["step"], payload.get("source_sha", "Unavailable")):
            if value not in text:
                raise ValueError(f"Missing matrix provenance: {lane}")
        if lane == "candidate" and "Source revision:" not in text:
            raise ValueError("Candidate matrix must not claim qualified source")
        if matrix.rows != expected_matrix(payload):
            raise ValueError(f"Verification matrix rows differ: {lane}")
        audit_examples(
            root,
            payload,
            base_path=base_path + prefix if base_path is not None else None,
        )
        if base_path is not None and expected_examples(payload):
            for route in ("examples", "workspace"):
                errors = audit_links(public, prefix + route, base_path)
                if errors:
                    raise ValueError("\n".join(errors))
        cards = expected_guide(payload)
        guide = root / "modeling-guide/index.html"
        if cards:
            rendered = _read(guide)
            if rendered.h1_count != 1:
                raise ValueError(f"Expected one Modeling Guide heading: {lane}")
            if rendered.cards != cards:
                raise ValueError(f"Modeling Guide cards differ: {lane}")
        elif guide.exists():
            raise ValueError(f"Unexpected Modeling Guide: {lane}")
        if base_path is not None:
            indexed = base_path + prefix + "modeling-guide/" in search
            if indexed != (bool(cards) and lane != "candidate"):
                raise ValueError(f"Modeling Guide search differs: {lane}")
        print(
            f"Native reader audit {lane}: {len(matrix.rows)} verification rows, "
            f"{len(cards)} guide cards"
        )


def audit_reference(public: Path, data: dict[str, Any]) -> None:
    """Prove that old fragments and direct detail links survive compact rendering."""
    root = _read(public / "api/index.html")
    cheat = _read(public / "cheatsheet/index.html")
    if root.h1_count != 1 or cheat.h1_count != 1:
        raise ValueError("Expected one heading on API Reference and Cheatsheet")
    if root.pre_count or cheat.pre_count:
        raise ValueError("Detailed code blocks duplicated on the compact reference")
    expected = []
    for op in data["operations"]:
        identifier = op["id"]
        category = reader_api_category(identifier) or op["categories"][-1]["id"]
        if identifier == "primitives2d.move":
            category = "transformations"
        expected.append((category, identifier.replace(".", "-")))
    for entry in data.get("geometry_types", []):
        slug = entry["name"].lower()
        expected.append((f"geometry/{slug}", f"geometry-{slug}"))
    pages: dict[str, _Reader] = {}
    for category, anchor in expected:
        target = f"{category}/#{anchor}"
        if anchor not in root.ids or target not in root.links:
            raise ValueError(f"Missing API root compatibility link: {target}")
        if f"../api/{target}" not in cheat.links:
            raise ValueError(f"Missing direct Cheatsheet link: {target}")
        if category not in pages:
            pages[category] = _read(public / "api" / category / "index.html")
        detail = pages[category]
        if anchor not in detail.ids or detail.h1_count != 1:
            raise ValueError(f"Missing detailed API anchor or single heading: {target}")
    legacy_pages: dict[str, _Reader] = {}
    for op in data["operations"]:
        category = reader_api_category(op["id"])
        if category is None:
            continue
        origin = op["categories"][-1]["id"]
        anchor = op["id"].replace(".", "-")
        if origin not in legacy_pages:
            legacy_pages[origin] = _read(public / "api" / origin / "index.html")
        legacy = legacy_pages[origin]
        if anchor not in legacy.ids or f"../{category}/#{anchor}" not in legacy.links:
            raise ValueError(f"Missing legacy {origin} link: {anchor}")
    if "modeling-api" not in root.ids or not {
        "modeling-cheatsheet",
        "examples",
    }.issubset(cheat.ids):
        raise ValueError("Missing reference compatibility section")
    print(
        f"Compact API audit: {len(expected)} destinations, "
        f"{len(pages)} detailed pages; all compatibility anchors retained"
    )


def audit_test_readers(public: Path, base_path: str) -> None:
    """Check the rendered shared candidate, including its reader entry points."""
    landing = _read(public / "index.html")
    candidates = sorted(public.glob("steps/step[0-9][0-9][0-9][0-9]/api/index.html"))
    if not candidates:
        if landing.cards:
            raise ValueError("TEST advertises unavailable candidate documentation")
        return
    latest = candidates[-1].parent.parent.relative_to(public).as_posix()
    if [(href, title) for href, title, _ in landing.cards[:2]] != [
        (f"{latest}/api/", "API Reference →"),
        (f"{latest}/cheatsheet/", "Cheatsheet →"),
    ]:
        raise ValueError("Missing TEST candidate reader navigation")
    for href, _, _ in landing.cards:
        if (
            not href.startswith(latest + "/")
            or not (public / href / "index.html").is_file()
        ):
            raise ValueError(f"Invalid TEST reader destination: {href}")
    for api in candidates:
        step = api.parent.parent
        for relative, anchor in (
            ("api/index.html", "modeling-api"),
            ("cheatsheet/index.html", "modeling-cheatsheet"),
        ):
            reader = _read(step / relative)
            if reader.h1_count != 1 or reader.pre_count or anchor not in reader.ids:
                raise ValueError(f"Expected compact TEST reader: {step / relative}")
        for page in api.parent.rglob("index.html"):
            if _read(page).h1_count != 1:
                raise ValueError(f"Expected one TEST API page heading: {page}")
        for route in ("api", "cheatsheet"):
            errors = audit_links(
                public, (step / route).relative_to(public).as_posix(), base_path
            )
            if errors:
                raise ValueError("\n".join(errors))


def audit_navigation(public: Path, base_path: str, lane: str) -> None:
    """Check direct menu destinations and the actual document hierarchy."""
    destinations = (
        ("api/", "API Reference"),
        ("cheatsheet/", "Cheatsheet"),
    )
    pages = [public / route / "index.html" for route, _ in destinations]
    if not any(page.is_file() for page in pages):
        return  # A lane without a qualified modeling reference.
    if not all(page.is_file() for page in pages):
        raise ValueError("Missing API Reference or Cheatsheet")
    landing = _read(public / "index.html")
    if [(href, title) for href, title, _ in landing.cards[:2]] != [
        (route, title + " →") for route, title in destinations
    ]:
        raise ValueError("API Reference and Cheatsheet must be the first landing cards")
    expected = {(base_path + route, title) for route, title in destinations}
    root_title = "Stable" if lane == "main" else "Development"
    root = [(base_path, root_title)]
    trails = (
        ("api/", root, "API Reference"),
        ("cheatsheet/", root, "Cheatsheet"),
        (
            "api/primitives3d/",
            root + [(base_path + "api/", "API Reference")],
            "Primitives 3D",
        ),
        (
            "specifications/primitives3d/box/",
            root
            + [
                (base_path + "specifications/", "Specifications"),
                (base_path + "specifications/primitives3d/", "Primitives 3D"),
            ],
            "Box",
        ),
    )
    readers = [(public / "index.html", landing)]
    for route, ancestors, current in trails:
        path = public / route / "index.html"
        if not path.is_file():
            continue
        reader = _read(path)
        readers.append((path, reader))
        if reader.breadcrumb_links != ancestors or reader.breadcrumb_current != current:
            raise ValueError(f"Incorrect breadcrumb hierarchy: {path}")
    for path, reader in readers:
        actual = {(urlsplit(href).path, title) for href, title in reader.navbar_links}
        if not expected.issubset(actual):
            raise ValueError(f"Missing direct reference navigation: {path}")


def expected_matrix(
    data: dict[str, Any],
) -> list[tuple[str, tuple[str, ...], tuple[str, ...]]]:
    """Derive exact counts and family/example links independently of Hugo."""
    specs = data["specifications"]
    families: list[tuple[dict[str, Any], set[str]]] = []
    for family in specs["families"]:
        clauses = {record["id"] for record in family["specifications"]}
        targets = clauses | set(family["api"])
        targets.update(
            item["id"]
            for item in specs["backends"]
            if clauses.intersection(item["realizes"])
        )
        families.append((family, targets))
    observed = data.get("verification")
    examples = expected_examples(data)
    rows: list[tuple[str, tuple[str, ...], tuple[str, ...]]] = []
    for record in specs["verifications"]:
        identifier = record["id"]
        linked = [
            test
            for test in (observed or {}).get("tests", [])
            if identifier in test["verifies"]
        ]
        counts: Counter[str] = Counter()
        for test in linked:
            if not test["cases"]:
                counts["not collected (logical test)"] += 1
            counts.update(case["status"] for case in test["cases"])
        names, links = [], []
        for family, targets in families:
            if targets.intersection(record["verifies"]):
                names.append(family["title"])
                links.append(f"../{family['key']}/#{identifier.lower()}")
        logical = (
            "Unavailable"
            if observed is None
            else str(len(linked))
            if linked
            else "Unmapped"
        )
        cells: tuple[str, ...] = (
            identifier,
            ", ".join(record["verifies"]),
            ", ".join(names) or "—",
            logical,
            ", ".join(f"{key}: {value}" for key, value in sorted(counts.items()))
            or "—",
        )
        example_links = [
            (slug, name)
            for slug, (name, verifications) in sorted(examples.items())
            if identifier in verifications
        ]
        cells += (", ".join(name for _, name in example_links) or "—",)
        links.extend(f"../../examples/{slug}/" for slug, _ in example_links)
        rows.append((identifier, cells, tuple(links)))
    return rows


def expected_examples(data: dict[str, Any]) -> dict[str, tuple[str, set[str]]]:
    """Independently join observed tests using the exact published artifact URL."""
    by_link: dict[str, set[str]] = {}
    observed = data.get("verification") or {}
    execution_sha = data.get("execution_source_sha") or data.get("source_sha")
    if observed.get("source_sha") == execution_sha:
        for test in observed.get("tests", []):
            for case in test.get("cases", []):
                for artifact in case.get("artifacts", []):
                    if link := artifact.get("link"):
                        by_link.setdefault(link, set()).update(test["verifies"])

    examples: dict[str, tuple[str, set[str]]] = {}
    for operation in data["operations"]:
        for example in operation.get("examples", []):
            if not (file := example.get("file")):
                continue
            slug = _example_slug(file)
            _, ids = examples.setdefault(slug, (example["name"], set()))
            for link in example.get("artifacts", {}).values():
                ids.update(by_link.get(link, set()))
    return examples


def expected_related_records(data: dict[str, Any], verifications: set[str]) -> set[str]:
    """Independently derive only formally linked record anchors."""
    specifications = data["specifications"]
    targets = {
        target
        for record in specifications["verifications"]
        if record["id"] in verifications
        for target in record["verifies"]
    }
    records = set(verifications)
    for backend in specifications["backends"]:
        if backend["id"] in targets:
            records.add(backend["id"])
            targets.update(backend["realizes"])
    for family in specifications["families"]:
        for specification in family["specifications"]:
            if specification["id"] in targets:
                records.add(specification["id"])
                records.update(specification.get("refines", []))
    return {"example-" + record.lower() for record in records}


def audit_examples(
    public: Path, data: dict[str, Any], *, base_path: str | None = None
) -> None:
    """Check all canonical examples and workspace entry points in rendered HTML."""
    examples = expected_examples(data)
    if not examples:
        return
    for route in ("examples", "workspace"):
        index = _read(public / route / "index.html")
        if index.example_ids != set(examples):
            raise ValueError(f"Incorrect example inventory: {route}")
        for slug, (_, verifications) in examples.items():
            detail = _read(public / route / slug / "index.html")
            if detail.example_verifications != verifications:
                raise ValueError(f"Incorrect example evidence: {route}/{slug}")
            related = {
                record
                for record in detail.workspace_records
                if not record.startswith("example-api-")
            }
            if related != expected_related_records(data, verifications):
                raise ValueError(f"Incorrect related records: {route}/{slug}")
            if not detail.workspace_record_links <= detail.workspace_records:
                raise ValueError(f"Broken related record link: {route}/{slug}")
            if route == "workspace":
                if detail.workspace_panes != 2:
                    raise ValueError(f"Missing workspace panes: {slug}")
                target = f"../../examples/{slug}/"
            else:
                if detail.workspace_panes:
                    raise ValueError(f"Workspace layout leaked into Examples: {slug}")
                target = f"../../workspace/{slug}/"
            if target not in detail.links:
                raise ValueError(f"Missing alternate reading route: {route}/{slug}")
    mapped = sum(bool(ids) for _, ids in examples.values())
    print(
        f"Native examples audit: {len(examples)} examples, "
        f"{mapped} with exact VER links"
    )
    if base_path is None:
        return
    pages: dict[str, _Reader] = {}
    for operation in data["operations"]:
        category = (
            reader_api_category(operation["id"]) or operation["categories"][-1]["id"]
        )
        if operation["id"] == "primitives2d.move":
            category = "transformations"
        for example in operation.get("examples", []):
            if not (file := example.get("file")):
                continue
            if category not in pages:
                pages[category] = _read(public / "api" / category / "index.html")
            slug = _example_slug(file)
            for route in ("examples", "workspace"):
                if f"{base_path}{route}/{slug}/" not in pages[category].links:
                    raise ValueError(f"Missing API example link: {category}/{slug}")


def _example_slug(file: str) -> str:
    """Derive a stable route independently from the canonical file path."""
    if file == "examples/model.py":
        return "root-model"
    return (
        file.removeprefix("examples/")
        .removesuffix("/model.py")
        .replace("/", "-")
        .replace("_", "-")
    )


def expected_guide(data: dict[str, Any]) -> list[tuple[str, str, str]]:
    """Select exactly the authored runnable walkthroughs in family order."""
    operations = {op["id"]: op for op in data["operations"]}
    cards = []
    for family in data["specifications"]["families"]:
        guide = family.get("guide", {})
        primary = operations.get(guide.get("example_api"), {})
        if (
            primary.get("examples")
            and guide.get("example_title")
            and guide.get("overview")
        ):
            cards.append(
                (
                    f"../specifications/{family['key']}/",
                    guide["example_title"] + " →",
                    " ".join(guide["overview"].split()),
                )
            )
    return cards


def _read(path: Path) -> "_Reader":
    reader = _Reader()
    reader.feed(path.read_text(encoding="utf-8"))
    reader.close()
    return reader


class _Reader(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.h1_count = 0
        self.pre_count = 0
        self.example_ids: set[str] = set()
        self.example_verifications: set[str] = set()
        self.workspace_panes = 0
        self.workspace_records: set[str] = set()
        self.workspace_record_links: set[str] = set()
        self.links: set[str] = set()
        self.rows: list[tuple[str, tuple[str, ...], tuple[str, ...]]] = []
        self.cards: list[tuple[str, str, str]] = []
        self.navbar_links: list[tuple[str, str]] = []
        self.breadcrumb_links: list[tuple[str, str]] = []
        self.breadcrumb_current: str | None = None
        self._navbar_seen = False
        self._active_links: list[tuple[str, str]] | None = None
        self._nav_href: str | None = None
        self._nav_parts: list[str] = []
        self._current_crumb = False
        self._row: str | None = None
        self._cells: list[str] = []
        self._links: list[str] = []
        self._cell: list[str] | None = None
        self._card: str | None = None
        self._parts: list[str] = []
        self._span: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if example_id := values.get("data-example-id"):
            if example_id in self.example_ids:
                raise ValueError(f"Duplicate example card: {example_id}")
            self.example_ids.add(example_id)
        if verification := values.get("data-example-verification"):
            if verification in self.example_verifications:
                raise ValueError(f"Duplicate verification record: {verification}")
            self.example_verifications.add(verification)
        if "data-workspace-record" in values:
            record_id = values.get("id")
            if not record_id or record_id in self.workspace_records:
                raise ValueError(
                    f"Missing or duplicate workspace record ID: {record_id}"
                )
            self.workspace_records.add(record_id)
        if "data-forge-record-link" in values:
            fragment = values.get("href") or ""
            if not fragment.startswith("#"):
                raise ValueError(f"Invalid related record fragment: {fragment}")
            self.workspace_record_links.add(fragment[1:])
        if "forge-workspace-pane" in (values.get("class") or "").split():
            self.workspace_panes += 1
        if tag == "nav":
            if not self._navbar_seen:
                self._navbar_seen = True
                self._active_links = self.navbar_links
            elif values.get("aria-label") == "Breadcrumb":
                self._active_links = self.breadcrumb_links
        if self._active_links is not None and tag == "a":
            self._nav_href = values.get("href")
            self._nav_parts = []
        if (
            self._active_links is self.breadcrumb_links
            and tag == "li"
            and values.get("aria-current") == "page"
        ):
            self._current_crumb = True
            self._nav_parts = []
        if tag == "h1":
            self.h1_count += 1
        if tag == "pre":
            self.pre_count += 1
        if tag == "a" and (href := values.get("href")):
            self.links.add(href)
        if identifier := values.get("id"):
            self.ids.add(identifier)
        if tag == "tr" and (identifier := values.get("data-verification-id")):
            self._row = identifier
            self._cells = []
            self._links = []
        if self._row is not None:
            if tag == "td":
                self._cell = []
            elif tag == "a" and (href := values.get("href")):
                self._links.append(href)
        if tag == "a" and "forge-route" in (values.get("class") or "").split():
            self._card = values.get("href")
            self._parts = []
        if self._card is not None and tag == "span":
            self._span = []

    def handle_endtag(self, tag: str) -> None:
        if self._active_links is not None and tag == "a" and self._nav_href is not None:
            self._active_links.append((self._nav_href, _text(self._nav_parts)))
            self._nav_href = None
        if self._current_crumb and tag == "li":
            self.breadcrumb_current = _text(self._nav_parts)
            self._current_crumb = False
        if tag == "nav":
            self._active_links = None
        if self._row is not None:
            if tag == "td" and self._cell is not None:
                self._cells.append(_text(self._cell))
                self._cell = None
            elif tag == "tr":
                self.rows.append((self._row, tuple(self._cells), tuple(self._links)))
                self._row = None
        if self._card is not None:
            if tag == "span" and self._span is not None:
                self._parts.append(_text(self._span))
                self._span = None
            elif tag == "a":
                if len(self._parts) != 2:
                    raise ValueError("Invalid Modeling Guide card")
                self.cards.append((self._card, self._parts[0], self._parts[1]))
                self._card = None

    def handle_data(self, data: str) -> None:
        if self._nav_href is not None or self._current_crumb:
            self._nav_parts.append(data)
        if self._cell is not None:
            self._cell.append(data)
        if self._span is not None:
            self._span.append(data)


def _text(parts: list[str]) -> str:
    return " ".join("".join(parts).split())
