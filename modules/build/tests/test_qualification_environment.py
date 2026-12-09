"""Test environment identity without starting CAD or creating virtualenvs."""

import importlib.metadata as metadata
import json
from copy import deepcopy

import pytest

from forge_dev_tools import qualification_environment as environment
from forge_dev_tools.source_setup import (
    SOURCE_TOOLING_ID,
    qualification_packages,
    source_path,
)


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


@pytest.mark.parametrize("bad_origin", [False, True])
def test_source_capture_verifies_actual_import_roots(tmp_path, monkeypatch, bad_origin):
    monkeypatch.chdir(tmp_path)
    for key in environment._AMBIENT_KEYS:
        monkeypatch.delenv(key, raising=False)
    for key in environment._RUNNER_KEYS:
        monkeypatch.setenv(key, "a" * 40 if key == "GITHUB_WORKFLOW_SHA" else key)
    packages = qualification_packages(tmp_path)
    for package in packages:
        (package / "src/forge_dev_tools").mkdir(parents=True)
    monkeypatch.setenv("PYTHONPATH", source_path(packages))
    expected = [str(package / "src/forge_dev_tools") for package in packages]

    def inspect(command, *, text):
        if command[1] == "-I":
            distributions = {"pip": {}}
            if command[0] != environment.sys.executable:
                distributions["cbpf"] = {}
            return json.dumps({"distributions": distributions})
        return json.dumps(expected[:-1] if bad_origin else expected)

    monkeypatch.setattr(environment.subprocess, "check_output", inspect)
    captured = environment.capture("dev", "clean")
    assert captured["available"] is not bad_origin
    if not bad_origin:
        assert captured["schema"] == 2
        assert captured["runner"]["tooling_source"] == SOURCE_TOOLING_ID
    monkeypatch.setenv("PYTHONPATH", source_path(packages) + ":/unexpected")
    assert not environment.capture("dev", "clean")["available"]


@pytest.fixture
def squash_environment():
    tested, accepted, base, head, tree = (c * 40 for c in "abcde")
    identity = {
        "version": "3.12.16",
        "platform": "linux-x86_64",
        "implementation": "cpython",
        "executable_sha256": "1" * 64,
        "distributions": {"example": {"version": "1.0", "sha256": "2" * 64}},
    }
    prior = {
        "schema": 1,
        "available": True,
        "runner": {
            "ImageOS": "ubuntu26",
            "ImageVersion": "20261129.15.1",
            "RUNNER_OS": "Linux",
            "RUNNER_ARCH": "X64",
            "GITHUB_WORKFLOW_SHA": tested,
            "kernel": "7.0.0-1020-azure",
            "native_workers": "4",
        },
        "interpreters": {name: deepcopy(identity) for name in ("host", "dev", "clean")},
    }
    current = deepcopy(prior)
    current["runner"]["GITHUB_WORKFLOW_SHA"] = accepted

    def commit(sha, *parents):
        return {
            "sha": sha,
            "tree": {"sha": tree},
            "parents": [{"sha": parent} for parent in parents],
        }

    binding = {
        "tested_commit": commit(tested, base, head),
        "accepted_commit": commit(accepted, base),
        "base_sha": base,
        "head_sha": head,
    }
    return prior, current, binding


def test_squash_environment_allows_only_proven_workflow_sha(squash_environment):
    prior, current, binding = squash_environment
    before = deepcopy((prior, current, binding))
    environment.validate_squash_environment(prior, current, **binding)
    assert (prior, current, binding) == before


def test_source_squash_requires_same_tooling_and_product_boundaries(squash_environment):
    prior, current, binding = squash_environment
    for captured in (prior, current):
        captured["schema"] = 2
        captured["runner"]["tooling_source"] = SOURCE_TOOLING_ID
        for role in ("dev", "clean"):
            captured["interpreters"][role]["distributions"]["cbpf"] = {"version": "0.1"}
    environment.validate_squash_environment(prior, current, **binding)

    current["interpreters"]["dev"]["distributions"]["forge-dev-build"] = {}
    with pytest.raises(ValueError, match="Installed repository tooling"):
        environment.validate_squash_environment(prior, current, **binding)
    del current["interpreters"]["dev"]["distributions"]["forge-dev-build"]
    del current["interpreters"]["clean"]["distributions"]["cbpf"]
    with pytest.raises(ValueError, match="Incorrect installed product boundary"):
        environment.validate_squash_environment(prior, current, **binding)


@pytest.mark.parametrize(
    "change",
    [
        "tree",
        "base",
        "head",
        "reversed_parents",
        "merge_parents",
        "same_revision",
        "invalid_sha",
        "missing_commit",
        "wrong_prior_workflow",
        "wrong_current_workflow",
        "kernel",
        "image",
        "workers",
        "host",
        "dev",
        "clean",
        "missing_interpreter",
        "missing_runner",
        "unavailable",
        "unknown_schema",
        "unexpected_field",
    ],
)
def test_squash_environment_rejects_non_equivalence(squash_environment, change):
    prior, current, binding = squash_environment
    tested = binding["tested_commit"]
    accepted = binding["accepted_commit"]
    if change == "tree":
        accepted["tree"]["sha"] = "f" * 40
    elif change == "base":
        binding["base_sha"] = "f" * 40
    elif change == "head":
        binding["head_sha"] = "f" * 40
    elif change == "reversed_parents":
        tested["parents"].reverse()
    elif change == "merge_parents":
        accepted["parents"] = tested["parents"]
    elif change == "same_revision":
        accepted["sha"] = tested["sha"]
    elif change == "invalid_sha":
        tested["sha"] = "invalid"
    elif change == "missing_commit":
        del tested["tree"]
    elif change == "wrong_prior_workflow":
        prior["runner"]["GITHUB_WORKFLOW_SHA"] = accepted["sha"]
    elif change == "wrong_current_workflow":
        current["runner"]["GITHUB_WORKFLOW_SHA"] = tested["sha"]
    elif change == "kernel":
        current["runner"]["kernel"] = "7.0.0-1018-aws"
    elif change == "image":
        current["runner"]["ImageVersion"] = "different"
    elif change == "workers":
        current["runner"]["native_workers"] = "3"
    elif change in {"host", "dev", "clean"}:
        current["interpreters"][change]["distributions"]["example"]["sha256"] = "3" * 64
    elif change == "missing_interpreter":
        del current["interpreters"]["clean"]
    elif change == "missing_runner":
        del current["runner"]["kernel"]
    elif change == "unavailable":
        current["available"] = False
    elif change == "unknown_schema":
        prior["schema"] = current["schema"] = 2
    else:
        current["unexpected"] = True
    with pytest.raises(ValueError):
        environment.validate_squash_environment(prior, current, **binding)
