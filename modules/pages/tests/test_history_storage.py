"""Exercise exact, read-only History storage accounting."""

import hashlib
import json

import pytest

from forge_dev_tools.pages.history_storage import measure_storage, verify_storage


def test_exact_lane_pages_share_fragments_and_keep_route_identity(tmp_path):
    body = ("<p>Measured geometry Ω</p>" * 100).encode()
    left = b"<html><main><nav class=\"forge-history-nav\">MAIN</nav>" + body
    right = b"<html><main><nav class=\"forge-history-nav\">DEV</nav>" + body
    pages = [
        ("history/step0001/index.html", left + b"</main></html>"),
        ("dev/history/step0001/index.html", right + b"</main></html>"),
    ]
    target = tmp_path / "store"
    report = measure_storage(pages, target)
    expected = json.loads((target / "routes.json").read_text())
    for route, raw in pages:
        assert expected[route]["sha256"] == hashlib.sha256(raw).hexdigest()
        assert expected[route]["bytes"] == len(raw)
    assert expected[pages[0][0]]["fragments"] != expected[pages[1][0]]["fragments"]
    assert report["pages"] == report["verified_pages"] == 2
    assert report["split_pages"] == 2
    assert report["unique_fragments"] < report["logical_fragments"]
    assert report["storage_bytes"] == sum(
        path.stat().st_size for path in target.iterdir()
    )
    assert report["website_candidate"] is False
    verify_storage(target, expected)


def test_ambiguous_html_is_retained_and_large_member_is_dedicated(tmp_path):
    raw = b"<main>one</main><main>two</main>"
    target = tmp_path / "store"
    report = measure_storage([("history/index.html", raw)], target, limit=1)
    assert report["split_pages"] == 0
    assert report["logical_fragments"] == 1
    assert report["oversized_packs"] == 1
    assert report["packs"] == 1


def test_corrupt_pack_and_changed_manifest_are_rejected(tmp_path):
    target = tmp_path / "store"
    measure_storage([("history/index.html", b"<main>data</main>")], target)
    manifest = target / "routes.json"
    expected = json.loads(manifest.read_text())
    manifest.write_text("{}")
    with pytest.raises(ValueError, match="Route manifest"):
        verify_storage(target, expected)
    manifest.write_text(json.dumps(expected))
    pack = next(target.glob("*.bin"))
    raw = pack.read_bytes()
    pack.write_bytes(bytes([raw[0] ^ 1]) + raw[1:])
    with pytest.raises(ValueError, match="pack digest"):
        verify_storage(target, expected)


def test_duplicate_route_is_rejected(tmp_path):
    with pytest.raises(ValueError, match="Duplicate"):
        measure_storage([("same", b"x"), ("same", b"y")], tmp_path / "store")
