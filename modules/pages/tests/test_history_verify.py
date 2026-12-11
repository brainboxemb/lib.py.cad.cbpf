"""Verify legacy history source and evidence identities."""

import pytest

from forge_dev_tools.pages.git_source import GitSource

from forge_dev_tools.pages.history_verify import (
    _legacy_inputs,
    _legacy_source_only,
    _preserve_authoring_coverage,
    _retain_legacy_root_title,
    _shared_candidates,
    _shared_detail_reason,
)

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


def test_shared_candidates_do_not_equate_legacy_rows_with_identity():
    record = {"row": "passed", "source": _SOURCE, "evidence": _EVIDENCE}
    legacy = {"row": "passed", "legacy": True}
    stable = {
        "step0001": record,
        "step0002": record,
        "step0003": legacy,
        "step0004": record,
        "step0005": record,
    }
    development = {
        "step0001": record,
        "step0002": legacy,
        "step0003": legacy,
        "step0004": {**legacy, "row": "unavailable"},
        "step0005": {**record, "source": _EVIDENCE},
        "step0006": record,
    }
    selected, rejected = _shared_candidates(stable, development)
    assert selected == {"step0001": "explicit", "step0002": "legacy"}
    assert rejected == {
        "step0003": "Published records differ",
        "step0004": "Published records differ",
        "step0005": "Published records differ",
        "step0006": "Stable step missing",
    }


_SOURCE_ONLY = (
    "<p>Qualification: <strong>unavailable</strong></p>"
    "<p>Qualified source: <code>Unavailable</code></p>"
    f'<a href="https://github.com/owner/repo/blob/{_SOURCE}/README.md" '
    'target="_blank" rel="noopener">Step design and README</a>'
)


def test_source_only_recovers_exact_source_without_evidence():
    assert _legacy_source_only(_SOURCE_ONLY, "owner/repo", "step0040") == _SOURCE
    old_layout = _SOURCE_ONLY.replace("/README.md", "/step0040/README.md")
    assert _legacy_source_only(old_layout, "owner/repo", "step0040") == _SOURCE


@pytest.mark.parametrize(
    "html",
    [
        _SOURCE_ONLY.replace("unavailable</strong>", "passed</strong>"),
        _SOURCE_ONLY.replace("Unavailable</code>", _SOURCE + "</code>"),
        _SOURCE_ONLY.replace("/README.md", "/step0041/README.md"),
        _SOURCE_ONLY.replace("owner/repo", "other/repo"),
        _SOURCE_ONLY + _SOURCE_ONLY.replace(_SOURCE, _EVIDENCE),
    ],
)
def test_source_only_rejects_other_or_ambiguous_identity(html):
    with pytest.raises(ValueError, match="source-only"):
        _legacy_source_only(html, "owner/repo", "step0040")


def test_legacy_root_title_requires_exact_source_link():
    url = f"https://github.com/owner/repo/blob/{_SOURCE}/examples/model.py"
    original = (
        '<h3 data-hextra-search-id="single-box">Single box'
        '<span class="anchor" id="single-box"></span>'
        '<a href="#single-box"></a></h3>'
        f'<p><a href="{url}">Model source</a></p>'
    )
    markdown = f"### Root model\n\n[Model source]({url})"
    assert _retain_legacy_root_title(original, markdown, url) == (
        f"### Single box\n\n[Model source]({url})"
    )
    assert _retain_legacy_root_title(original, markdown, url + "-other") == markdown
    with pytest.raises(ValueError, match="source link differs"):
        _retain_legacy_root_title(original, "Other source", url)


def test_authoring_coverage_retains_old_lane_inventory(tmp_path, monkeypatch):
    projection = tmp_path / "projection"
    step = "step0137"
    folder = projection / "content" / step
    (folder / "model-authoring").mkdir(parents=True)
    (folder / "model-authoring/index.md").write_text("Original guide")
    overview = folder / "_index.md"
    link = "- [Model Authoring Guide](model-authoring/)\n"
    overview.write_text("Overview\n" + link + "Other links\n")
    reader = GitSource(tmp_path)
    monkeypatch.setattr(reader, "tree", lambda *args: None)
    destination = tmp_path / "lane"
    assert (
        _preserve_authoring_coverage(
            reader, _SOURCE, f"dev/history/{step}/", projection, destination, step
        )
        == destination
    )
    result = destination / "content" / step
    assert not (result / "model-authoring").exists()
    assert (result / "_index.md").read_text() == "Overview\nOther links\n"
    assert overview.read_text() == "Overview\n" + link + "Other links\n"
    assert (folder / "model-authoring/index.md").is_file()
    monkeypatch.setattr(reader, "tree", lambda *args: _EVIDENCE)
    assert (
        _preserve_authoring_coverage(
            reader, _SOURCE, f"history/{step}/", projection, tmp_path / "stable", step
        )
        == projection
    )
