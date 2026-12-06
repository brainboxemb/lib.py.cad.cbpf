"""Capture marked nodes during the existing pytest invocation."""

import json
import os
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from forge_dev_tools.layout import documentation_root, step_name
from forge_dev_tools.verification_artifacts import observe_native_case
from forge_dev_tools.verification_links import marker_links

_ARTIFACTS = pytest.StashKey[list[dict[str, Any]]]()


def pytest_collection_finish(session: pytest.Session) -> None:
    """Retain selected exact identities separately from the unchanged JUnit."""
    xmlpath = session.config.getoption("xmlpath", default=None)
    source = os.environ.get("FORGE_VERIFICATION_SOURCE")
    if not xmlpath or not source or session.config.option.collectonly:
        return
    step = Path(os.environ["FORGE_STEP"]).resolve()
    if not (documentation_root(step) / "specifications").is_dir():
        return
    nodes = []
    for item in session.items:
        marks = list(item.iter_markers("verifies"))
        if not marks:
            continue
        if len(marks) != 1:
            raise pytest.UsageError(f"Expected one verifies marker: {item.nodeid}")
        try:
            identifier, refs = marker_links(marks[0].args, marks[0].kwargs)
        except ValueError as error:
            raise pytest.UsageError(f"{item.nodeid}: {error}") from error
        nodes.append(
            {"nodeid": _node_id(item, step), "id": identifier, "verifies": refs}
        )
    output = Path(xmlpath).with_suffix(".verification-collection.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "schema": 1,
        "step": step_name(step),
        "source_sha": source,
        "native_scope": os.environ.get("FORGE_NATIVE_SCOPE"),
        "nodes": nodes,
    }
    output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_protocol(
    item: pytest.Item, nextitem: pytest.Item | None
) -> Iterator[None]:
    """Observe traces after all phases and fixture teardown of this exact node."""
    if _native_report(item.config) is None:
        yield
        return
    with observe_native_case(Path(os.environ["FORGE_EVIDENCE"])) as artifacts:
        yield
    if artifacts:
        step = Path(os.environ["FORGE_STEP"]).resolve()
        item.config.stash.setdefault(_ARTIFACTS, []).append(
            {"nodeid": _node_id(item, step), "artifacts": artifacts}
        )


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    """Retain the optional exact-case artifact sidecar, independently of JUnit."""
    report = _native_report(session.config)
    if report is None:
        return
    data = {
        "schema": 1,
        "step": step_name(Path(os.environ["FORGE_STEP"]).resolve()),
        "source_sha": os.environ["FORGE_VERIFICATION_SOURCE"],
        "native_scope": os.environ.get("FORGE_NATIVE_SCOPE"),
        "cases": session.config.stash.get(_ARTIFACTS, []),
    }
    output = report.with_suffix(".artifacts.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def _native_report(config: pytest.Config) -> Path | None:
    xmlpath = config.getoption("xmlpath", default=None)
    if (
        not xmlpath
        or Path(xmlpath).name != "backend.xml"
        or not os.environ.get("FORGE_VERIFICATION_SOURCE")
        or not os.environ.get("FORGE_EVIDENCE")
        or config.option.collectonly
    ):
        return None
    return Path(xmlpath)


def _node_id(item: pytest.Item, step: Path) -> str:
    path = item.path.resolve().relative_to(step).as_posix()
    _, member = item.nodeid.split("::", 1)
    return f"{path}::{member}"
