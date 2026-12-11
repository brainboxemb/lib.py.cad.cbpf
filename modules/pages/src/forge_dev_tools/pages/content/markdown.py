"""Shared Markdown page, table cell and code rendering for Pages."""

import json
import re
from pathlib import Path


def write_page(
    path: Path,
    title: str,
    body: str,
    *,
    exclude_sidebar: bool = False,
    exclude_search: bool = False,
    page_type: str | None = None,
) -> None:
    """Write one Markdown page with the existing Hugo front matter."""
    path.parent.mkdir(parents=True, exist_ok=True)
    sidebar = "sidebar:\n  exclude: true\n" if exclude_sidebar else ""
    search = "excludeSearch: true\n" if exclude_search else ""
    content_type = f"type: {json.dumps(page_type)}\n" if page_type else ""
    path.write_text(
        f"---\ntitle: {json.dumps(title)}\n{sidebar}{search}{content_type}---\n\n{body}\n",
        encoding="utf-8",
    )


def table_cell(value: str) -> str:
    """Escape untrusted text for a Markdown table cell or inline label."""
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("|", "&#124;")
        .replace("[", "&#91;")
        .replace("]", "&#93;")
        .replace("`", "&#96;")
        .replace("\n", " ")
        .replace("{{", "&#123;&#123;")
    )


def code_block(text: str, language: str) -> str:
    """Fence source text without interpreting Hugo shortcodes."""
    text = text.replace("{{", "{\u200b{")
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{text.rstrip()}\n{fence}"
