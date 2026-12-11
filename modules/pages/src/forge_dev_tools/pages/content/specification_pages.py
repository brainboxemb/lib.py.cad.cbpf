"""Render family specifications and verification matrices from evidence data."""

import json
import re
from pathlib import Path
from typing import Any

from forge_dev_tools.modeling_render import (
    operation_anchor,
    operation_sections,
    render_reference,
)
from forge_dev_tools.pages.content.markdown import code_block, table_cell, write_page


def write_specification_pages(
    folder: Path,
    data: dict[str, Any],
    *,
    native: bool = False,
    compact_history: bool = False,
) -> None:
    """Present specifications and current API together, without claiming proof."""
    specs = data["specifications"]
    root = folder / "specifications"
    operations = {op["id"]: op for op in data["operations"]}
    geometry = {entry["concept"]: entry for entry in data.get("geometry_types", [])}
    family_links: dict[str, list[tuple[str, str]]] = {}
    category_titles = {
        category["id"]: category["title"]
        for op in operations.values()
        for category in op["categories"]
    }
    navigation: dict[str, dict[str, str]] = {"": {}}
    for family in specs["families"]:
        key = family["key"]
        if not re.fullmatch(r"[a-z0-9-]+(?:/[a-z0-9-]+)*", key):
            raise ValueError(f"Invalid specification family: {key}")
        parts = key.split("/")
        for depth, part in enumerate(parts):
            parent = "/".join(parts[:depth])
            child = "/".join(parts[: depth + 1])
            title = (
                family["title"]
                if depth == len(parts) - 1
                else category_titles.get(child, part.replace("-", " ").title())
            )
            navigation.setdefault(parent, {})[part] = title
        unknown = set(family["api"]) - operations.keys() - geometry.keys()
        if unknown:
            raise ValueError(f"Unknown normalized API IDs: {sorted(unknown)}")
        selected = [
            operations[api_id] for api_id in family["api"] if api_id in operations
        ]
        selected_geometry = [
            geometry[api_id] for api_id in family["api"] if api_id in geometry
        ]
        api_path = "../" * (len(parts) + 1) + "api/"
        clauses = family["specifications"]
        spec_ids = {clause["id"] for clause in clauses}
        backends = [
            item
            for item in specs["backends"]
            if spec_ids.intersection(item["realizes"])
        ]
        targets = spec_ids | set(family["api"]) | {item["id"] for item in backends}
        verifications = [
            item
            for item in specs["verifications"]
            if targets.intersection(item["verifies"])
        ]
        lines = _family_reading_view(
            data,
            family,
            selected,
            selected_geometry,
            clauses,
            backends,
            verifications,
            api_path,
            compact_history=compact_history,
        )
        for item in verifications:
            family_links.setdefault(item["id"], []).append((key, family["title"]))
        write_page(
            root / key / "index.md",
            family["title"],
            "\n".join(lines),
            exclude_sidebar=native,
            exclude_search=native,
        )
    for key, children in navigation.items():
        if native:
            # Current section routes belong to the native Hugo adapter.
            (root / key / "_index.md").unlink(missing_ok=True)
            continue
        title = (
            category_titles.get(key, key.rsplit("/", 1)[-1].title())
            if key
            else "Specifications"
        )
        lines = [
            "Functional, API and backend specifications with verification criteria.",
            "",
            *[f"- [{table_cell(name)}]({slug}/)" for slug, name in children.items()],
        ]
        if not key:
            lines.extend(["", "[Verification matrix](verification-matrix/)"])
        write_page(
            root / key / "_index.md",
            title,
            "\n".join(lines),
            exclude_sidebar=native,
            exclude_search=native,
        )
    if native:
        (root / "verification-matrix/index.md").unlink(missing_ok=True)
    else:
        _verification_matrix(root, data, family_links)


def _family_reading_view(
    data: dict[str, Any],
    family: dict[str, Any],
    selected: list[dict[str, Any]],
    selected_geometry: list[dict[str, Any]],
    clauses: list[dict[str, Any]],
    backends: list[dict[str, Any]],
    verifications: list[dict[str, Any]],
    api_path: str,
    *,
    compact_history: bool = False,
) -> list[str]:
    """Start with a modeling task; keep the controlled records one click away."""
    observed = data.get("verification")
    guide = family.get("guide", {})
    primary = next(
        (op for op in selected if op["id"] == guide.get("example_api")),
        selected[0] if selected else None,
    )
    overview = guide.get("overview")
    if overview is None and primary is not None:
        overview = primary.get("summary", primary["description"])
    lines = [table_cell(overview), ""] if overview else []
    if data.get("qualification"):
        lines.extend(
            [
                f"Snapshot **{table_cell(data['step'])}** · {table_cell(data['qualification'])}",
                "",
            ]
        )
    links = []
    if (
        guide.get("example_title")
        and guide.get("overview")
        and primary is not None
        and primary["id"] == guide.get("example_api")
        and primary["examples"]
    ):
        parent = "../" * (len(family["key"].split("/")) + 1)
        links.append(f"[Modeling Guide]({parent}modeling-guide/)")
    if selected or selected_geometry:
        links.append(f"[API reference]({api_path})")
    links.extend(
        [
            "[Expected behavior](#expected-behavior)",
            "[Verification evidence](#verification-evidence)",
        ]
    )
    lines.extend([" · ".join(links), ""])
    if primary is not None and primary["examples"]:
        example = primary["examples"][0]
        lines.extend(
            [
                f"## {table_cell(guide.get('example_title', example['name']))}",
                "",
            ]
        )
        if guide.get("example_intro"):
            lines.extend([table_cell(guide["example_intro"]), ""])
        code = code_block(example["code"], "python")
        diagram = _box_configuration_diagram(example)
        if diagram:
            lines.extend([diagram, "", code, "", "{{< /forge-size-example >}}", ""])
        else:
            lines.extend([code, ""])
        if guide.get("example_result"):
            lines.extend([table_cell(guide["example_result"]), ""])
        if example.get("artifacts"):
            lines.extend(
                [
                    " · ".join(
                        f"[{table_cell(label)}]({url})"
                        for label, url in example["artifacts"].items()
                    ),
                    "",
                ]
            )
        if variants := example.get("variant_previews"):
            args = " ".join(json.dumps(url) for url in variants)
            lines.extend(
                [
                    f"{{{{< forge-variant-previews {args} >}}}}",
                    "",
                ]
            )
        elif example.get("preview"):
            url = example["preview"]
            lines.extend([f"![Native model preview]({url})", ""])
    lines.extend(
        [
            "## Expected behavior",
            "",
            "| Behavior | What Forge must do |",
            "| --- | --- |",
        ]
    )
    for clause in clauses:
        title = _spec_title(clause)
        anchor = clause["id"].lower()
        label = f'{{{{< forge-anchor "{anchor}" {json.dumps(title, ensure_ascii=False)} >}}}}'
        lines.append(f"| {label} | {table_cell(clause['statement'])} |")
    lines.append("")
    if selected or selected_geometry:
        lines.extend(
            [
                '{{< forge-details "API definition — signatures, parameters and examples" >}}',
                "",
                f"[Standalone API Reference]({api_path})",
                "",
                (
                    _history_definition(data, selected, selected_geometry, api_path)
                    if compact_history
                    else render_reference(
                        {**data, "operations": selected},
                        geometry_path=api_path + "geometry/",
                        section_heading="API definition",
                        selected_geometry=selected_geometry,
                    )
                ),
                "",
                "{{< /forge-details >}}",
                "",
            ]
        )
    spec_ids = {item["id"] for item in clauses}
    if backends:
        lines.extend(
            [
                '{{< forge-details "Backend specification — how the contract is realized" >}}',
                "",
            ]
        )
        for item in backends:
            title = f"{table_cell(item['backend'])} · {_spec_title(item)}"
            anchor = item["id"].lower()
            # RenderString strips nested raw HTML when unsafe HTML is disabled.
            # A Markdown heading retains the exact fragment inside the disclosure.
            lines.extend(
                [
                    f"#### {title} {{#{anchor}}}",
                    "",
                    table_cell(item["statement"]),
                    "",
                    "Realizes: " + _spec_refs(item["realizes"], spec_ids),
                    "",
                ]
            )
        lines.extend(["{{< /forge-details >}}", ""])
    lines.extend(
        [
            "## Verification evidence",
            "",
            f"**{len(verifications)} verification obligations** · "
            f"{len(clauses)} functional specifications · "
            f"{len(backends)} backend specifications",
            "",
            f"Snapshot: **{table_cell(data['step'])}** · "
            f"Qualification: **{table_cell(data.get('qualification', 'unavailable'))}**",
            "",
            f"Qualified source: `{table_cell(data.get('source_sha', 'Unavailable'))}`",
            "",
            "Expand a check to see its acceptance criteria, test implementation "
            "and observed cases. A declared test is not evidence that it passed "
            "or that its assertions are sufficient.",
            "",
        ]
    )
    if data.get("verification_warning"):
        lines.extend([table_cell(data["verification_warning"]), ""])
    if observed is not None:
        if observed["exploratory"] or not observed["source_clean"]:
            lines.extend(
                ["**Diagnostic evidence only** (focused or dirty source).", ""]
            )
        if runtime := observed.get("runtime"):
            lines.extend([f"Native runtime: {table_cell(runtime['cli_version'])}.", ""])
    matrix_path = "../" * len(family["key"].split("/")) + "verification-matrix/"
    lines.extend([f"[Full verification matrix]({matrix_path})", ""])
    local_ids = spec_ids | {item["id"] for item in backends}
    for item in verifications:
        identifier = item["id"]
        title = _spec_title(item)
        outcome = _verification_summary(identifier, observed)
        state = _verification_state(outcome)
        owner = _owner_title(item["owner"])
        header = " ".join(
            json.dumps(value, ensure_ascii=False)
            for value in (identifier.lower(), title, owner, state, outcome)
        )
        lines.extend(
            [
                f"{{{{< forge-record {header} >}}}}",
                "",
                table_cell(item["method"]),
                "",
                "**Acceptance criteria**",
                "",
                *[f"- {table_cell(criterion)}" for criterion in item["criteria"]],
                "",
                f"Verification ID: `{identifier}`",
                "",
                "Verifies: " + _spec_refs(item["verifies"], local_ids),
                "",
                f"Owner: {table_cell(item['owner'])}",
                "",
                *_verification_cases(identifier, observed),
                "{{< /forge-record >}}",
                "",
            ]
        )
    if not verifications:
        lines.append("No verification specification available.")
    lines.extend(
        [
            '{{< forge-details "Controlled specification references" >}}',
            "",
            "| Identity | Contract | Refines / realizes |",
            "| --- | --- | --- |",
        ]
    )
    for item in [*clauses, *backends]:
        identifier = item["id"]
        refs = item.get("refines", item.get("realizes", []))
        lines.append(
            f"| [`{identifier}`](#{identifier.lower()}) | {_spec_title(item)} | "
            f"{_spec_refs(refs, local_ids) or '—'} |"
        )
    lines.extend(["", "{{< /forge-details >}}", ""])
    return lines


def _history_definition(
    data: dict[str, Any],
    selected: list[dict[str, Any]],
    selected_geometry: list[dict[str, Any]],
    api_path: str,
) -> str:
    """Retain old definition fragments and link to full same-step API details."""
    lines = [
        render_reference(
            {**data, "operations": []},
            include_geometry=False,
            section_heading="API definition",
        ),
        "",
    ]
    current = None
    for category, op in operation_sections(selected):
        if category != current:
            lines.extend([f"### {table_cell(category)}", ""])
            current = category
        anchor = operation_anchor(op["id"])
        target = op["categories"][-1]["id"]
        lines.extend(
            [
                f"#### {table_cell(op['name'])} {{#{anchor}}}",
                "",
                f"[Read operation details]({api_path}{target}/#{anchor})",
                "",
            ]
        )
    if selected_geometry:
        lines.extend(["### Geometry", ""])
        for entry in selected_geometry:
            name = entry["name"]
            slug = name.lower()
            anchor = f"geometry-{slug}"
            lines.extend(
                [
                    f"#### {name} {{#{anchor}}}",
                    "",
                    f"[Read type details]({api_path}geometry/{slug}/#{anchor})",
                    "",
                ]
            )
    return "\n".join(lines)


def _box_configuration_diagram(example: dict[str, Any]) -> str | None:
    """Draw only the bounded one-box, two-row size example from declared IR."""
    expected = example.get("expected", {})
    objects = expected.get("objects", [])
    config = expected.get("configuration", {})
    if len(objects) != 1 or len(config.get("columns", [])) != 1:
        return None
    geometry = objects[0].get("geometry", {})
    length = geometry.get("length")
    if geometry.get("type") != "box" or not isinstance(length, dict):
        return None
    if length.get("type") != "parameter" or length.get("unit") != "mm":
        return None
    if config["columns"] != ["parameter:" + str(length.get("name", ""))] or config.get(
        "drives"
    ):
        return None
    rows = config.get("rows", {})
    if not isinstance(rows, dict) or len(rows) != 2:
        return None
    if any(
        not re.fullmatch(r"[A-Za-z0-9 _-]+", name)
        or not isinstance(values, list)
        or len(values) != 1
        for name, values in rows.items()
    ):
        return None
    width, height = geometry.get("width"), geometry.get("height")
    lengths = [values[0] for values in rows.values()]
    dimensions = [*lengths, width, height]
    if any(
        type(value) not in (int, float) or not 0 < value < 1000000
        for value in dimensions
    ):
        return None
    scale = min(216 / max(lengths), 48 / width)
    args = []
    for (name, _), value in zip(rows.items(), lengths, strict=True):
        args.extend(
            [
                json.dumps(name),
                json.dumps(
                    f"{value:g} × {width:g} × {height:g} mm", ensure_ascii=False
                ),
                f"{value * scale:.3f}",
            ]
        )
    args.append(f"{width * scale:.3f}")
    return "{{< forge-size-example " + " ".join(args) + " >}}"


def _verification_matrix(
    root: Path,
    data: dict[str, Any],
    family_links: dict[str, list[tuple[str, str]]],
) -> None:
    """Summarize revision-bound declarations and observed outcomes."""
    verifications = data["specifications"]["verifications"]
    observed = data.get("verification")
    lines = [
        "# Verification matrix",
        "",
        f"Snapshot: **{table_cell(data['step'])}**",
        "",
        f"Qualified source: `{table_cell(data.get('source_sha', 'Unavailable'))}`",
        "",
        f"Qualification: **{table_cell(data.get('qualification', 'unavailable'))}**",
        "",
        "A declaration is not proof of completeness or assertion adequacy.",
        "Counts are concrete pytest cases, not unique logical tests or requirements.",
        "Cases linked to multiple verification IDs appear in multiple rows.",
        "",
    ]
    if data.get("verification_warning"):
        lines.extend([table_cell(data["verification_warning"]), ""])
    if observed is None:
        lines.extend(["No revision-bound test evidence available.", ""])
    elif observed["exploratory"] or not observed["source_clean"]:
        lines.extend(["**Diagnostic evidence only** (focused or dirty source).", ""])
    lines.extend(
        [
            "| Verification | Verifies | Family | Logical tests | Observed cases |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    tests = (observed or {}).get("tests", [])
    for verification in verifications:
        identifier = verification["id"]
        links = [
            f"[{table_cell(title)}](../{key}/#{identifier.lower()})"
            for key, title in family_links.get(identifier, [])
        ]
        linked = [test for test in tests if identifier in test["verifies"]]
        counts: dict[str, int] = {}
        for test in linked:
            if not test["cases"]:
                counts["not collected (logical test)"] = (
                    counts.get("not collected (logical test)", 0) + 1
                )
            for case in test["cases"]:
                status = case["status"]
                counts[status] = counts.get(status, 0) + 1
        status_text = ", ".join(
            f"{status}: {count}" for status, count in sorted(counts.items())
        )
        logical = str(len(linked)) if linked else "Unmapped"
        if observed is None:
            logical = "Unavailable"
        lines.append(
            f"| {table_cell(identifier)} | {table_cell(', '.join(verification['verifies']))} | "
            f"{', '.join(links) or '—'} | {logical} | "
            f"{table_cell(status_text) if status_text else '—'} |"
        )
    write_page(
        root / "verification-matrix/index.md", "Verification matrix", "\n".join(lines)
    )


def _spec_title(record: dict[str, Any]) -> str:
    """Prefer a source-authored title; older evidence keeps an ID-derived label."""
    if record.get("title"):
        return table_cell(record["title"])
    identifier = record["id"]
    parts = identifier.split("-")
    offset = 3 if identifier.startswith("BKS-") else 2
    words = parts[offset:] or parts[-1:]
    return table_cell(" ".join(words).capitalize())


def _spec_refs(identifiers: list[str], local: set[str]) -> str:
    return ", ".join(
        f"[`{item}`](#{item.lower()})" if item in local else f"`{table_cell(item)}`"
        for item in identifiers
    )


def _owner_title(owner: str) -> str:
    return {
        "unit.frontend": "Frontend unit",
        "unit.backend": "Backend unit",
        "unit.ir": "IR unit",
        "unit.shared": "Shared unit",
        "unit.legacy": "Legacy unit",
        "native.legacy": "Legacy native",
        "integration.source": "Source integration",
        "integration.forge": "Forge native",
        "integration.backend.solidcraft": "SolidCraft native",
    }.get(owner, table_cell(owner))


def _verification_summary(identifier: str, observed: dict[str, Any] | None) -> str:
    """Summarize observed cases only; a declared marker is not a pass."""
    if observed is None:
        return "Mapping unavailable"
    tests = [
        test for test in observed.get("tests", []) if identifier in test["verifies"]
    ]
    if not tests:
        return "Unmapped"
    counts: dict[str, int] = {}
    for test in tests:
        if not test["cases"]:
            counts["not collected"] = counts.get("not collected", 0) + 1
        for case in test["cases"]:
            status = case["status"]
            counts[status] = counts.get(status, 0) + 1
    return ", ".join(
        f"{count} {table_cell(status)}" for status, count in sorted(counts.items())
    )


def _verification_state(summary: str) -> str:
    """Style observed outcomes without converting partial or missing evidence to pass."""
    if re.fullmatch(r"[0-9]+ passed", summary):
        return "ok"
    if "failed" in summary or "error" in summary:
        return "failed"
    if summary in {"Mapping unavailable", "Unmapped"}:
        return "unknown"
    return "pending"


def _verification_cases(identifier: str, observed: dict[str, Any] | None) -> list[str]:
    """Describe only declared test links and the outcomes actually observed."""
    if observed is None:
        return ["Evidence: **Mapping unavailable**.", ""]
    tests = [
        test for test in observed.get("tests", []) if identifier in test["verifies"]
    ]
    if not tests:
        return ["Evidence: **Unmapped**.", ""]
    lines = []
    for test in tests:
        name = table_cell(test["id"])
        if test.get("source_link"):
            name = f"[{name}]({test['source_link']})"
        lines.extend([f"Test: **{name}**", ""])
        if not test["cases"]:
            lines.extend(["Declared; no collected cases in this run.", ""])
            continue
        lines.extend(["| Exact pytest case | Outcome |", "| --- | --- |"])
        for case in test["cases"]:
            status = table_cell(case["status"])
            if case.get("report_link"):
                status = f"[{status}]({case['report_link']})"
            lines.append(f"| {table_cell(case['nodeid'])} | {status} |")
        lines.append("")
    return lines
