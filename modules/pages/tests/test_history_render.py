"""Prove history append renders only the new step and the compact overview."""

import pytest

from forge_dev_tools.pages import history_render


def _record(step: str) -> dict[str, str]:
    return {
        "step": step,
        "snapshot": "a" * 40,
        "source": "b" * 40,
        "evidence": "c" * 40,
        "row": "Scope | passed | 1 | 0 | 0",
    }


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_render_new_history_step_only(tmp_path, monkeypatch, lane):
    projection = tmp_path / "projection"
    step = projection / "content/step0114/_index.md"
    step.parent.mkdir(parents=True)
    step.write_text("New step")
    old = {"step0113": _record("step0113")}
    calls = []

    def stage(site, project, kind):
        assert kind == "history"
        project.mkdir(parents=True)
        (project / "hugo.toml").write_text('baseURL = "https://example.org/forge/"')
        return project

    def hugo(project, content, output, base):
        calls.append(base)
        assert not (content / "step0113").exists()
        overview = (content / "_index.md").read_text()
        assert overview.index("step0114/") < overview.index("step0113/")
        assert "step0091 |" in overview
        for relative in ("index.html", "step0114/index.html"):
            page = output / relative
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text("Rendered page")

    monkeypatch.setattr(history_render, "_stage", stage)
    monkeypatch.setattr(history_render, "_hugo", hugo)
    site = tmp_path / "site"
    config = site / "current/hugo.toml"
    config.parent.mkdir(parents=True)
    config.write_text('baseURL = "https://example.org/forge/"')
    build = tmp_path / "build"
    new = _record("step0114")
    updated = history_render.render_append(
        site, projection, build, lane, old, new
    )
    assert updated == {**old, "step0114": new}
    assert set(old) == {"step0113"}
    prefix = "dev/" if lane == "dev" else ""
    assert calls == [f"https://example.org/forge/{prefix}history/"]
    assert (build / "public/steps/step0114/index.html").is_file()
    assert not (build / "public/history/step0113").exists()
    retry = tmp_path / "retry"
    assert (
        history_render.render_append(
            site, projection, retry, lane, updated, new
        )
        is updated
    )
    assert not retry.exists()
