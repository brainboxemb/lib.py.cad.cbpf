"""Verify the independently rendered landing pages, with real CSS and JS."""

import functools
import http.server
import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def main(
    review: Path, output: Path, lanes: tuple[str, ...] = ("main", "dev", "test")
) -> None:
    """Check the selected landing pages without another Hugo or CAD build."""
    output.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            for lane in lanes:
                if lane not in {"main", "dev", "test"}:
                    raise ValueError("Invalid homepage review lane")
                with tempfile.TemporaryDirectory() as temporary:
                    root = Path(temporary)
                    project = root / "lib.py.cad.cbpf"
                    if lane == "main":
                        target = project
                    else:
                        project.mkdir()
                        target = project / lane
                    target.symlink_to(
                        (review / lane).resolve(), target_is_directory=True
                    )
                    handler = functools.partial(
                        http.server.SimpleHTTPRequestHandler, directory=root
                    )
                    with http.server.ThreadingHTTPServer(
                        ("127.0.0.1", 0), handler
                    ) as server:
                        thread = threading.Thread(
                            target=server.serve_forever, daemon=True
                        )
                        thread.start()
                        origin = f"http://127.0.0.1:{server.server_port}"
                        suffix = "" if lane == "main" else f"{lane}/"
                        try:
                            _check(
                                browser,
                                origin,
                                f"{origin}/lib.py.cad.cbpf/{suffix}",
                                lane,
                                output,
                            )
                        finally:
                            server.shutdown()
                            thread.join()
        finally:
            browser.close()


def _check(browser, origin: str, url: str, lane: str, output: Path) -> None:
    page = browser.new_page(viewport={"width": 1600, "height": 1000})
    try:
        page.route(
            "**/*",
            lambda route: (
                route.continue_()
                if route.request.url.startswith(origin + "/")
                else route.abort()
            ),
        )
        page.goto(url, wait_until="load")
        home = page.locator(f'[data-forge-home="{lane}"]')
        hero = home.locator(".forge-home-hero")
        panel = home.locator("[data-forge-home-info]")
        warning = home.locator("[data-forge-development-warning]")
        navbar = page.locator(".hextra-max-navbar-width")
        expect(home).to_be_visible()
        expect(hero).to_be_visible()
        expect(panel).to_be_visible()
        expect(warning).to_be_visible()
        expect(warning).to_contain_text("CBPF is under active development and testing.")
        expect(warning).to_contain_text("production-readiness claim.")
        expect(warning).to_have_css("background-color", "rgb(169, 37, 37)")
        cards = home.locator(".forge-route-grid")
        if cards.count():
            assert cards.evaluate(
                "(node) => Boolean(node.compareDocumentPosition("
                "document.querySelector('[data-forge-home-info]')) & 4)"
            )
        assert page.locator("h1").count() == 1
        assert page.locator("#content").count() == 1
        if lane == "test":
            expect(hero).to_contain_text("not a stable release")
        else:
            expect(hero).to_contain_text("CBPF")
            expect(panel).to_contain_text("Source revision:")
            expect(panel).to_contain_text("Evidence revision:")
        for route, label in (
            ("api/", "API Reference"),
            ("cheatsheet/", "Cheatsheet"),
            ("examples/", "Examples"),
        ):
            selector = (
                f'.forge-route[href^="steps/"][href$="/{route}"]'
                if lane == "test"
                else f'.forge-route[href="{route}"]'
            )
            card = home.locator(selector)
            action = hero.get_by_role("link", name=label, exact=True)
            if card.count():
                expect(action).to_be_visible()
                target = card.evaluate("(link) => link.href")
                assert target.startswith(url)
                assert action.evaluate("(link) => link.href") == target
            else:
                assert action.count() == 0
        for size, width, height in (
            ("desktop", 1600, 1000),
            ("mobile", 390, 844),
        ):
            page.set_viewport_size({"width": width, "height": height})
            boxes = [node.bounding_box() for node in (navbar, hero, panel, warning)]
            assert all(box is not None for box in boxes)
            assert boxes[3]["y"] + boxes[3]["height"] <= boxes[1]["y"]
            for box in boxes[1:]:
                assert abs(box["x"] - boxes[0]["x"]) < 2, boxes
                assert abs(box["width"] - boxes[0]["width"]) < 2, boxes
            assert page.evaluate(
                "document.documentElement.scrollWidth <= innerWidth + 1"
            ), f"{lane} {size} horizontal overflow"
            for theme in ("light", "dark"):
                page.evaluate(
                    "(dark) => document.documentElement.classList.toggle('dark', dark)",
                    theme == "dark",
                )
                if size == "mobile":
                    menu = navbar.get_by_role("button", name="Menu", exact=True)
                    expect(menu).to_be_visible()
                    expect(menu).to_have_css(
                        "color",
                        "rgb(230, 238, 249)" if theme == "dark" else "rgb(24, 34, 53)",
                    )
                page.screenshot(
                    path=str(output / f"home-{lane}-{size}-{theme}.png"),
                    animations="disabled",
                )
    finally:
        page.close()


if __name__ == "__main__":
    main(
        Path(sys.argv[1]),
        Path(sys.argv[2]),
        tuple(sys.argv[3:]) or ("main", "dev", "test"),
    )
