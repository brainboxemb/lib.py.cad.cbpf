"""Exercise the shared Markdown output without Git or qualification dependencies."""

from pathlib import Path

from forge_dev_tools.pages.content.markdown import code_block, table_cell, write_page


def test_page_front_matter_and_body_are_exact(tmp_path: Path) -> None:
    path = tmp_path / "nested/index.md"
    write_page(
        path,
        'A "quoted" title',
        "Body\n\n## Heading",
        exclude_sidebar=True,
        exclude_search=True,
    )
    assert path.read_text(encoding="utf-8") == (
        '---\ntitle: "A \\"quoted\\" title"\n'
        "sidebar:\n  exclude: true\nexcludeSearch: true\n---\n\n"
        "Body\n\n## Heading\n"
    )
    write_page(path, "Replacement", "Body")
    assert (
        path.read_text(encoding="utf-8") == '---\ntitle: "Replacement"\n---\n\nBody\n'
    )


def test_table_cell_escapes_markup_and_shortcodes() -> None:
    assert table_cell("&<>|[]`\n{{< x >}}") == (
        "&amp;&lt;&gt;&#124;&#91;&#93;&#96; &#123;&#123;&lt; x &gt;}}"
    )


def test_code_block_uses_safe_fence_and_literal_shortcodes() -> None:
    source = "before\n```\n{{< example >}}\n"
    expected = "````python\nbefore\n```\n{\u200b{< example >}}\n````"
    assert code_block(source, "python") == expected
