"""Verify the actual compact historical render in Chromium."""

import base64
import functools
import gzip
import hashlib
import json
import re
import http.server
import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def main(
    public: Path, output: Path, *, storage: bool = False, archive: dict | None = None,
    inline: bool = False
) -> None:
    """Serve the real S113 render and exercise its existing reader controls."""
    output.mkdir(parents=True, exist_ok=True)
    relative = "history/step0113/api/components/"
    assert (public / relative / "index.html").is_file()
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        project = root / "lib.py.cad.cbpf"
        project.mkdir()
        (project / "dev").symlink_to(public.resolve(), target_is_directory=True)
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            origin = f"http://127.0.0.1:{server.server_port}"
            url = f"{origin}/lib.py.cad.cbpf/dev/{relative}"
            try:
                _check_browser(url, origin, output, storage=storage, archive=archive, inline=inline)
            finally:
                server.shutdown()
                thread.join()


def _check_browser(
    url: str, origin: str, output: Path, *, storage: bool, archive: dict | None,
    inline: bool
) -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context(
            viewport={"width": 1600, "height": 1000},
            permissions=["clipboard-read", "clipboard-write"],
        )
        context.route(
            "**/*",
            lambda route: route.continue_()
            if route.request.url.startswith(origin + "/")
            else route.abort(),
        )
        page = context.new_page()
        page.goto(url, wait_until="load")
        page.locator("main#content").wait_for()
        page.wait_for_function("document.readyState === 'complete'")
        sidebar = page.locator("aside.hextra-sidebar-container")
        active = sidebar.locator(".hextra-sidebar-active-item:visible").first
        expect(active).to_be_visible()
        assert active.evaluate("(link) => getComputedStyle(link).display") == "flex"
        assert page.locator('link[href*="history.min."]').evaluate(
            "(link) => Boolean(link.sheet)"
        )
        toggle = sidebar.locator(".hextra-sidebar-collapsible-button:visible").first
        expect(toggle).to_be_visible()
        previous = toggle.get_attribute("aria-expanded")
        assert previous in {"true", "false"}
        toggle.click()
        expect(toggle).to_have_attribute(
            "aria-expanded", "false" if previous == "true" else "true"
        )
        toggle.click()
        expect(toggle).to_have_attribute("aria-expanded", previous)
        toc = page.locator('.hextra-toc a[href^="#"]:visible').first
        fragment = toc.get_attribute("href")
        _follow_heading(page, toc)
        if storage:
            assert fragment
            page.reload(wait_until="load")
            page.locator("main#content").wait_for()
            page.wait_for_function(
                """fragment => {
                    const target = document.getElementById(decodeURIComponent(fragment.slice(1)));
                    if (!target || location.hash !== fragment) return false;
                    const rect = target.getBoundingClientRect();
                    return rect.top >= 0 && rect.top < innerHeight;
                }""",
                arg=fragment,
            )
            assert page.url == url + fragment
        copy = page.locator(".forge-history-copy .hextra-code-copy-btn").first
        expected = copy.evaluate(
            "(button) => button.parentElement.previousElementSibling"
            ".querySelector('code').innerText"
        )
        assert expected.strip()
        copy.click()
        expect(copy).to_have_attribute("aria-label", "Copied!")
        assert page.evaluate("navigator.clipboard.readText()") == expected
        page.screenshot(path=str(output / "desktop.png"))

        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(url, wait_until="load")
        page.locator("main#content").wait_for()
        page.wait_for_function("document.readyState === 'complete'")
        menu = page.locator(".hextra-hamburger-menu")
        expect(menu).to_have_attribute("aria-expanded", "false")
        menu.click()
        expect(menu).to_have_attribute("aria-expanded", "true")
        expect(sidebar).to_have_attribute("aria-hidden", "false")
        heading = sidebar.locator(".forge-history-sidebar-heading:visible").first
        expect(heading).to_be_visible()
        page.screenshot(path=str(output / "mobile-menu.png"))
        _follow_heading(page, heading)
        expect(menu).to_have_attribute("aria-expanded", "false")
        expect(sidebar).to_have_attribute("aria-hidden", "true")
        page.screenshot(path=str(output / "mobile-heading.png"))
        context.close()
        if storage:
            _check_storage_failure(browser, url, archive, inline=inline)
        browser.close()


def _check_storage_failure(browser, url: str, archive: dict | None, *, inline: bool) -> None:
    context = browser.new_context()
    page = context.new_page()

    def corrupt(route):
        response = route.fetch()
        raw = gzip.decompress(response.body())
        changed = bytes([raw[0] ^ 1]) + raw[1:]
        route.fulfill(
            status=200,
            content_type="application/octet-stream",
            body=gzip.compress(changed, mtime=0),
        )

    if inline:
        page.route(url, _corrupt_inline)
    else:
        page.route("**/_history_storage/*.bin", corrupt)
    page.goto(url)
    expect(page.locator("#history-storage-status")).to_contain_text("digest mismatch")
    assert page.locator("main#content").count() == 0
    context.close()
    context = browser.new_context(java_script_enabled=False, accept_downloads=True)
    page = context.new_page()
    page.goto(url)
    expect(
        page.get_by_text("JavaScript is required by this experimental reader.", exact=True)
    ).to_be_visible()
    if archive is None:
        link = page.get_by_role("link", name="Original published HTML source")
        expect(link).to_be_visible()
        assert "/blob/" in (link.get_attribute("href") or "")
    else:
        for name, kind, revision in (
            ("Archived source revision", "tree", archive["source"]),
            ("Archived evidence revision", "tree", archive["evidence"]),
            ("Immutable milestone archive", "commit", archive["snapshot"]),
        ):
            link = page.get_by_role("link", name=name)
            expect(link).to_be_visible()
            assert (link.get_attribute("href") or "").endswith(f"/{kind}/{revision}")
        link = page.get_by_role("link", name="Download rendered HTML (gzip)")
        expect(link).to_be_visible()
        entry = page.locator("#history-storage-entry")
        with page.expect_download() as info:
            link.click()
        raw = gzip.decompress(info.value.path().read_bytes())
        assert len(raw) == int(entry.get_attribute("data-bytes") or "0")
        assert hashlib.sha256(raw).hexdigest() == entry.get_attribute("data-sha256")
    context.close()


def _corrupt_inline(route) -> None:
    source = route.fetch().text()
    pattern = r"data:application/gzip;base64,([A-Za-z0-9+/=]+)"
    match = re.search(pattern, source)
    assert match is not None
    raw = gzip.decompress(base64.b64decode(match[1], validate=True))
    changed = bytes([raw[0] ^ 1]) + raw[1:]
    compressed = gzip.compress(changed, mtime=0)
    encoded = base64.b64encode(compressed).decode("ascii")
    source, count = re.subn(pattern, "data:application/gzip;base64," + encoded, source)
    assert count == 1
    source, count = re.subn(
        r'data-compressed-bytes="\d+"',
        f'data-compressed-bytes="{len(compressed)}"',
        source,
    )
    assert count == 1
    route.fulfill(content_type="text/html; charset=utf-8", body=source)


def _follow_heading(page, link) -> None:
    expect(link).to_be_visible()
    fragment = link.get_attribute("href")
    assert fragment and fragment.startswith("#")
    assert page.evaluate(
        "(fragment) => Boolean(document.getElementById(decodeURIComponent(fragment.slice(1))))",
        fragment,
    )
    link.click()
    assert page.evaluate("location.hash") == fragment


if __name__ == "__main__":
    archive = None
    if "--archive-report" in sys.argv[3:]:
        report = Path(sys.argv[sys.argv.index("--archive-report") + 1])
        archive = json.loads(report.read_text(encoding="utf-8"))["records"][0]
    main(
        Path(sys.argv[1]),
        Path(sys.argv[2]),
        storage="--storage" in sys.argv[3:],
        archive=archive,
        inline="--inline" in sys.argv[3:],
    )
