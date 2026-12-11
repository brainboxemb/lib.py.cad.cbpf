"""Verify legacy history source and evidence identities."""

import pytest

from forge_dev_tools.pages.history_verify import _legacy_inputs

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
