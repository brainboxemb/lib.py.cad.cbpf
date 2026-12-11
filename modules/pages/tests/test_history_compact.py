"""Verify the conservative retained historical HTML transformation."""

import pytest

from forge_dev_tools.pages.history_compact import compact_plain_code

_PREFIX = (
    '<pre tabindex="0" class="chroma"><code class="language-python" data-lang="python">'
)
_SUFFIX = "</code></pre>"
_CODE = (
    '<span class="line"><span class="cl"><span class="kn">from</span> '
    '<span class="nn">forge</span>\n</span></span>'
    '<span class="line"><span class="cl">\n</span></span>'
    '<span class="line"><span class="cl">value = &quot;&lt;tag&gt; &amp; text&quot;\n'
    "</span></span>"
)


def test_exact_text_and_surrounding_html():
    html = (
        '<main id="content"><a href="/p#q">Pinned</a>'
        + _PREFIX
        + _CODE
        + _SUFFIX
        + "</main>"
    )
    compact, count = compact_plain_code(html)
    assert count == 1
    assert compact == (
        '<main id="content"><a href="/p#q">Pinned</a>'
        '<pre tabindex="0" class="chroma"><code class="language-python">'
        "from forge\n\nvalue = &quot;&lt;tag&gt; &amp; text&quot;\n"
        "</code></pre></main>"
    )
    assert compact_plain_code(compact) == (compact, 0)


@pytest.mark.parametrize(
    "inner",
    [
        _CODE.replace('class="kn"', 'class="hl"'),
        _CODE.replace('class="kn"', 'class="kn" id="x"'),
        _CODE.replace("forge", '<a href="x">forge</a>'),
        _CODE.replace("</span>", "</div>", 1),
        _CODE.replace("forge", "<!-- note -->forge"),
    ],
)
def test_skip_unsupported_markup(inner):
    html = _PREFIX + inner + _SUFFIX
    assert compact_plain_code(html) == (html, 0)


def test_multiple_blocks():
    html = _PREFIX + _CODE + _SUFFIX + _PREFIX + _CODE + _SUFFIX
    compact, count = compact_plain_code(html)
    assert count == 2
    assert len(compact) < len(html) / 2
