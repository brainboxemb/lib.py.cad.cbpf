"""Index published history without scanning tags or rewriting old HTML."""

import json
import subprocess

import pytest

from forge_dev_tools.pages.git_snapshot import stage
from forge_dev_tools.pages.history_bootstrap import bootstrap_index, overview_rows

_OVERVIEW = """<html><table><thead><tr>
<th>Step</th><th>Scope</th><th>Qualification</th><th>Passed</th>
<th>Failed/errors</th><th>Skipped</th></tr></thead><tbody>
<tr><td><a href="step0113/">step0113</a></td><td>Sheet | Plastic</td>
<td>passed (stale)</td><td>12</td><td>0</td><td>1</td></tr>
<tr><td>step0091</td><td>—</td><td>Parked (not accepted)</td>
<td>—</td><td>—</td><td>—</td></tr>
</tbody></table></html>"""


def _git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_bootstrap_retains_exact_existing_pages(tmp_path, lane):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    site = tmp_path / "site"
    prefix = "dev/" if lane == "dev" else ""
    root = site / prefix
    for route in ("history", "steps"):
        step = root / route / "step0113/index.html"
        step.parent.mkdir(parents=True)
        step.write_text("historic page")
        (root / route / "index.html").write_text(_OVERVIEW)
    (root / "index.html").write_text("current")
    parent = stage(repo, site, None, "old publication")
    tree = bootstrap_index(repo, parent, lane)
    for path in (
        "index.html",
        "history/index.html",
        "history/step0113",
        "steps",
    ):
        assert _git(repo, "rev-parse", f"{tree}:{prefix}{path}") == _git(
            repo, "rev-parse", f"{parent}:{prefix}{path}"
        )
    records = json.loads(
        _git(repo, "show", f"{tree}:{prefix}history/.forge-history-records.json")
    )
    assert set(records) == {"step0113"}
    assert records["step0113"]["legacy"] is True
    assert (
        records["step0113"]["row"]
        == "Sheet &#124; Plastic | passed (stale) | 12 | 0 | 1"
    )
    assert bootstrap_index(repo, tree, lane) == tree


def test_overview_rejects_malformed_or_ambiguous_rows():
    assert set(overview_rows(_OVERVIEW)) == {"step0113"}
    with pytest.raises(ValueError, match="Invalid historical overview row"):
        overview_rows(_OVERVIEW.replace("<td>12</td>", ""))
    with pytest.raises(ValueError, match="canonical"):
        overview_rows(_OVERVIEW + _OVERVIEW)
