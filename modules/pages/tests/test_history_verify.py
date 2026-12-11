"""Verify legacy history source and evidence identities."""

import pytest

from forge_dev_tools.pages.history_verify import _legacy_inputs, _shared_detail_reason

_SOURCE = "a" * 40
_EVIDENCE = "b" * 40
_HTML = (
    '<div class="content">'
    f"<p>Qualified source: <code>{_SOURCE}</code></p>"
    f'<a href="https://github.com/owner/repo/blob/{_EVIDENCE}/'
    'step0040/manifest.json">manifest</a></div>'
)


def test_legacy_inputs_preserve_pinned_identity():
    assert _legacy_inputs(_HTML, "owner/repo", "step0040") == (_SOURCE, _EVIDENCE)


@pytest.mark.parametrize(
    "html",
    [
        _HTML.replace("Qualified source:", "Source:"),
        _HTML.replace("owner/repo", "other/repo"),
        _HTML.replace("step0040", "step0041"),
        _HTML + f"<p>Qualified source: <code>{'c' * 40}</code></p>",
        _HTML + _HTML.replace(_EVIDENCE, "d" * 40),
    ],
)
def test_legacy_inputs_reject_ambiguous_or_unrelated_identity(html):
    with pytest.raises(ValueError, match="identity is ambiguous"):
        _legacy_inputs(html, "owner/repo", "step0040")


def test_shared_detail_retains_content_fragments_and_navigation():
    stable = (
        '<main id="content"><nav class="forge-history-nav">'
        '<a href="/forge/history/step0137/">Step</a></nav>'
        '<h2 id="box">Box</h2><p>Exact evidence.</p></main>'
    )
    development = stable.replace("/forge/history/", "/forge/dev/history/")
    assert _shared_detail_reason(stable, development, "/forge/") is None
    assert (
        _shared_detail_reason(stable, development.replace("Exact", "Other"), "/forge/")
        == "Main content differs"
    )
    assert (
        _shared_detail_reason(
            stable, development.replace("step0137/", "step0138/"), "/forge/"
        )
        == "Step navigation destinations differ"
    )
    assert (
        _shared_detail_reason(stable, development + '<div id="old"></div>', "/forge/")
        == "Stable fragments missing"
    )
    assert (
        _shared_detail_reason(stable, "<p>Other page</p>", "/forge/")
        == "Main HTML unavailable or ambiguous"
    )
