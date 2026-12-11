"""Compare published original History pages with their exact gzip reconstruction."""

import functools
import http.server
import json
import sys
import tempfile
import threading
from contextlib import contextmanager
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


@contextmanager
def _serve(root: Path, prefix: str):
    with tempfile.TemporaryDirectory() as directory:
        (Path(directory) / prefix.lstrip("/")).symlink_to(
            root.resolve(), target_is_directory=True
        )
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=directory)
        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                yield f"http://127.0.0.1:{server.server_port}"
            finally:
                server.shutdown()
                thread.join()


def _open(page, url):
    page.goto(url, wait_until="load")
    page.locator("main#content").wait_for()
    page.wait_for_function(
        """() => document.readyState === 'complete' &&
        Array.from(document.querySelectorAll('link[rel="stylesheet"]'))
          .every(link => Boolean(link.sheet))"""
    )


def _snapshot(page):
    return page.evaluate(
        """async () => {
            const main = document.querySelector('main#content');
            const hash = new Uint8Array(await crypto.subtle.digest(
                'SHA-256', new TextEncoder().encode(main.innerHTML)
            ));
            return {
                title: document.title,
                path: location.pathname,
                mainDigest: Array.from(hash, b => b.toString(16).padStart(2, '0')).join(''),
                ids: Array.from(main.querySelectorAll('[id]'), node => node.id),
                links: Array.from(main.querySelectorAll('a[href]'), node => node.getAttribute('href')),
                toc: Array.from(document.querySelectorAll('.hextra-toc a[href^="#"]'),
                    node => node.getAttribute('href'))
            };
        }"""
    )


def _deep_reload(page, origin, route, fragment):
    url = origin + route + fragment
    print(f"Deep reload {url}", flush=True)
    page.goto("about:blank")
    _open(page, url)
    page.wait_for_function(
        """fragment => {
            const node = document.getElementById(decodeURIComponent(fragment.slice(1)));
            if (!node || location.hash !== fragment) return false;
            const heading = node.closest('h1,h2,h3,h4,h5,h6') || node;
            const rect = heading.getBoundingClientRect();
            return rect.bottom > 0 && rect.top < innerHeight;
        }""",
        arg=fragment,
    )
    page.reload(wait_until="load")
    page.locator("main#content").wait_for()
    page.wait_for_function(
        """fragment => Boolean(document.getElementById(
            decodeURIComponent(fragment.slice(1)))) && location.hash === fragment""",
        arg=fragment,
    )
    assert page.url == url


def main(sample: Path, output: Path) -> None:
    """Verify both lanes against their exact original browser behavior."""
    report = json.loads((sample / "sample.json").read_text())
    prefix = report["base_path"]
    output.mkdir(parents=True, exist_ok=True)
    results = []
    with (
        _serve(sample / "original", prefix) as original,
        _serve(sample / "gzip", prefix) as compressed,
        sync_playwright() as playwright,
    ):
        browser = playwright.chromium.launch()
        for width in (1440, 390):
            context = browser.new_context(viewport={"width": width, "height": 900})
            context.route(
                "**/*",
                lambda route: route.continue_()
                if route.request.url.startswith((original + "/", compressed + "/"))
                else route.abort(),
            )
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            for path in report["routes"]:
                if width == 390 and not path.endswith(
                    ("step0001/index.html", "step0137/api/components/index.html")
                ):
                    continue
                route = prefix + "/" + path.removesuffix("index.html")
                errors.clear()
                _open(page, original + route)
                baseline = _snapshot(page)
                original_errors = list(errors)
                errors.clear()
                _open(page, compressed + route)
                rebuilt = _snapshot(page)
                assert rebuilt == baseline, (path, width, baseline["mainDigest"], rebuilt["mainDigest"])
                assert set(errors) <= set(original_errors), (path, width, errors)
                assert page.url == compressed + route
                results.append(
                    {
                        "path": path,
                        "width": width,
                        "main_digest": baseline["mainDigest"],
                        "ids": len(baseline["ids"]),
                        "links": len(baseline["links"]),
                        "original_errors": original_errors,
                        "gzip_errors": list(errors),
                    }
                )
                (output / "comparison.json").write_text(
                    json.dumps({"published_sha": report["published_sha"], "results": results}, indent=2)
                    + "\n"
                )
                print(f"Compared {path} at {width}px", flush=True)
                if path.endswith("step0137/api/components/index.html"):
                    assert baseline["toc"]
                    fragment = baseline["toc"][0]
                    for origin in (original, compressed):
                        _deep_reload(page, origin, route, fragment)
                    _open(page, compressed + route)
                    overview = page.locator(
                        'nav.forge-history-nav a[href$="/history/step0137/"]'
                    ).first
                    expect(overview).to_be_visible()
                    overview.click()
                    page.locator("main#content").wait_for()
                    assert page.url == compressed + route.removesuffix("api/components/")
            context.close()
        browser.close()
    (output / "comparison.json").write_text(
        json.dumps({"published_sha": report["published_sha"], "results": results}, indent=2)
        + "\n"
    )
    print(f"Original/gzip browser parity: {len(results)} route/viewport checks", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
