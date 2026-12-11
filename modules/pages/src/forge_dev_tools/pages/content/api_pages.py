"""Render API reference, guide and reader navigation from normalized data."""

import json
from pathlib import Path
from typing import Any

from forge_dev_tools.modeling_render import (
    API_REFERENCE_MARKER,
    operation_anchor,
    operation_kind,
    operation_label,
    operation_sections,
    render_cheatsheet,
    render_geometry,
    render_reference,
)
from forge_dev_tools.pages.content.markdown import table_cell, write_page
from forge_dev_tools.pages.content.site_data import reader_api_category
from forge_dev_tools.pages.content.specification_pages import write_specification_pages


def write_modeling_pages(
    folder: Path,
    data: dict[str, Any],
    *,
    native_specifications: bool = False,
    compact_reference: bool = False,
    compact_history_index: bool = False,
    example_lane: str | None = None,
) -> bool:
    """Write API and guide pages, and report whether walkthroughs exist."""
    if compact_reference and compact_history_index:
        raise ValueError("Current and historical API index modes are exclusive")
    data = _modeling_presentation(data)
    walkthroughs = False
    if data.get("specifications"):
        write_specification_pages(
            folder,
            data,
            native=native_specifications,
            compact_history=compact_history_index,
        )
        walkthroughs = _modeling_guide(folder, data, native=native_specifications)
    legacy_links: dict[str, list[str]] = {}
    legacy_titles: dict[str, str] = {}
    if compact_reference:
        # Capture the original routes before applying reader-only categories.
        for op in data["operations"]:
            if reader_category := reader_api_category(op["id"]):
                source = op["categories"][-1]
                origin = source["id"]
                legacy_titles[origin] = (
                    "Component" if origin == "components" else source["title"]
                )
                anchor = operation_anchor(op["id"])
                marker = f'{{{{< forge-anchor "{anchor}" "" >}}}}'
                target = f"../{reader_category}/#{anchor}"
                label = table_cell(operation_label(op))
                legacy_links.setdefault(origin, []).append(
                    f"- {marker} [{label}]({target})"
                )
        data = _reader_category_presentation(data)
    example_links = {}
    if example_lane is not None and data.get("specifications"):
        for operation in data["operations"]:
            for example in operation["examples"]:
                if filename := example.get("file"):
                    args = " ".join(
                        json.dumps(value) for value in (example_lane, filename)
                    )
                    example_links[filename] = f"{{{{< forge-example-link {args} >}}}}"
    categories: dict[str, list[dict[str, Any]]] = {}
    titles = {}
    for op in data["operations"]:
        operation_anchor(op["id"])
        parts = op.get("presentation_id", op["id"]).split(".")[:-1]
        for depth, category in enumerate(op["categories"], start=1):
            key = "/".join(parts[:depth])
            if key != category["id"]:
                raise ValueError(f"Invalid category path: {key}")
            categories.setdefault(key, []).append(op)
            titles[key] = category["title"]
    links = [
        f"- [{table_cell(titles[key])}]({key}/)" for key in categories if "/" not in key
    ]
    overviews = _shape_overviews(data)
    for slug, (title, body) in overviews.items():
        if slug not in categories:
            if compact_reference:
                body = f"{API_REFERENCE_MARKER}\n\n{body}"
            write_page(folder / "api" / slug / "_index.md", title, body)
    links = [
        f"- [{title}]({slug}/)"
        for slug, (title, _) in overviews.items()
        if slug not in categories
    ] + links
    geometry = data.get("geometry_types", [])
    section_heading = "Reference {#modeling-api}" if compact_reference else None
    if geometry:
        links.append("- [Geometry](geometry/)")
        for entry in geometry:
            name = entry["name"]
            slug = name.lower()
            if not slug.isidentifier():
                raise ValueError(f"Invalid geometry type: {name}")
            body = render_geometry(entry)
            if compact_reference:
                body = f"{API_REFERENCE_MARKER}\n\n{body}"
            write_page(
                folder / "api" / "geometry" / slug / "index.md",
                name,
                body,
                page_type="docs" if compact_reference else None,
            )
        write_page(
            folder / "api/geometry/_index.md",
            "Geometry",
            (
                _history_geometry_index(data)
                if compact_history_index
                else render_reference(
                    {**data, "operations": []},
                    section_heading=section_heading,
                    reader=compact_reference,
                )
            ),
        )
    destinations = None
    if compact_reference:
        destinations = {
            op["id"]: (f"{op['categories'][-1]['id']}/#{operation_anchor(op['id'])}")
            for op in data["operations"]
        }
        destinations.update(
            {
                f"geometry-{entry['name'].lower()}": (
                    f"geometry/{entry['name'].lower()}/#geometry-{entry['name'].lower()}"
                )
                for entry in geometry
            }
        )
        reference = _compact_api_index(data, destinations)
    elif compact_history_index:
        reference = _history_api_index(data)
    else:
        reference = render_reference(data, geometry_path="geometry/")
    navigation = "\n".join(["## Categories", "", *links, ""])
    if compact_reference:
        reader_routes = {key: titles[key] for key in categories if "/" not in key}
        reader_routes.update({slug: title for slug, (title, _) in overviews.items()})
        if geometry:
            reader_routes["geometry"] = "Geometry"
        navigation = _api_task_navigation(reader_routes)
    write_page(folder / "api/_index.md", "API Reference", navigation + "\n" + reference)
    for key, operations in categories.items():
        subset = {**data, "operations": operations}
        children = [
            f"- [{table_cell(titles[child])}]({child.rsplit('/', 1)[-1]}/)"
            for child in categories
            if child.rpartition("/")[0] == key
        ]
        depth = len(key.split("/"))
        geometry_path = "../" * depth + "geometry/"
        detail_category = " / ".join(
            category["title"] for category in operations[0]["categories"][:depth]
        )
        body = "\n".join(
            [
                *children,
                "",
                render_reference(
                    subset,
                    geometry_path=geometry_path,
                    include_geometry=False,
                    section_heading=section_heading,
                    example_links=example_links,
                    reader=compact_reference,
                    detail_category=detail_category if compact_reference else None,
                ),
            ]
        )
        if compact_reference:
            shared = {"primitives3d": "shape", "primitives2d": "shape2d"}.get(key)
            if shared and shared in overviews:
                title = overviews[shared][0]
                body = (
                    f"Create geometry here. For methods on existing objects, "
                    f"see [{title} operations](../{shared}/).\n\n" + body
                )
        if compact_reference and "path-elements" in categories:
            if key == "primitives2d":
                body = (
                    "For Start, line, arc, direction and closure helpers, see "
                    "[Path elements](../path-elements/).\n\n" + body
                )
            elif key == "path-elements":
                body = (
                    "These elements describe an ordered path. They do not create "
                    "independent planar geometry. Use them with "
                    "[Path2D](../primitives2d/#primitives2d-path).\n\n" + body
                )
        if key == "primitives2d" and any(
            op["id"] == "primitives2d.move" for op in data["operations"]
        ):
            body += (
                '\n<span id="primitives2d-move"></span>\n\n'
                "[2D transformations](../transformations/#primitives2d-move)\n"
            )
        if key in overviews:
            body = overviews[key][1] + "\n\n" + body
        if key == "components" and compact_reference:
            body = (
                "Define a Component, combine parts in an Assembly and work with "
                "linked Occurrence objects.\n\n" + body
            )
        if key in legacy_links:
            heading = {
                "features": "Material-specific features",
                "primitives2d": "Path element compatibility links",
            }.get(key, "Related API")
            body += f"\n\n## {heading}\n\n" + "\n".join(legacy_links[key])
        write_page(folder / "api" / key / "_index.md", titles[key], body)
    for origin, links in legacy_links.items():
        if origin not in categories:
            write_page(
                folder / "api" / origin / "_index.md",
                legacy_titles[origin],
                "## Related API\n\n" + "\n".join(links),
            )
    write_page(
        folder / "cheatsheet/index.md",
        "Cheatsheet",
        (
            _history_cheatsheet(data)
            if compact_history_index
            else render_cheatsheet(data, "../api/", compact_destinations=destinations)
        ),
        page_type="docs" if compact_reference else None,
    )
    return walkthroughs


def reader_routes(
    *,
    walkthroughs: bool,
    authoring: bool,
    specifications: bool,
    examples: bool = False,
    verification: bool = True,
    prefix: str = "",
) -> list[str]:
    """Expose the reference and cheatsheet before optional documentation."""
    routes = [
        ("api/", "API Reference", "Exact parameters, types, defaults and usage."),
        ("cheatsheet/", "Cheatsheet", "Browse the compact syntax and examples."),
    ]
    if examples:
        routes.extend(
            [
                ("examples/", "Examples", "Browse published modeling examples."),
                ("workspace/", "Workspace", "Inspect related records side by side."),
            ]
        )
    if walkthroughs:
        routes.append(
            (
                "modeling-guide/",
                "Learn by example",
                "Start with a practical modeling task.",
            )
        )
    if specifications:
        routes.append(
            (
                "specifications/",
                "Understand expected behavior",
                "Read the modeling contracts and their limitations.",
            )
        )
        if verification:
            routes.append(
                (
                    "specifications/verification-matrix/",
                    "Inspect verification",
                    "Find observed test outcomes and trace their source.",
                )
            )
    if authoring:
        routes.append(
            (
                "model-authoring/",
                "Write reliable models",
                "Read the modeling rules for this published revision.",
            )
        )
    lines = ["## Documentation", "", "{{< forge-routes >}}", ""]
    for route in routes:
        values = (prefix + route[0], *route[1:])
        args = " ".join(json.dumps(value, ensure_ascii=False) for value in values)
        lines.extend([f"{{{{< forge-route {args} >}}}}", ""])
    lines.extend(["{{< /forge-routes >}}", ""])
    return lines


def _api_task_navigation(routes: dict[str, str]) -> str:
    """Group existing category routes by the reader's modeling task."""
    groups = (
        (
            "Create geometry",
            "Create solid and planar geometry or draw a sketch.",
            ("primitives", "primitives2d", "primitives3d", "sketch"),
        ),
        (
            "Work with existing geometry",
            "Position, modify, combine and repeat geometry.",
            ("shape", "shape2d", "transformations", "features", "booleans", "body"),
        ),
        (
            "Model specialized parts",
            "Sheet metal and plastic features.",
            ("sheet-metal", "plastic"),
        ),
        (
            "Assemble and present",
            "Components, joints, drawings and material properties.",
            ("components", "drawings", "materials"),
        ),
        (
            "Supporting values and elements",
            "Dimensions, math, reference geometry and path elements.",
            ("parameters", "cadmath", "geometry", "path-elements"),
        ),
    )
    remaining = dict(routes)
    lines = [
        "Find constructors, functions and methods by modeling task.",
        "",
        "[Complete operation index](#modeling-api) [Cheatsheet](../cheatsheet/)",
        "",
        "## Categories",
        "",
        "{{< forge-api-categories >}}",
        "",
    ]
    for title, description, keys in groups:
        links = [
            f"- [{table_cell(remaining.pop(key))}]({key}/)"
            for key in keys
            if key in remaining
        ]
        if links:
            lines.extend(
                [
                    "{{< forge-api-category >}}",
                    "",
                    f"### {title}",
                    "",
                    description,
                    "",
                    *links,
                    "",
                    "{{< /forge-api-category >}}",
                    "",
                ]
            )
    if remaining:
        lines.extend(["{{< forge-api-category >}}", "", "### Other categories", ""])
        lines.extend(
            f"- [{table_cell(title)}]({key}/)" for key, title in remaining.items()
        )
        lines.extend(["", "{{< /forge-api-category >}}", ""])
    lines.extend(["{{< /forge-api-categories >}}", ""])
    return "\n".join(lines)


def _history_geometry_index(data: dict[str, Any]) -> str:
    """Keep the geometry overview fragments and link to full type definitions."""
    lines = [
        render_reference({**data, "operations": []}, include_geometry=False),
        "",
        "## Geometry",
        "",
    ]
    for entry in data["geometry_types"]:
        name = entry["name"]
        slug = name.lower()
        anchor = f"geometry-{slug}"
        lines.extend(
            [
                f"### {name} {{#{anchor}}}",
                "",
                f"[Read type details]({slug}/#{anchor})",
                "",
            ]
        )
    return "\n".join(lines)


def _history_cheatsheet(data: dict[str, Any]) -> str:
    """Keep syntax and headings, with examples on the exact API detail pages."""
    full = render_cheatsheet(data, "../api/")
    index, marker, _ = full.partition("\n## Examples\n")
    if not marker:
        raise ValueError("Historical cheatsheet has no examples heading")
    for op in data["operations"]:
        anchor = operation_anchor(op["id"])
        target = op["categories"][-1]["id"]
        index = index.replace(
            f"](../api/#{anchor})", f"](../api/{target}/#{anchor})"
        )
    for entry in data.get("geometry_types", []):
        slug = entry["name"].lower()
        anchor = f"geometry-{slug}"
        index = index.replace(
            f"](../api/#{anchor})", f"](../api/geometry/{slug}/#{anchor})"
        )
    return (
        index
        + marker
        + "\nOpen an operation in the syntax tables for its complete examples.\n"
    )


def _history_api_index(data: dict[str, Any]) -> str:
    """Preserve historical root fragments and link to unchanged detail pages."""
    lines = [
        render_reference({**data, "operations": []}, include_geometry=False),
        "",
        "Read the full operation descriptions, examples and verification "
        "links in the corresponding category pages.",
        "",
    ]
    current = None
    for category, op in operation_sections(data["operations"]):
        if category != current:
            lines.extend([f"## {table_cell(category)}", ""])
            current = category
        anchor = operation_anchor(op["id"])
        target = op["categories"][-1]["id"]
        lines.extend(
            [
                f"### {table_cell(op['name'])} {{#{anchor}}}",
                "",
                f"[Read operation details]({target}/#{anchor})",
                "",
            ]
        )
    if geometry := data.get("geometry_types"):
        lines.extend(["## Geometry", ""])
        for entry in geometry:
            name = entry["name"]
            slug = name.lower()
            lines.extend(
                [
                    f"### {name} {{#geometry-{slug}}}",
                    "",
                    f"[Read type details](geometry/{slug}/#geometry-{slug})",
                    "",
                ]
            )
    return "\n".join(lines)


def _compact_api_index(data: dict[str, Any], destinations: dict[str, str]) -> str:
    """Retain old root fragments as direct links, without duplicating details."""
    lines = [
        render_reference(
            {**data, "operations": []},
            include_geometry=False,
            section_heading="Complete operation index {#modeling-api}",
            reader=True,
        ),
        "",
        "Use this index for exact operations. Constructors and functions are "
        "standalone calls; methods and properties belong to their receiver.",
        "",
    ]
    current = None
    for category, op in operation_sections(data["operations"], reader=True):
        if category != current:
            lines.extend(["", f"### {table_cell(category)}", ""])
            current = category
        anchor = operation_anchor(op["id"])
        marker = f'{{{{< forge-anchor "{anchor}" "" >}}}}'
        label = table_cell(operation_label(op))
        kind = operation_kind(op)
        suffix = f" — {kind}" if kind else ""
        lines.append(f"- {marker} [{label}]({destinations[op['id']]}){suffix}")
    if geometry := data.get("geometry_types"):
        lines.extend(["", "### Geometry", ""])
        for entry in geometry:
            name = entry["name"]
            anchor = f"geometry-{name.lower()}"
            marker = f'{{{{< forge-anchor "{anchor}" "" >}}}}'
            lines.append(f"- {marker} [{table_cell(name)}]({destinations[anchor]})")
    return "\n".join(lines)


def _modeling_guide(
    folder: Path, data: dict[str, Any], *, native: bool = False
) -> bool:
    """Index authored walkthroughs from the same revision, never invent a tutorial."""
    operations = {op["id"]: op for op in data["operations"]}
    cards = []
    for family in data["specifications"]["families"]:
        guide = family.get("guide", {})
        primary = operations.get(guide.get("example_api"))
        if (
            primary is None
            or not primary["examples"]
            or not guide.get("example_title")
            or not guide.get("overview")
        ):
            continue
        if native:
            (folder / "modeling-guide/index.md").unlink(missing_ok=True)
            return True
        target = f"../specifications/{family['key']}/"
        overview = " ".join(guide["overview"].split())
        args = " ".join(
            json.dumps(value, ensure_ascii=False)
            for value in (target, guide["example_title"], overview)
        )
        cards.extend([f"{{{{< forge-route {args} >}}}}", ""])
    if not cards:
        if native:
            (folder / "modeling-guide/index.md").unlink(missing_ok=True)
        return False
    lines = [
        "Choose a task to see the model, runnable Python and expected result.",
        "The walkthroughs use the same examples and contracts as the API reference.",
        "",
        f"Snapshot: **{table_cell(data['step'])}** · "
        f"Qualification: **{table_cell(data.get('qualification', 'unavailable'))}**",
        "",
        "{{< forge-routes >}}",
        "",
        *cards,
        "{{< /forge-routes >}}",
        "",
        "More operations are available in the [Cheatsheet](../cheatsheet/) "
        "and [API Reference](../api/). "
        "Browse [all specifications](../specifications/) for the full contracts.",
    ]
    write_page(folder / "modeling-guide/index.md", "Modeling Guide", "\n".join(lines))
    return True


def _shape_overviews(data: dict[str, Any]) -> dict[str, tuple[str, str]]:
    """Index operations by documented implementation owner, without duplicating them."""
    overviews = {}
    for name, slug, primitive in (
        ("Shape", "shape", "primitives3d"),
        ("Shape2D", "shape2d", "primitives2d"),
    ):
        operations = [
            op
            for op in data["operations"]
            if any(
                item["symbol"].split(".")[-2] == name
                for item in op.get("implementation", [])
                if "." in item["symbol"]
            )
        ]
        constructors = [
            op
            for op in data["operations"]
            if op["id"].startswith(primitive + ".") and op.get("form") == "constructor"
        ]
        if not operations and not constructors:
            continue
        description = (
            "Common 3D geometry interface. Primitives and the results of solid "
            "modeling operations are shapes."
            if name == "Shape"
            else "Common planar geometry interface. Sketch entities and independent "
            "planar values share operations; their ownership semantics can differ."
        )
        lines = [
            description,
            "",
            "## Creating geometry",
            "",
            f"See [primitives](../{primitive}/) for constructors.",
            "",
            "## Available operations",
            "",
            "| Operation | Syntax | Description |",
            "| --- | --- | --- |",
        ]
        for op in operations:
            category = op.get("presentation_id", op["id"]).rsplit(".", 1)[0]
            category = category.replace(".", "/")
            anchor = operation_anchor(op["id"])
            syntax = table_cell(op["syntax"].replace("\n", " / "))
            label = table_cell(op["name"])
            summary = table_cell(op.get("summary", op["description"]))
            lines.append(
                f"| [{label}](../{category}/#{anchor}) | `{syntax}` | {summary} |"
            )
        overviews[slug] = (name, "\n".join(lines))
    return overviews


def _modeling_presentation(data: dict[str, Any]) -> dict[str, Any]:
    """Group historical planar moves with solid transformations in Pages."""
    operations = data["operations"]
    planar = next((op for op in operations if op["id"] == "primitives2d.move"), None)
    if planar is None:
        return data
    planar = {
        **planar,
        "name": "move (2D)",
        "presentation_id": "transformations.move2d",
        "categories": [{"id": "transformations", "title": "Transformations"}],
    }
    grouped = []
    for op in operations:
        if op["id"] == "primitives2d.move":
            continue
        if op["id"] == "transformations.move":
            grouped.extend([{**op, "name": "move (3D)"}, planar])
        else:
            grouped.append(op)
    if planar not in grouped:
        grouped.append(planar)
    return {**data, "operations": grouped}


def _reader_category_presentation(data: dict[str, Any]) -> dict[str, Any]:
    """Group current API details by functional domain, preserving canonical IDs."""
    titles = {
        "path-elements": "Path elements",
        "sheet-metal": "Sheet Metal",
        "plastic": "Plastic",
        "drawings": "Drawing",
        "materials": "Material",
    }
    groups: dict[str, list[dict[str, Any]]] = {key: [] for key in titles}
    general = []
    reader_titles = {"components": "Component", "shape2d": "Shape2D"}
    for op in data["operations"]:
        category = reader_api_category(op["id"])
        if category is not None:
            groups[category].append(
                {
                    **op,
                    "presentation_id": f"{category}.{op['id'].split('.')[-1]}",
                    "categories": [{"id": category, "title": titles[category]}],
                    **(
                        {"reader_kind": "Path element"}
                        if category == "path-elements"
                        else {}
                    ),
                }
            )
            continue
        if any(item["id"] in reader_titles for item in op["categories"]):
            op = {
                **op,
                "categories": [
                    {**item, "title": reader_titles.get(item["id"], item["title"])}
                    for item in op["categories"]
                ],
            }
        general.append(op)
    for origin, keys in (
        ("primitives2d", ("path-elements",)),
        ("features", ("sheet-metal", "plastic")),
        ("components", ("drawings", "materials")),
    ):
        position = next(
            (
                index + 1
                for index in reversed(range(len(general)))
                if general[index]["id"].startswith(origin + ".")
            ),
            len(general),
        )
        general[position:position] = [op for key in keys for op in groups[key]]
    return {**data, "operations": general}
