"""Render normalized modeling contracts without source or YAML dependencies."""

import re
from typing import Any

API_REFERENCE_MARKER = '{{< forge-anchor "forge-api-reference-marker" "" >}}'


def render_reference(
    data: dict[str, Any],
    *,
    geometry_path: str | None = None,
    include_geometry: bool = True,
    section_heading: str | None = None,
    selected_geometry: list[dict[str, Any]] | None = None,
    example_links: dict[str, str] | None = None,
    reader: bool = False,
    detail_category: str | None = None,
) -> str:
    """Render the public CAD API from normalized contract data."""
    heading = "##" if section_heading else "#"
    lines = [
        f"{heading} {section_heading or 'Modeling API'}",
        "",
        *_provenance(data, reader=reader, compact=reader),
    ]
    if reader:
        lines.extend([API_REFERENCE_MARKER, ""])
    current = None
    for category, op in operation_sections(data["operations"], reader=reader):
        if category != current:
            title = _detail_section(category, detail_category) if reader else None
            section = title or _text(category)
            lines.extend([f"{heading}# {section}", ""])
            current = category
        label = operation_label(op) if reader else op["name"]
        lines.extend(
            [f"{heading}## {_text(label)} {{#{operation_anchor(op['id'])}}}", ""]
        )
        if reader:
            kind = operation_kind(op)
            if kind and op.get("summary"):
                lines.extend([f"**{kind}** — {_text(op['summary'])}", ""])
            else:
                if kind:
                    lines.extend([f"**{kind}**", ""])
                lines.extend(_paragraphs(op.get("summary", op["description"])))
        else:
            lines.extend([*_paragraphs(op["description"]), "", _code(op["syntax"]), ""])
        if op.get("usage"):
            lines.extend(["**Usage**", ""])
            for usage in op["usage"]:
                if (
                    not reader
                    or usage["description"].strip() != op.get("summary", "").strip()
                ):
                    lines.extend([_text(usage["description"]), ""])
                lines.extend([_code(usage["code"]), ""])
        if reader:
            lines.extend(["**Syntax**", "", _code(op["syntax"]), ""])
        lines.extend(
            [
                "| Parameter | Type | Unit | Default | Description |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for param in op["parameters"]:
            default = str(param["default"]) if "default" in param else "Required"
            description = param["description"] + " " + param.get("constraint", "")
            lines.append(
                "| "
                + " | ".join(
                    v
                    for v in (
                        _text(param["name"]),
                        _type_links(param["type"], data, geometry_path),
                        _text(param.get("unit", "—")),
                        _text(default),
                        _text(description),
                    )
                )
                + " |"
            )
        lines.extend(
            [
                "",
                f"**Returns:** {_text(op['returns'])}. {_text(op['return_description'])}",
                "",
            ]
        )
        if reader and op.get("summary"):
            lines.extend(
                ["**Behavior and limitations**", "", *_paragraphs(op["description"])]
            )
        if reader:
            lines.extend(['{{< forge-details "Complete examples" >}}', ""])
        else:
            lines.extend(["**Complete examples**", ""])
        for example in op["examples"]:
            lines.extend(
                [f"**{_text(example['name'])}**", "", _code(example["code"]), ""]
            )
            if not reader and (
                link := (example_links or {}).get(example.get("file", ""))
            ):
                lines.extend([link, ""])
        if reader:
            lines.extend(["{{< /forge-details >}}", ""])
            # Keep Hugo catalog shortcodes at page level, not inside a
            # disclosure rendered through Page.RenderString.
            for example in op["examples"]:
                if link := (example_links or {}).get(example.get("file", "")):
                    lines.extend([f"**{_text(example['name'])}:** {link}", ""])
            lines.extend(['{{< forge-details "Support and verification" >}}', ""])
        lines.extend(["**Support**", "", "| Layer | Status |", "| --- | --- |"])
        for name, status in op["support"].items():
            lines.append(f"| {_text(name)} | {_text(status)} |")
        lines.append("")
        for label, path in op["evidence"].items():
            lines.append(f"- [{_text(label.replace('_', ' ').title())}]({path})")
        lines.append("")
        if reader:
            lines.extend(["{{< /forge-details >}}", ""])
    geometry = (
        data.get("geometry_types", [])
        if selected_geometry is None
        else selected_geometry
    )
    if include_geometry and geometry:
        lines.extend([f"{heading}# Geometry", ""])
        for entry in geometry:
            lines.extend(_geometry_lines(entry, heading=heading + "##"))
    return "\n".join(lines)


def render_geometry(entry: dict[str, Any]) -> str:
    """Render a standalone geometric value-type reference."""
    return "\n".join(_geometry_lines(entry))


def render_cheatsheet(
    data: dict[str, Any],
    reference: str = "modeling.md",
    *,
    compact_destinations: dict[str, str] | None = None,
) -> str:
    """Render syntax rows; current Pages link to examples in the detailed API."""
    compact = compact_destinations is not None
    heading = "## Syntax {#modeling-cheatsheet}" if compact else "# Modeling cheatsheet"
    lines = [heading, "", *_provenance(data, reader=compact)]
    current = None
    if compact:
        lines.extend(['{{< forge-anchor "forge-api-cheatsheet-marker" "" >}}', ""])
    table_header = (
        ["| Operation | Kind | Syntax | Description |", "| --- | --- | --- | --- |"]
        if compact
        else ["| Operation | Syntax | Description |", "| --- | --- | --- |"]
    )
    for category, op in operation_sections(data["operations"], reader=compact):
        if category != current:
            lines.extend(["", f"## {_text(category)}", "", *table_header])
            current = category
        syntax = op["syntax"].replace("\n", " / ").replace("|", r"\|")
        if not re.fullmatch(r"[a-zA-Z0-9_.,=+&|/()* \\'\"-]+", syntax):
            raise ValueError(f"Invalid operation syntax: {op['id']}")
        target = (
            compact_destinations[op["id"]]
            if compact_destinations is not None
            else f"#{operation_anchor(op['id'])}"
        )
        label = operation_label(op) if compact else op["name"]
        kind = f"{operation_kind(op) or 'Operation'} | " if compact else ""
        lines.append(
            f"| [{_text(label)}]({reference}{target}) | {kind}"
            f"`{syntax}` | {_text(op.get('summary', op['description']))} |"
        )
    if data.get("geometry_types"):
        lines.extend(["", "## Geometry", "", "| Type | Usage |", "| --- | --- |"])
        for entry in data["geometry_types"]:
            name = entry["name"]
            anchor = f"geometry-{name.lower()}"
            target = (
                compact_destinations[anchor]
                if compact_destinations is not None
                else f"#{anchor}"
            )
            link = f"{reference}{target}"
            syntax = entry.get("constructor", name)
            if entry.get("values"):
                syntax = f"{name}.{entry['values'][0]['name']}"
            lines.append(f"| [{name}]({link}) | `{syntax}` |")
    lines.extend(["", "## Examples", ""])
    if compact_destinations is not None:
        lines.append(
            "Open an operation in the API Reference for its complete examples."
        )
        return "\n".join(lines)
    for op in data["operations"]:
        if op.get("usage"):
            usage = op["usage"][0]
            lines.extend([f"**{_text(op['name'])}**", "", _code(usage["code"]), ""])
        else:
            example = op["examples"][0]
            lines.extend(
                [f"**{_text(example['name'])}**", "", _code(example["code"]), ""]
            )
    return "\n".join(lines)


def operation_label(op: dict[str, Any]) -> str:
    """Identify methods and properties by their documented implementation owner."""
    if op.get("form") not in {"method", "property"}:
        return op["name"]
    owners = dict.fromkeys(
        item["symbol"].split(".")[-2]
        for item in op.get("implementation", [])
        if "." in item["symbol"]
    )
    if not owners:
        return op["name"]
    return " / ".join(f"{owner}.{op['name']}" for owner in owners)


def operation_kind(op: dict[str, Any]) -> str:
    """Describe the public calling form or an explicit reader role."""
    if isinstance(kind := op.get("reader_kind"), str):
        return kind
    form = op.get("form")
    if not isinstance(form, str):
        return ""
    return {
        "constructor": "Constructor",
        "function": "Function",
        "method": "Method",
        "property": "Property",
        "binary": "Operator",
        "decorator": "Decorator",
    }.get(form, "")


def operation_sections(
    operations: list[dict[str, Any]], *, reader: bool = False
) -> list[tuple[str, dict[str, Any]]]:
    """Separate standalone calls and receiver operations in mixed reader categories."""
    entries = [
        (" / ".join(c["title"] for c in op["categories"]), op) for op in operations
    ]
    if not reader:
        return entries
    categories: dict[str, list[dict[str, Any]]] = {}
    for category, op in entries:
        categories.setdefault(category, []).append(op)
    result: list[tuple[str, dict[str, Any]]] = []
    standalone_forms = {"constructor", "function", "decorator"}
    for category, members in categories.items():
        standalone = [op for op in members if op.get("form") in standalone_forms]
        methods = [op for op in members if op.get("form") not in standalone_forms]
        if standalone and methods:
            result.extend((f"{category} — Standalone calls", op) for op in standalone)
            result.extend((f"{category} — Methods and operators", op) for op in methods)
        else:
            result.extend((category, op) for op in members)
    return result


def operation_anchor(value: str) -> str:
    """Return a safe stable heading identifier for an operation."""
    if not re.fullmatch(r"[a-z][a-z0-9_-]*(\.[a-z][a-z0-9_-]*)+", value):
        raise ValueError(f"Invalid operation ID: {value}")
    return value.replace(".", "-")


def _detail_section(category: str, detail_category: str | None) -> str | None:
    """Shorten local section labels while retaining existing Hugo fragments."""
    if detail_category is None:
        return None
    if category == detail_category:
        label = "Operations"
    elif category.startswith(f"{detail_category} — "):
        label = category.removeprefix(f"{detail_category} — ")
    elif category.startswith(f"{detail_category} / "):
        label = category.removeprefix(f"{detail_category} / ")
    else:
        return None
    # Current category names are ASCII; Goldmark's GitHub heading IDs
    # remove punctuation but preserve spaces as individual hyphens.
    anchor = re.sub(r"[^a-z0-9_ -]", "", category.lower()).replace(" ", "-")
    return f"{_text(label)} {{#{anchor}}}"


def _geometry_lines(entry: dict[str, Any], *, heading: str = "###") -> list[str]:
    name = entry["name"]
    kind = "Enum" if entry["value_type"] == "enum" else "Value object"
    lines = [
        f"{heading} {name} {{#geometry-{name.lower()}}}",
        "",
        f"**Type:** {kind}",
        "",
        *_paragraphs(entry["description"]),
    ]
    if "constructor" in entry:
        lines.extend([_code(entry["constructor"]), ""])
    if entry.get("values"):
        if any("description" in value for value in entry["values"]):
            lines.extend(["| Member | Value | Meaning |", "| --- | --- | --- |"])
            for value in entry["values"]:
                meaning = value.get("description", "")
                if value.get("alias_of"):
                    meaning += f" Alias of {name}.{value['alias_of']}."
                lines.append(
                    f"| `{name}.{value['name']}` | {_text(str(value['value']))} | "
                    f"{_text(meaning)} |"
                )
        else:
            lines.extend(["| Member | Value |", "| --- | --- |"])
            for value in entry["values"]:
                lines.append(f"| `{name}.{value['name']}` | {_text(value['value'])} |")
        lines.append("")
    if entry.get("fields"):
        lines.extend(["| Field | Type |", "| --- | --- |"])
        for field in entry["fields"]:
            lines.append(f"| `{field['name']}` | {_text(field['type'])} |")
        lines.append("")
    for member in entry["members"]:
        if not member["name"].startswith("_"):
            lines.extend(
                [
                    _code(f"{name}.{member['signature']}"),
                    "",
                    *_paragraphs(member["description"]),
                ]
            )
    for usage in entry["usage"]:
        lines.extend([_text(usage["description"]), "", _code(usage["code"]), ""])
    return lines


def _type_links(value: str, data: dict[str, Any], geometry_path: str | None) -> str:
    names = {entry["name"] for entry in data.get("geometry_types", [])}
    parts = re.split(r"([A-Za-z_][A-Za-z0-9_]*)", value)
    for index, part in enumerate(parts):
        if part in names:
            slug = part.lower()
            target = (
                f"{geometry_path}#geometry-{slug}"
                if geometry_path is not None
                else f"#geometry-{slug}"
            )
            parts[index] = f"[{part}]({target})"
        else:
            parts[index] = _text(part)
    return "".join(parts)


def _provenance(
    data: dict[str, Any], *, reader: bool = False, compact: bool = False
) -> list[str]:
    if compact:
        status = f"Step: **{_text(data['step'])}**"
        if "qualification" in data:
            status += f" · Qualification: **{_text(data['qualification'])}**"
        lines = [status, ""]
        if "source_sha" in data:
            lines.extend([f"Source revision: `{_text(data['source_sha'])}`", ""])
        return lines
    step_label = "Step" if reader else "Snapshot"
    source_label = "Source revision" if reader else "Qualified source"
    lines = [f"{step_label}: **{_text(data['step'])}**", ""]
    if "source_sha" in data:
        lines.extend([f"{source_label}: `{_text(data['source_sha'])}`", ""])
    if "qualification" in data:
        lines.extend([f"Qualification: **{_text(data['qualification'])}**", ""])
    return lines


def _paragraphs(value: str) -> list[str]:
    return [
        line
        for paragraph in re.split(r"\n\s*\n", value.strip())
        for line in (_text(paragraph), "")
    ]


def _text(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("|", "&#124;")
        .replace("{", "&#123;")
        .replace("}", "&#125;")
        .replace("`", "&#96;")
        .replace("[", "&#91;")
        .replace("]", "&#93;")
        .replace("\n", " ")
    )


def _code(value: str) -> str:
    value = value.replace("{{", "{\u200b{")
    fence = "`" * max(
        3, max((len(run) for run in re.findall(r"`+", value)), default=0) + 1
    )
    return f"{fence}python\n{value.rstrip()}\n{fence}"
