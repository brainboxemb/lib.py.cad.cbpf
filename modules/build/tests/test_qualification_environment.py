"""Test environment identity without starting CAD or creating virtualenvs."""

import importlib.metadata as metadata
import json

import pytest

from forge_dev_tools import qualification_environment as environment


def installed(prefix, content=b"pass\n", version="1.0"):
    site = prefix / "site"
    info = site / "sample-1.0.dist-info"
    info.mkdir(parents=True)
    (site / "sample.py").write_bytes(content)
    (info / "METADATA").write_text(f"Name: Sample\nVersion: {version}\n")
    (info / "direct_url.json").write_text(str(prefix))
    (info / "RECORD").write_text(
        "sample.py,,\nsample-1.0.dist-info/METADATA,,\n"
        "sample-1.0.dist-info/direct_url.json,,\n"
        "sample-1.0.dist-info/RECORD,,\n../../../bin/sample,,\n"
    )
    # RECORD paths are relative to site; use the actual prefix-local script.
    record = info / "RECORD"
    record.write_text(record.read_text().replace("../../../bin", "../bin"))
    script = prefix / "bin/sample"
    script.parent.mkdir()
    script.write_bytes(f"#!{prefix}/bin/python\n".encode() + b"pass\n")
    return list(metadata.distributions(path=[str(site)]))


def test_same_contents_across_different_install_locations(tmp_path):
    one, two = tmp_path / "one", tmp_path / "two"
    a = environment._distributions(installed(one), one)
    b = environment._distributions(installed(two), two)
    assert a == b
    assert a["sample"]["files"] == 3


@pytest.mark.parametrize("change", ["contents", "version", "script"])
def test_changed_installed_contents_change_identity(tmp_path, change):
    one, two = tmp_path / "one", tmp_path / "two"
    a = environment._distributions(installed(one), one)
    distributions = installed(
        two,
        content=b"raise RuntimeError\n" if change == "contents" else b"pass\n",
        version="2.0" if change == "version" else "1.0",
    )
    if change == "script":
        with (two / "bin/sample").open("ab") as stream:
            stream.write(b"raise RuntimeError\n")
    assert a != environment._distributions(distributions, two)


@pytest.mark.parametrize("invalid", ["missing", "duplicate", "outside"])
def test_unverifiable_distributions_are_rejected(tmp_path, invalid):
    prefix = tmp_path / "env"
    distributions = installed(prefix)
    if invalid == "missing":
        (prefix / "site/sample.py").unlink()
    elif invalid == "duplicate":
        distributions += distributions
    else:
        path = prefix / "site/sample.py"
        path.unlink()
        outside = tmp_path / "outside.py"
        outside.write_text("pass\n")
        path.symlink_to(outside)
    with pytest.raises(ValueError):
        environment._distributions(distributions, prefix)


def test_capture_requires_actual_runner_and_all_three_interpreters(monkeypatch):
    for key in environment._AMBIENT_KEYS:
        monkeypatch.delenv(key, raising=False)
    for key in environment._RUNNER_KEYS:
        monkeypatch.setenv(key, "a" * 40 if key == "GITHUB_WORKFLOW_SHA" else key)
    calls = []

    def inspect(command, *, text):
        calls.append(command[0])
        assert command[1] == "-I"
        return json.dumps({"executable": command[0]})

    monkeypatch.setattr(environment.subprocess, "check_output", inspect)
    result = environment.capture("dev", "clean")
    assert result["available"]
    assert calls == [environment.sys.executable, "dev", "clean"]
    assert set(result["interpreters"]) == {"host", "dev", "clean"}
    monkeypatch.delenv("ImageVersion")
    assert not environment.capture("dev", "clean")["available"]
    monkeypatch.setenv("ImageVersion", "new")
    monkeypatch.setenv("PYTEST_ADDOPTS", "-k partial")
    assert not environment.capture("dev", "clean")["available"]
