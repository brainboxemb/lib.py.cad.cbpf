"""Check the real rendered workspace, not a synthetic browser page."""

import contextlib
import functools
import hashlib
import http.server
import json
import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def main(public: Path, output: Path, fixture: Path) -> None:
    """Check desktop/mobile navigation, persistence and static fallback."""
    output.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((fixture / "manifest.json").read_text(encoding="utf-8"))
    preview = (fixture / "preview.png").read_bytes()
    assert hashlib.sha256(preview).hexdigest() == manifest["preview_sha256"]
    relative = manifest["example"]
    assert (public / relative / "index.html").is_file()
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        # Match the GitHub project Pages base path without a remote server.
        (root / "lib.py.cad.cbpf").symlink_to(
            public.resolve(), target_is_directory=True
        )
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            origin = f"http://127.0.0.1:{server.server_port}"
            url = f"{origin}/lib.py.cad.cbpf/{relative}"
            try:
                _check_browser(
                    url, origin, root / "profile", output, manifest["preview_url"], preview
                )
            finally:
                server.shutdown()
                thread.join()


def _check_browser(
    url: str, origin: str, profile: Path, output: Path, preview_url: str, preview: bytes
) -> None:
    def route_request(route):
        if route.request.url == preview_url:
            route.fulfill(status=200, content_type="image/png", body=preview)
        elif route.request.url.startswith(origin + "/"):
            route.continue_()
        else:
            route.abort()

    with sync_playwright() as playwright:
        def launch():
            context = playwright.chromium.launch_persistent_context(
                profile, viewport={"width": 1600, "height": 1000}
            )
            # Serve the exact pinned native image from the render job, not a mock.
            context.route("**/*", route_request)
            return context

        with contextlib.closing(launch()) as context:
            page = context.pages[0]
            page.goto(url, wait_until="domcontentloaded")
            divider = page.locator("[data-forge-divider]")
            expect(divider).to_be_visible()
            page.wait_for_function(
                "() => document.querySelector('.forge-example-preview img').naturalWidth > 0"
            )
            page.screenshot(path=str(output / "desktop-model.png"))
            panes = page.locator(".forge-workspace-pane")
            left, right = panes.nth(0), panes.nth(1)
            assert left.bounding_box()["x"] < right.bounding_box()["x"]
            assert abs(left.bounding_box()["y"] - right.bounding_box()["y"]) < 3
            divider.focus()
            divider.press("Home")
            divider.press("ArrowRight")
            expect(divider).to_have_attribute("aria-valuenow", "27")
            divider.press("End")
            expect(divider).to_have_attribute("aria-valuenow", "75")
            divider.press("Home")
            for _ in range(10):
                divider.press("ArrowRight")
            expect(divider).to_have_attribute("aria-valuenow", "45")
            box = divider.bounding_box()
            assert box is not None
            x, y = box["x"] + box["width"] / 2, box["y"] + 20
            page.mouse.move(x, y)
            page.mouse.down()
            page.mouse.move(x + 70, y, steps=5)
            page.mouse.up()
            assert int(divider.get_attribute("aria-valuenow")) > 45
            divider.press("Home")
            for _ in range(10):
                divider.press("ArrowRight")

            select = page.locator("#forge-related-select")
            expect(select).to_be_visible()
            options = select.locator("option").evaluate_all(
                "(options) => options.map(option => option.value).filter(Boolean)"
            )
            assert len(options) >= 2, options
            spec = next(value for value in options if value.startswith("example-spec-"))
            ver = next(value for value in options if value.startswith("example-ver-"))
            left.evaluate("(pane) => { pane.scrollTop = 80; }")
            left_scroll = left.evaluate("(pane) => pane.scrollTop")
            assert left_scroll > 0, "Selected model must exercise actual scrolling"
            select.select_option(options[0])
            assert page.evaluate("location.hash") == "#" + options[0]
            select.select_option(options[-1])
            assert page.evaluate("location.hash") == "#" + options[-1]
            assert left.evaluate("(pane) => pane.scrollTop") == left_scroll
            assert page.locator(f'[id="{options[-1]}"]').evaluate(
                "(record) => record.open"
            )
            page.go_back()
            expect(select).to_have_value(options[0])
            page.go_forward()
            expect(select).to_have_value(options[-1])
            spec_link = right.locator("[data-forge-record-link]").first
            assert spec_link.count() == 1
            target = spec_link.get_attribute("href").removeprefix("#")
            spec_link.click()
            expect(select).to_have_value(target)
            assert left.evaluate("(pane) => pane.scrollTop") == left_scroll
            select.select_option(options[-1])
            primary = page.locator("#forge-primary-select")
            expect(primary).to_be_visible()
            right_scroll = right.evaluate("(pane) => pane.scrollTop")
            primary.select_option(options[0])
            expect(primary).to_have_value(options[0])
            expect(select).to_have_value(options[-1])
            assert right.evaluate("(pane) => pane.scrollTop") == right_scroll
            expect(left.locator("[data-forge-model-content]")).not_to_be_visible()
            expect(left.locator("[data-forge-primary-record]")).to_be_visible()
            assert page.evaluate(
                "new URL(location.href).searchParams.get('left')"
            ) == options[0]
            assert page.locator(f'[id="{options[0]}"]').count() == 1
            primary.select_option("")
            assert left.evaluate("(pane) => pane.scrollTop") == left_scroll
            assert right.evaluate("(pane) => pane.scrollTop") == right_scroll
            page.go_back()
            expect(primary).to_have_value(options[0])
            page.go_forward()
            expect(primary).to_have_value("")
            primary.select_option(options[0])
            page.reload(wait_until="domcontentloaded")
            expect(primary).to_have_value(options[0])
            expect(select).to_have_value(options[-1])
            primary.select_option("")
            page.screenshot(path=str(output / "desktop.png"))
            primary.select_option(spec)
            select.select_option(ver)
            expect(primary).to_have_value(spec)
            expect(select).to_have_value(ver)
            page.screenshot(path=str(output / "desktop-records.png"))

        # Reopening the browser with the same profile exercises real storage.
        with contextlib.closing(launch()) as context:
            page = context.pages[0]
            page.goto(url, wait_until="domcontentloaded")
            divider = page.locator("[data-forge-divider]")
            expect(divider).to_have_attribute("aria-valuenow", "45")
            page.set_viewport_size({"width": 390, "height": 844})
            panes = page.locator(".forge-workspace-pane")
            first, second = panes.nth(0).bounding_box(), panes.nth(1).bounding_box()
            assert second["y"] > first["y"] + first["height"] - 2
            assert abs(second["x"] - first["x"]) < 3
            expect(divider).not_to_be_visible()
            page.screenshot(path=str(output / "mobile.png"))
            panes.nth(1).scroll_into_view_if_needed()
            page.screenshot(path=str(output / "mobile-related.png"))

        browser = playwright.chromium.launch()
        try:
            page = browser.new_page(java_script_enabled=False)
            page.route("**/*", route_request)
            page.goto(url, wait_until="domcontentloaded")
            assert page.locator(".forge-workspace-pane").count() == 2
            assert page.locator("[data-example-verification]").count() > 0
            expect(page.get_by_role("link", name="Open normal example page")).to_be_visible()
            expect(page.locator("[data-forge-record-picker]")).not_to_be_visible()
            expect(page.locator("[data-forge-primary-picker]")).not_to_be_visible()
            expect(page.locator("[data-forge-model-content]")).to_be_visible()
        finally:
            browser.close()


def check_api_reader(public: Path, output: Path) -> None:
    """Review the actual proposed API, not the accepted base-lane inventory."""
    root = public / "candidate-specification-preview" / "api"
    assert (root / "index.html").is_file()
    with tempfile.TemporaryDirectory() as temporary:
        server_root = Path(temporary)
        (server_root / "lib.py.cad.cbpf").symlink_to(
            public.resolve(), target_is_directory=True
        )
        handler = functools.partial(
            http.server.SimpleHTTPRequestHandler, directory=server_root
        )
        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            origin = f"http://127.0.0.1:{server.server_port}"
            url = f"{origin}/lib.py.cad.cbpf/candidate-specification-preview/api/"
            try:
                _check_api_pages(origin, url, output)
            finally:
                server.shutdown()
                thread.join()


def _check_api_navigation_alignment(page, url: str) -> None:
    """The desktop TOC must not move or resize the reading column."""
    for width in (390, 768, 1024, 1279, 1280, 1440, 1600, 1920):
        page.set_viewport_size({"width": width, "height": 1000})
        positions = []
        for category in ("", "shape3d/", "geometry/axis/", "../cheatsheet/"):
            response = page.goto(url + category, wait_until="load")
            assert response is not None and response.ok, f"Missing API route: {category}"
            positions.append(
                page.locator("main .content").evaluate(
                    """element => {
                        const rect = element.getBoundingClientRect();
                        const toc = document.querySelector(".hextra-toc");
                        const sidebar = document.querySelector(".hextra-sidebar-container");
                        return [
                            rect.x, rect.width, toc.getBoundingClientRect().width,
                            sidebar.getBoundingClientRect().width,
                        ];
                    }"""
                )
            )
        landing, *details = positions
        for detail in details:
            assert all(abs(a - b) <= 1 for a, b in zip(landing, detail)), (
                f"API navigation shifts the reading column at {width}px: "
                f"{landing} versus {detail}"
            )
        assert (landing[2] > 0) == (width >= 1280)


def _check_specification_navigation(page, url: str, output: Path) -> None:
    """Follow actual forward and reverse verification links in both views."""
    page.set_viewport_size({"width": 1600, "height": 1000})
    root = url.removesuffix("api/") + "specifications/"
    for name, path in (
        ("family", "features/boolean-join-edges/"),
        ("chapter", "solid-modeling/"),
    ):
        page.goto(root + path, wait_until="load")
        spec = page.locator("#spec-joinedge-intent")
        record = page.locator("#ver-joinedge-native-fillet")
        expect(spec).to_be_visible()
        if name == "chapter":
            expect(spec.locator("p").nth(1)).to_have_css("font-weight", "400")
            expect(spec.locator("strong").first).to_have_css("font-weight", "700")
        expect(record).to_have_count(1)
        link = page.locator('a[href="#ver-joinedge-native-fillet"]').first
        expect(link).to_be_visible()
        link.click()
        expect(record).to_be_visible()
        assert page.evaluate("location.hash") == "#ver-joinedge-native-fillet"
        disclosure = record.locator("xpath=..")
        expect(disclosure).to_have_js_property("open", True)
        summary = disclosure.locator("summary")
        navbar = page.locator("nav.hextra-max-navbar-width")
        expect(summary).to_be_in_viewport()
        assert summary.bounding_box()["y"] >= (
            navbar.bounding_box()["y"] + navbar.bounding_box()["height"]
        )
        expect(record.get_by_text("Acceptance criteria", exact=True)).to_be_visible()
        expect(
            record.get_by_text("100 × h + 520 + 2 × (1 - pi/4) × 0.8^2 × 16")
        ).to_be_visible()
        source = record.locator('a[href*="/blob/"]').first
        expect(source).to_be_visible()
        revision = source.get_attribute("href").split("/blob/", 1)[1].split("/", 1)[0]
        assert len(revision) == 40 and all(c in "0123456789abcdef" for c in revision)
        page.screenshot(path=str(output / f"specification-{name}-verification.png"))
        back = record.locator('a[href="#spec-joinedge-intent"]')
        expect(back).to_be_visible()
        back.click()
        expect(spec).to_be_visible()
        assert page.evaluate("location.hash") == "#spec-joinedge-intent"


def _check_api_pages(origin: str, url: str, output: Path) -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            page.route(
                "**/*",
                lambda route: (
                    route.continue_()
                    if route.request.url.startswith(origin + "/")
                    else route.abort()
                ),
            )
            _check_specification_navigation(page, url, output)
            _check_api_navigation_alignment(page, url)
            for size, width, height in (
                ("desktop", 1600, 1000),
                ("mobile", 390, 844),
            ):
                page.set_viewport_size({"width": width, "height": height})
                for theme in ("light", "dark"):
                    for category in ("", "primitives3d/", "features/", "components/"):
                        page.goto(url + category, wait_until="load")
                        page.evaluate(
                            "(dark) => document.documentElement.classList.toggle('dark', dark)",
                            theme == "dark",
                        )
                        content = page.locator(".content").filter(
                            has=page.locator("#forge-api-reference-marker")
                        )
                        expect(content).to_be_visible()
                        assert page.locator("h1").count() == 1
                        assert page.evaluate(
                            "document.documentElement.scrollWidth <= innerWidth + 1"
                        ), f"{category} {size} {theme} horizontal overflow"
                        label = category.rstrip("/") or "index"
                        if not category:
                            grid = content.locator(".forge-api-categories")
                            expect(grid).to_have_css("display", "grid")
                            groups = grid.locator(".forge-api-category")
                            assert groups.count() == 5
                            card = grid.locator("li > a").first
                            expect(card).to_be_visible()
                            expect(card).to_have_css("display", "block")
                            index_link = content.get_by_role(
                                "link", name="Complete operation index", exact=True
                            )
                            expect(index_link).to_be_visible()
                            assert content.locator(
                                "ul li > a[href='primitives3d/']"
                            ).count() == 1
                            if size == "desktop":
                                expect(page.locator(".hextra-toc")).not_to_be_visible()
                                expect(page.locator(".hextra-sidebar-container")).to_be_visible()
                                panel = grid.bounding_box()
                                assert panel is not None
                                assert panel["y"] + panel["height"] < height
                                entries = content.locator(
                                    "ul:has(> li > .forge-contract-anchor)"
                                ).first
                                expect(entries).to_have_css("column-count", "2")
                            else:
                                first = groups.nth(0).bounding_box()
                                second = groups.nth(1).bounding_box()
                                assert first is not None and second is not None
                                assert second["y"] >= first["y"] + first["height"]
                        else:
                            heading = content.locator("h4").first
                            expect(heading).to_be_visible()
                            expect(heading).to_have_css("border-left-width", "3px")
                            assert content.locator(".hextra-code-block").count() > 0
                            expect(content.locator("table").first).to_be_visible()
                            box = heading.bounding_box()
                            assert box is not None and box["y"] < height
                            signature = content.locator(
                                ".hextra-code-block:has(+ table) pre"
                            ).first
                            expect(signature).to_be_visible()
                            expect(signature).to_have_css("border-left-width", "3px")
                            examples = content.locator(".forge-details").filter(
                                has=page.get_by_text("Complete examples", exact=True)
                            ).first
                            expect(examples).to_have_js_property("open", False)
                            examples.locator("summary").click()
                            expect(examples.locator("pre").first).to_be_visible()
                            examples.locator("summary").click()
                            expect(examples).to_have_js_property("open", False)
                            support = content.locator(".forge-details").filter(
                                has=page.get_by_text(
                                    "Support and verification", exact=True
                                )
                            ).first
                            expect(support).to_have_js_property("open", False)
                            expect(support.locator("summary")).to_have_text(
                                "Support and verification"
                            )
                            # Keep the reading view at the beginning for the
                            # screenshot; verify the disclosure separately.
                            support.locator("summary").click()
                            expect(support).to_have_js_property("open", True)
                            expect(support.locator("table")).to_be_visible()
                            support.locator("summary").click()
                            page.evaluate("window.scrollTo(0, 0)")
                        page.screenshot(
                            path=str(output / f"api-{label}-{size}-{theme}.png"),
                            animations="disabled",
                        )
        finally:
            browser.close()


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
    if len(sys.argv) > 4:
        check_api_reader(Path(sys.argv[4]), Path(sys.argv[2]))
