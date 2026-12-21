import json
import os
import sys
from pathlib import Path
from threading import Event, Thread

import pytest

from forge_dev_tools.checks import Check, CheckResult, CheckRunner
from forge_dev_tools.qualification_plan import build_checks
from forge_dev_tools.qualification_report import write_job_summary
from forge_dev_tools.runner import run
from forge_dev_tools.selection import RunSelection
from forge_dev_tools.source_setup import qualification_packages, source_path


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_check_failure_strategy(tmp_path: Path, strategy: str) -> None:
    fail = (sys.executable, "-c", "raise SystemExit(4)")
    succeed = (sys.executable, "-c", "print('independent evidence')")
    checks = [
        Check("bad", "static", fail),
        Check("dependent", "unit", succeed, ("bad",)),
        Check("independent", "docs", succeed),
    ]
    runner = CheckRunner(strategy, tmp_path, dict(os.environ))
    result = runner.run(checks)
    assert result["bad"].status == "failed"
    assert result["bad"].duration_seconds > 0
    assert (tmp_path / "bad.log").exists()
    if strategy == "fail-fast":
        assert result["dependent"].status == "not_run"
        assert result["independent"].status == "not_run"
    else:
        assert result["dependent"].status == "blocked"
        assert "bad" in result["dependent"].reason
        assert result["independent"].status == "passed"
        assert "independent evidence" in (tmp_path / "independent.log").read_text(
            encoding="utf-8"
        )


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_step_failure_strategy(tmp_path, monkeypatch, strategy):
    calls = []

    def step(root, name, layers, selection, source, branch, stopped, runtime_cache):
        calls.append((name, stopped))
        status = "not_run" if stopped else "failed" if name == "step0001" else "passed"
        return {"step": name, "layer_status": {"unit": status}, "result": status}

    monkeypatch.setattr("forge_dev_tools.runner.run_step", step)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    selection = RunSelection(
        {"step0001": ["unit"], "step0002": ["unit"]},
        strategy,
        "explicit",
        "all-steps",
    )
    assert not run(tmp_path, selection, "test-sha", "dev")
    assert calls == [("step0001", False), ("step0002", strategy == "fail-fast")]
    summary = json.loads(
        (tmp_path / "build/regression-summary.json").read_text(encoding="utf-8")
    )
    assert summary["result"] == "failed"
    assert summary["steps"][1]["result"] == (
        "not_run" if strategy == "fail-fast" else "passed"
    )


def test_integration_discovers_modules_and_excludes_separate_docs_gate(tmp_path):
    step = tmp_path / "step0029"
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["integration", "docs"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    integration = next(check for check in checks if check.name == "integration")
    docs = next(check for check in checks if check.name == "api_validate")
    assert str(step / "tests/integration") in integration.command
    assert f"--ignore={step / 'tests/integration/test_docs.py'}" in integration.command
    assert str(step / "tests/integration/test_docs.py") in docs.command
    assert str(step / "tests/integration/test_example.py") not in integration.command


def test_independent_read_only_check_can_overlap(tmp_path, monkeypatch):
    running = Event()
    release = Event()
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        if check.name == "architecture":
            running.set()
            assert release.wait(5), "Foreground check never started"
            return CheckResult("failed")
        assert running.wait(5), "Architecture check never started"
        release.set()
        return CheckResult("passed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(
        [
            Check("architecture", "static", (), overlap=True),
            Check("backend", "backend", ()),
            Check("dependent", "docs", (), ("architecture",)),
        ]
    )
    assert list(result) == ["architecture", "backend", "dependent"]
    assert result["architecture"].status == "failed"
    assert result["backend"].status == "passed"
    assert result["dependent"].status == "blocked"


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_background_failure_controls_future_dispatch(tmp_path, monkeypatch, strategy):
    runner = CheckRunner(strategy, tmp_path, dict(os.environ))
    background_started = Event()
    foreground_started = Event()
    calls = []

    def execute(check):
        calls.append(check.name)
        if check.name == "background":
            background_started.set()
            assert foreground_started.wait(5)
            return CheckResult("failed")
        if check.name == "foreground":
            assert background_started.wait(5)
            foreground_started.set()
        return CheckResult("passed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(
        [
            Check("background", "static", (), overlap=True),
            Check("foreground", "unit", ()),
            Check("dependent", "setup", (), ("background",)),
            Check("independent", "docs", (), overlap=True),
        ]
    )
    assert result["background"].status == "failed"
    assert result["foreground"].status == "passed"
    if strategy == "fail-fast":
        assert set(calls) == {"background", "foreground"}
        assert result["dependent"].status == "not_run"
        assert result["independent"].status == "not_run"
    else:
        assert result["dependent"].status == "blocked"
        assert result["independent"].status == "passed"


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_background_slot_does_not_queue_after_failure(tmp_path, monkeypatch, strategy):
    runner = CheckRunner(strategy, tmp_path, dict(os.environ))
    calls = []

    def execute(check):
        calls.append(check.name)
        return CheckResult("failed" if check.name == "first" else "passed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(
        [
            Check("first", "static", (), overlap=True),
            Check("second", "static", (), overlap=True),
        ]
    )
    assert result["first"].status == "failed"
    if strategy == "fail-fast":
        assert calls == ["first"]
        assert result["second"].status == "not_run"
    else:
        assert calls == ["first", "second"]
        assert result["second"].status == "passed"


def test_foreground_failure_retains_in_flight_background_result(tmp_path, monkeypatch):
    runner = CheckRunner("fail-fast", tmp_path, dict(os.environ))
    started = Event()
    release = Event()

    def execute(check):
        if check.name == "background":
            started.set()
            assert release.wait(5)
            return CheckResult("passed")
        assert check.name == "foreground"
        assert started.wait(5)
        release.set()
        return CheckResult("failed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(
        [
            Check("background", "static", (), overlap=True),
            Check("foreground", "unit", ()),
            Check("later", "backend", (), ("background",)),
        ]
    )
    assert result["background"].status == "passed"
    assert result["foreground"].status == "failed"
    assert result["later"].status == "not_run"


def test_pre_stopped_graph_dispatches_nothing(tmp_path, monkeypatch):
    runner = CheckRunner("fail-fast", tmp_path, dict(os.environ))

    def execute(check):
        pytest.fail(f"Unexpected dispatch: {check.name}")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run([Check("background", "static", (), overlap=True)], stopped=True)
    assert result["background"].status == "not_run"


def test_invalid_graph_does_not_launch_background_check(tmp_path, monkeypatch):
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        pytest.fail(f"Invalid graph launched {check.name}")

    monkeypatch.setattr(runner, "_execute", execute)
    with pytest.raises(ValueError, match="Invalid check graph"):
        runner.run(
            [
                Check("architecture", "static", (), overlap=True),
                Check("backend", "backend", (), ("missing",)),
            ]
        )


def test_check_output_is_visible_before_process_exits(tmp_path, monkeypatch):
    """Prove console and retained log are updated while the child is alive."""
    release = tmp_path / "release"
    ready = Event()
    messages = []
    results = []

    def observe(*args, **kwargs):
        message = str(args[0])
        messages.append(message)
        if message == "[backend] native progress\n":
            ready.set()

    monkeypatch.setattr("builtins.print", observe)
    script = (
        "import pathlib, sys, time\n"
        "print('native progress')\n"
        f"release = pathlib.Path({str(release)!r})\n"
        "deadline = time.monotonic() + 10\n"
        "while not release.exists() and time.monotonic() < deadline:\n"
        "    time.sleep(0.01)\n"
        "assert release.exists()\n"
        "print('native diagnostic', file=sys.stderr)\n"
        "raise SystemExit(4)\n"
    )
    runner = CheckRunner("fail-fast", tmp_path, dict(os.environ))
    check = Check("backend", "backend", (sys.executable, "-c", script))
    thread = Thread(target=lambda: results.append(runner.run([check])))
    thread.start()
    try:
        assert ready.wait(5), "Console output was not streamed"
        assert thread.is_alive()
        assert "native progress\n" in (tmp_path / "backend.log").read_text()
    finally:
        release.touch()
        thread.join(12)
    assert not thread.is_alive()
    assert results[0]["backend"].status == "failed"
    assert results[0]["backend"].reason == "Exit status 4"
    assert "[backend] native diagnostic\n" in messages
    assert any(line.startswith("Finished backend: failed (") for line in messages)
    assert "native diagnostic\n" in (tmp_path / "backend.log").read_text()


def test_docs_only_is_source_only_and_never_initializes_runtime(tmp_path):
    step = tmp_path / "step0080"
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["docs"],
        tmp_path / "dev",
        tmp_path / "clean",
        "fail-fast",
        tmp_path / "runtime",
        complete_docs=False,
    )
    assert [check.name for check in checks] == ["api_preflight"]


def test_docs_preflight_blocks_native_and_preserves_full_evidence_gate(
    tmp_path, monkeypatch
):
    step = tmp_path / "step0080"
    contract = step / "tests/integration/test_docs_contract.py"
    contract.parent.mkdir(parents=True)
    contract.touch()
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static", "unit", "integration", "docs", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    names = [check.name for check in checks]
    assert names.index("api_preflight") < names.index("dev_env")
    assert names.index("api_contract") < names.index("runtime_health")
    assert names.index("api_generate") > names.index("backend")
    assert names.index("api_validate") > names.index("api_generate")
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        return CheckResult("failed" if check.name == "api_preflight" else "passed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(checks)
    assert result["runtime_health"].status == "blocked"
    assert result["backend"].status == "blocked"
    assert result["api_validate"].status == "blocked"
    assert result["unit"].status == "passed"


def test_static_inventory_validates_only_selected_api_owner(tmp_path):
    for name in ("step0079", "step0080"):
        (tmp_path / name / "api/modeling").mkdir(parents=True)
    (tmp_path / "step0000").mkdir()
    step = tmp_path / "step0080"
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    by_name = {check.name: check for check in checks}
    assert str(step / "tests/static") in by_name["architecture"].command
    assert str(tmp_path / "tools/tests") not in by_name["architecture"].command
    module = tmp_path / "tools/tests/test_api_contracts.py"
    assert f"--ignore={module}" in by_name["tooling_tests"].command
    active = by_name["active_api_contract"]
    assert f"{module}::test_real_contracts_and_bindings[step0080]" in active.command
    assert active.layer == "static"
    assert not active.overlap
    assert {"active_api_contract", "architecture", "tooling_tests"} <= set(
        by_name["runtime_health"].needs
    )
    assert "historical_api_contracts" not in by_name


def test_no_contract_does_not_validate_unselected_owners(tmp_path):
    (tmp_path / "step0001/api/modeling").mkdir(parents=True)
    step = tmp_path / "step0002"
    step.mkdir()
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static"],
        tmp_path / "dev",
        tmp_path / "clean",
        "fail-fast",
        tmp_path / "runtime",
    )
    by_name = {check.name: check for check in checks}
    assert "active_api_contract" not in by_name
    assert "historical_api_contracts" not in by_name


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_clean_setup_order_preserves_independent_install_and_runtime_gate(
    tmp_path, strategy
):
    step = tmp_path / "step0080"
    (step / "api/modeling").mkdir(parents=True)
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static", "unit", "integration", "docs", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        strategy,
        tmp_path / "runtime",
    )
    names = [check.name for check in checks]
    by_name = {check.name: check for check in checks}
    assert by_name["clean_install"].needs == ("clean_env", "dev_install")
    assert set(by_name["integration"].needs) == {"dev_install", "clean_install"}
    assert "clean_install" in by_name["api_examples"].needs
    assert {"integration", "api_examples", "unit", "types"} <= set(
        by_name["runtime_health"].needs
    )
    assert by_name["clean_env"].overlap and by_name["clean_install"].overlap
    assert names.index("clean_env") < names.index("dev_install")
    assert names.index("dev_install") < names.index("clean_install")
    assert names.index("clean_install") < names.index("types")


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_clean_preparation_overlaps_only_independent_work(
    tmp_path, monkeypatch, strategy
):
    checks = build_checks(
        tmp_path,
        tmp_path / "step0080",
        tmp_path / "output",
        ["static", "integration", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        strategy,
        tmp_path / "runtime",
    )
    runner = CheckRunner(strategy, tmp_path, dict(os.environ))
    clean_started = Event()
    dev_installed = Event()
    clean_install_started = Event()
    source_checked = Event()

    def execute(check):
        if check.name == "clean_env":
            clean_started.set()
            assert dev_installed.wait(5)
        elif check.name == "dev_install":
            assert clean_started.wait(5)
            dev_installed.set()
        elif check.name == "clean_install":
            assert dev_installed.is_set()
            clean_install_started.set()
            assert source_checked.wait(5)
        elif check.name == "types":
            assert clean_install_started.wait(5)
            source_checked.set()
        return CheckResult("passed")

    monkeypatch.setattr(runner, "_execute", execute)
    assert all(result.status == "passed" for result in runner.run(checks).values())


def test_clean_install_failure_blocks_integration_and_native(tmp_path, monkeypatch):
    checks = build_checks(
        tmp_path,
        tmp_path / "step0080",
        tmp_path / "output",
        ["static", "integration", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        return CheckResult("failed" if check.name == "clean_install" else "passed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(checks)
    assert result["types"].status == "passed"
    assert result["integration"].status == "blocked"
    assert result["runtime_health"].status == "blocked"
    assert result["backend"].status == "blocked"


@pytest.mark.parametrize("reused", [False, True])
def test_qualification_summary_retains_original_check_timings(
    tmp_path, monkeypatch, capsys, reused
):
    """Reuse must report provenance without changing original evidence."""
    destination = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(destination))
    summary = {
        "mode": "qualification",
        "result": "passed",
        "run_strategy": "continue-on-error",
        "strategy_source": "default",
        "duration_seconds": 216.2,
        "steps": [
            {
                "step": "step0121",
                "layer_status": {"backend": "passed"},
                "result": "passed",
                "checks": {"backend": {"status": "passed", "duration_seconds": 100.0}},
                "check_plan": {"backend": {"layer": "backend"}},
            }
        ],
    }
    original = json.dumps(summary)
    receipt = {"run_id": 123, "validation_seconds": 37.54}
    write_job_summary(summary, reuse=receipt if reused else None)
    report = destination.read_text(encoding="utf-8")
    assert report == capsys.readouterr().out
    assert "| backend | backend | passed | 100.0 |" in report
    if reused:
        assert "Reused exact qualification from run 123." in report
        assert "Validation duration: 37.5 seconds" in report
        assert "Original execution duration: 216.2 seconds" in report
        assert "No tests re-executed." in report
    else:
        assert "Duration: 216.2 seconds" in report
        assert "Validation duration" not in report
    assert json.dumps(summary) == original


@pytest.mark.parametrize("modern", [False, True])
def test_qualification_excludes_publication_packages(tmp_path, modern):
    """Retain static coverage but keep publication owners out of qualification."""
    if modern:
        (tmp_path / "modules/build").mkdir(parents=True)
    checks = build_checks(
        tmp_path,
        tmp_path,
        tmp_path / "output",
        ["static"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    by_name = {check.name: check for check in checks}
    tooling = by_name["tooling_tests"].command
    installation = by_name["dev_install"].command
    if modern:
        for name in ("pages", "archive"):
            package = tmp_path / "modules" / name
            assert str(package / "tests") not in tooling
            assert str(package) not in installation
            assert str(package / "tests") in by_name["lint"].command
            assert str(package / "src") in by_name["types"].command
        for name in ("common", "verification", "documentation", "build"):
            package = tmp_path / "modules" / name
            assert str(package / "tests") in tooling
            assert str(package) in installation
    else:
        assert str(tmp_path / "tools/tests") in tooling
        assert str(tmp_path / "tools") in installation


def test_source_tooling_preserves_product_installations(tmp_path, monkeypatch):
    """The source route installs external tooling and the product, not tooling wheels."""
    packages = qualification_packages(tmp_path)
    for package in packages:
        (package / "src").mkdir(parents=True)
    monkeypatch.setenv("PYTHONPATH", source_path(packages))
    checks = build_checks(
        tmp_path,
        tmp_path,
        tmp_path / "output",
        ["static", "integration"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    by_name = {check.name: check for check in checks}
    command = by_name["dev_install"].command
    assert command[1:5] == (
        "-I",
        str(tmp_path / "modules/common/src/forge_dev_tools/source_setup.py"),
        "--product",
        str(tmp_path),
    )
    assert command[5:] == tuple(map(str, packages))
    assert by_name["clean_install"].command[1:] == (
        "-I",
        "-m",
        "pip",
        "install",
        str(tmp_path),
    )
    assert by_name["clean_install"].needs == ("clean_env", "dev_install")
    assert set(by_name["integration"].needs) == {"dev_install", "clean_install"}


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_modern_tooling_overlap_preserves_native_failure_barrier(
    tmp_path, monkeypatch, strategy
):
    """Tooling can overlap unit tests, but a failed suite blocks CAD."""
    (tmp_path / "modules/build").mkdir(parents=True)
    checks = build_checks(
        tmp_path,
        tmp_path,
        tmp_path / "output",
        ["static", "unit", "integration", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        strategy,
        tmp_path / "runtime",
    )
    by_name = {check.name: check for check in checks}
    assert by_name["tooling_tests"].overlap
    assert "tooling_tests" in by_name["runtime_health"].needs
    runner = CheckRunner(strategy, tmp_path, dict(os.environ))
    tooling_started = Event()
    unit_started = Event()

    def execute(check):
        if check.name == "tooling_tests":
            tooling_started.set()
            assert unit_started.wait(5)
            return CheckResult("failed")
        if check.name == "unit":
            assert tooling_started.wait(5)
            unit_started.set()
        assert check.name not in {"runtime_health", "backend"}
        return CheckResult("passed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(checks)
    assert result["tooling_tests"].status == "failed"
    assert result["unit"].status == "passed"
    blocked = "blocked" if strategy == "continue-on-error" else "not_run"
    assert result["runtime_health"].status == blocked
    assert result["backend"].status == blocked


@pytest.mark.parametrize(
    "layers, first, second",
    [
        (["static", "unit", "docs", "integration", "backend"], "lint", "unit"),
        (["unit", "docs", "static", "integration", "backend"], "unit", "lint"),
        (["docs", "integration", "unit", "static", "backend"], "api_contract", "unit"),
    ],
)
def test_configured_priority_changes_dispatch(
    tmp_path, monkeypatch, layers, first, second
):
    (tmp_path / "modules/build").mkdir(parents=True)
    contract = tmp_path / "tests/integration/test_docs_contract.py"
    contract.parent.mkdir(parents=True)
    contract.touch()
    checks = build_checks(
        tmp_path,
        tmp_path,
        tmp_path / "output",
        layers,
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    calls = []
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        calls.append(check.name)
        return CheckResult("passed")

    monkeypatch.setattr(runner, "_execute", execute)
    assert all(result.status == "passed" for result in runner.run(checks).values())
    assert calls.index(first) < calls.index(second)
    assert calls.index("api_contract") < calls.index("runtime_health")
    assert calls.index("backend") < calls.index("api_generate")
    assert calls.index("api_generate") < calls.index("api_validate")
    assert set(calls) == {check.name for check in checks}
    assert len(calls) == len(checks)


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_failed_source_contract_never_launches_native(tmp_path, monkeypatch, strategy):
    (tmp_path / "modules/build").mkdir(parents=True)
    contract = tmp_path / "tests/integration/test_docs_contract.py"
    contract.parent.mkdir(parents=True)
    contract.touch()
    checks = build_checks(
        tmp_path,
        tmp_path,
        tmp_path / "output",
        ["static", "unit", "docs", "integration", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        strategy,
        tmp_path / "runtime",
    )
    calls = []
    runner = CheckRunner(strategy, tmp_path, dict(os.environ))

    def execute(check):
        calls.append(check.name)
        return CheckResult("failed" if check.name == "api_contract" else "passed")

    monkeypatch.setattr(runner, "_execute", execute)
    results = runner.run(checks)
    assert "api_contract" in calls
    assert "runtime_health" not in calls
    assert "backend" not in calls
    blocked = "blocked" if strategy == "continue-on-error" else "not_run"
    assert results["runtime_health"].status == blocked
    assert results["backend"].status == blocked
    if strategy == "continue-on-error":
        assert results["integration"].status == "passed"
        assert results["api_validate"].status == "passed"
    else:
        assert results["api_validate"].status == "not_run"


def test_invalid_active_root_order_is_rejected_before_execution(tmp_path):
    (tmp_path / "modules/build").mkdir(parents=True)
    with pytest.raises(ValueError, match="backend must follow"):
        build_checks(
            tmp_path,
            tmp_path,
            tmp_path / "output",
            ["backend", "docs"],
            tmp_path / "dev",
            tmp_path / "clean",
            "continue-on-error",
            tmp_path / "runtime",
        )
    checks = build_checks(
        tmp_path,
        tmp_path,
        tmp_path / "output",
        ["backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    assert [c.name for c in checks][-2:] == ["runtime_health", "backend"]


def test_backend_only_validates_composition_before_runtime(tmp_path, monkeypatch):
    manifest = tmp_path / "tests/composition.yml"
    manifest.parent.mkdir()
    manifest.touch()
    checks = build_checks(
        tmp_path,
        tmp_path,
        tmp_path / "output",
        ["backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    names = [check.name for check in checks]
    assert names.index("composition_contract") < names.index("runtime_health")
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        assert check.name not in {"runtime_health", "backend"}
        return CheckResult(
            "failed" if check.name == "composition_contract" else "passed"
        )

    monkeypatch.setattr(runner, "_execute", execute)
    results = runner.run(checks)
    assert results["composition_contract"].status == "failed"
    assert results["runtime_health"].status == "blocked"
    assert results["backend"].status == "blocked"


def test_product_plan_excludes_independent_package_suites(tmp_path):
    (tmp_path / "modules/build").mkdir(parents=True)
    (tmp_path / "api/modeling").mkdir(parents=True)
    checks = build_checks(
        tmp_path,
        tmp_path,
        tmp_path / "output",
        ["static", "unit", "integration", "docs", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
        separate_modules=True,
    )
    plan = {check.name: check for check in checks}
    assert "tooling_tests" not in plan
    assert "tooling_tests" not in plan["runtime_health"].needs
    assert {"active_api_contract", "architecture", "unit"} <= set(
        plan["runtime_health"].needs
    )
    for name in ("lint", "format", "types"):
        assert not any(
            str(tmp_path / "modules") in argument for argument in plan[name].command
        )
    assert str(tmp_path / "src") in plan["types"].command
    assert "dev_install" in plan
