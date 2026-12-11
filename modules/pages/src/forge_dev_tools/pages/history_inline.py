"""Measure self-contained compressed History entries without publishing them."""

import base64
import gzip
import hashlib
import html
import posixpath
import re
from urllib.parse import quote


def write_inline_entry(
    raw: bytes,
    route: str,
    *,
    store_route: str,
    loader_name: str,
    repository: str,
    published: str | None = None,
    archive_links: tuple[str, str, str] | None = None,
) -> bytes:
    """Embed the exact compressed member once, as a downloadable data URL."""
    compressed = gzip.compress(raw, compresslevel=6, mtime=0)
    encoded = base64.b64encode(compressed).decode("ascii")
    if gzip.decompress(base64.b64decode(encoded, validate=True)) != raw:
        raise ValueError("Inline History payload does not reconstruct the page")
    digest = hashlib.sha256(raw).hexdigest()
    script = posixpath.relpath(f"{store_route}/{loader_name}", posixpath.dirname(route))
    if (published is None) == (archive_links is None):
        raise ValueError("Choose exactly one immutable History fallback")
    if archive_links is None:
        fallback = f"https://github.com/{repository}/blob/{published}/" + quote(
            route, safe="/"
        )
        links = f'<p><a href="{html.escape(fallback)}">Original published HTML source</a></p>'
    else:
        source, evidence, snapshot = archive_links
        links = (
            f'<p><a href="{html.escape(source)}">Archived source revision</a></p>'
            f'<p><a href="{html.escape(evidence)}">Archived evidence revision</a></p>'
            f'<p><a href="{html.escape(snapshot)}">Immutable milestone archive</a></p>'
        )
    match = re.search(r"<title>(.*?)</title>", raw.decode("utf-8"), re.S)
    title = html.unescape(match[1]) if match else route
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{html.escape(title)}</title></head><body>"
        f'<main id="history-storage-entry" data-sha256="{digest}" '
        f'data-bytes="{len(raw)}" data-compressed-bytes="{len(compressed)}">'
        '<p id="history-storage-status" role="status">Loading History page...</p>'
        "<p>JavaScript is required by this experimental reader.</p>"
        '<p><a id="history-storage-download" download="index.html.gz" '
        f'href="data:application/gzip;base64,{encoded}">'
        "Download rendered HTML (gzip)</a></p>"
        + links
        + "</main>"
        f'<script src="{html.escape(script)}" defer></script></body></html>\n'
    ).encode("utf-8")
