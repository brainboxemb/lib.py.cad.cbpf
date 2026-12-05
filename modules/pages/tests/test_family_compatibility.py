"""Verify that the rendered compatibility gate rejects lost information."""

from pathlib import Path

import pytest

from forge_dev_tools.pages.family_compatibility import compare_families

KEY = "primitives3d/box"
BODY = (
    '<div class="content"><h2 id="expected-behavior">Expected</h2>'
    '<div><a id="api-box" href="../api/">API</a></div>'
    '<img src="model.png"><pre><code>Box(1, 2, 3)\n</code></pre></div>'
)


def _write(root: Path, body: str, asset: bytes = b"original") -> None:
    bundle = root / KEY
    bundle.mkdir(parents=True, exist_ok=True)
    (bundle / "index.html").write_text(body, encoding="utf-8")
    (bundle / "model.png").write_bytes(asset)


def test_preserves_content_not_theme_navigation(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    _write(before, '<nav id="old"><a href="/old/">Old</a></nav>' + BODY)
    _write(
        after,
        '<nav id="new"><a href="/new/">New</a></nav>'
        + BODY.replace("</pre></div>", '</pre><p id="new-content">More</p></div>'),
    )
    assert compare_families(before, after, [KEY]) == []


@pytest.mark.parametrize(
    ("body", "message"),
    [
        (BODY.replace('id="api-box"', ""), "missing anchor api-box"),
        (BODY.replace('href="../api/"', 'href="../different/"'), "missing link"),
        (BODY.replace('src="model.png"', 'src="different.png"'), "missing image"),
        (BODY.replace("Box(1, 2, 3)", "Box(1, 2, 4)"), "changed code block"),
        (
            BODY.replace("</pre>", '</pre><p id="api-box">Duplicate</p>'),
            "duplicate candidate anchor",
        ),
        (BODY.replace('class="content"', 'class="other"'), "content region"),
    ],
)
def test_missing_or_changed_family_content(
    tmp_path: Path, body: str, message: str
) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    _write(before, BODY)
    _write(after, body)
    assert any(message in error for error in compare_families(before, after, [KEY]))


def test_bundle_and_route_compatibility(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    _write(before, BODY)
    assert "missing candidate family page" in compare_families(before, after, [KEY])[0]
    _write(after, BODY, b"changed")
    assert "changed bundle asset model.png" in compare_families(before, after, [KEY])[0]
    (after / KEY / "model.png").unlink()
    assert "changed bundle asset model.png" in compare_families(before, after, [KEY])[0]
    with pytest.raises(ValueError, match="Invalid family route"):
        compare_families(before, after, ["../outside"])
    with pytest.raises(ValueError, match="duplicate family inventory"):
        compare_families(before, after, [KEY, KEY])


def test_verification_summary_and_cases_cannot_change(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    record = (
        '<details class="forge-record"><summary>'
        '<span class="forge-status forge-status-ok">1 passed</span></summary>'
        '<div id="ver-box"><table><tr><td>test_box[1]</td>'
        '<td><a href="report.xml">passed</a></td></tr></table></div></details>'
    )
    body = BODY.replace("</pre></div>", "</pre>" + record + "</div>")
    _write(before, body)
    _write(after, body)
    assert compare_families(before, after, [KEY]) == []
    _write(after, body.replace("1 passed", "1 failed"))
    assert any(
        "changed verification summary ver-box" in error
        for error in compare_families(before, after, [KEY])
    )
    _write(after, body.replace(">passed</a>", ">failed</a>"))
    assert any(
        "changed verification cases ver-box" in error
        for error in compare_families(before, after, [KEY])
    )
    _write(after, body.replace("test_box[1]", "test_box[2]"))
    assert any(
        "changed verification cases ver-box" in error
        for error in compare_families(before, after, [KEY])
    )
