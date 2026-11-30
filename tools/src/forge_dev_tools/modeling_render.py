"""Render normalized modeling contracts without source or YAML dependencies."""

import re
from typing import Any


def render_reference(data: dict[str, Any]) -> str:
    """Render the public CAD API from normalized contract data."""
    lines = ["# Modeling API", "", *_provenance(data)]
    current = None
    for op in data["operations"]:
        category = " / ".join(c["title"] for c in op["categories"])
        if category != current:
            lines.extend([f"## {_text(category)}", ""])
            current = category
        lines.extend(
            [
                f"### {_text(op['name'])} {{#{operation_anchor(op['id'])}}}",
                "",
                *_paragraphs(op["description"]),
                "",
                _code(op["syntax"]),
                "",
            ]
        )
        if op.get("usage"):
            lines.extend(["**Usage**", ""])
            for usage in op["usage"]:
                lines.extend(
                    [_text(usage["description"]), "", _code(usage["code"]), ""]
                )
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
                    _text(v)
                    for v in (
                        param["name"],
                        param["type"],
                        param.get("unit", "—"),
                        default,
                        description,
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
        lines.extend(["**Complete examples**", ""])
        for example in op["examples"]:
            lines.extend(
                [f"**{_text(example['name'])}**", "", _code(example["code"]), ""]
            )
        lines.extend(["**Support**", "", "| Layer | Status |", "| --- | --- |"])
        for name, status in op["support"].items():
            lines.append(f"| {_text(name)} | {_text(status)} |")
        lines.append("")
        for label, path in op["evidence"].items():
            lines.append(f"- [{_text(label.replace('_', ' ').title())}]({path})")
        lines.append("")
    return "\n".join(lines)


def render_cheatsheet(data: dict[str, Any], reference: str = "modeling.md") -> str:
    """Render one compact row per operation, using the same category hierarchy."""
    lines = ["# Modeling cheatsheet", "", *_provenance(data)]
    current = None
    for op in data["operations"]:
        category = " / ".join(c["title"] for c in op["categories"])
        if category != current:
            lines.extend(
                [
                    "",
                    f"## {_text(category)}",
                    "",
                    "| Operation | Syntax | Description |",
                    "| --- | --- | --- |",
                ]
            )
            current = category
        syntax = op["syntax"].replace("\n", " / ").replace("|", r"\|")
        if not re.fullmatch(r"[a-zA-Z0-9_.,=+&|/() \\-]+", syntax):
            raise ValueError(f"Invalid operation syntax: {op['id']}")
        lines.append(
            f"| [{_text(op['name'])}]({reference}#{operation_anchor(op['id'])}) | "
            f"`{syntax}` | {_text(op.get('summary', op['description']))} |"
        )
    lines.extend(["", "## Examples", ""])
    for op in data["operations"]:
        if op.get("usage"):
            usage = op["usage"][0]
            lines.extend(
                [f"**{_text(op['name'])}**", "", _code(usage["code"]), ""]
            )
        else:
            example = op["examples"][0]
            lines.extend(
                [f"**{_text(example['name'])}**", "", _code(example["code"]), ""]
            )
    return "\n".join(lines)


def operation_anchor(value: str) -> str:
    """Return a safe stable heading identifier for an operation."""
    if not re.fullmatch(r"[a-z][a-z0-9_-]*(\.[a-z][a-z0-9_-]*)+", value):
        raise ValueError(f"Invalid operation ID: {value}")
    return value.replace(".", "-")


def _provenance(data: dict[str, Any]) -> list[str]:
    lines = [f"Snapshot: **{_text(data['step'])}**", ""]
    if "source_sha" in data:
        lines.extend([f"Qualified source: `{_text(data['source_sha'])}`", ""])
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
