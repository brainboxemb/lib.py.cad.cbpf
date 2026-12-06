"""Explicit native pilot acceptance, not part of independent module discovery."""

import hashlib
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "build/developer/model-probe"


def test_native_probe_observations():
    result = json.loads((OUT / "probe.json").read_text())
    assert result["result"] == "completed"
    assert result["exploratory"] is True
    assert result["observed_cli_launches"] == 1
    assert json.loads((OUT / "ir.json").read_text()) == json.loads(
        (ROOT / "examples/parametric_bottom_box/expected-ir.yml").read_text()
    )
    execution = json.loads((OUT / "execution.json").read_text())
    assert execution["simulated"] is False
    (body,) = json.loads((OUT / "measurements.json").read_text())
    assert body["closed"] is True
    assert body["volume_mm3"] == pytest.approx(12000)
    assert body["minimum"] == pytest.approx((-20, -15, 0))
    assert body["maximum"] == pytest.approx((20, 15, 10))
    assert execution["created_bodies"] == [body["name"]]
    trace = json.loads((OUT / "session.json").read_text())
    requests = [item["request"] for item in trace if "request" in item]
    assert any("solid.box" in json.dumps(request) for request in requests)
    assert any("measure" in json.dumps(request) for request in requests)
    index = json.loads((OUT / "trace-index.json").read_text())
    box = next(row for row in index["exchanges"] if row["command"] == "solid.box")
    assert box["reply"] == "received"
    assert trace[box["request_index"]]["request"]["id"] == box["id"]
    assert trace[box["response_index"]]["response"]["id"] == box["id"]
    assert (
        index["trace_sha256"]
        == hashlib.sha256((OUT / "session.json").read_bytes()).hexdigest()
    )
    image = next(row for row in index["exchanges"] if row["tool"] == "screenshot")
    response = trace[image["response_index"]]["response"]["result"]["content"]
    assert image["content_types"] == [item["type"] for item in response]
    assert image["content_types"].count("image") == 1
    assert (OUT / "trace-index.json").stat().st_size < (
        OUT / "session.json"
    ).stat().st_size
    assert (OUT / "examples/model/model.sc").stat().st_size > 0
    assert (
        (OUT / "examples/model/model.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    )
    for artifact in result["artifacts"]:
        data = (OUT / artifact["path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == artifact["sha256"]


def test_native_probe_failure_retains_actual_evidence():
    output = ROOT / "build/developer/impossible-shell"
    result = json.loads((output / "probe.json").read_text())
    assert result["result"] == "failed"
    assert result["stage"] == "execute"
    assert result["exploratory"] is True
    assert result["observed_cli_launches"] == 1
    assert (output / "ir.json").is_file()
    assert (output / "runtime.json").is_file()
    assert not (output / "execution.json").exists()
    assert not (output / "measurements.json").exists()
    diagnostic = json.loads((output / "diagnostic.json").read_text())
    assert diagnostic["phase"] == "backend_execution"
    assert diagnostic["code"] == "BACKEND_COMMAND_FAILED"
    assert diagnostic["details"]["operation"] == "solid.shell"
    trace = json.loads((output / "session.json").read_text())
    index = json.loads((output / "trace-index.json").read_text())
    assert trace
    assert index["exchanges"]
    assert (
        index["trace_sha256"]
        == hashlib.sha256((output / "session.json").read_bytes()).hexdigest()
    )
    assert any(row["command"] == "solid.box" for row in index["exchanges"])
    shell = next(row for row in index["exchanges"] if row["command"] == "solid.shell")
    assert shell["reply"] == "tool_error"
    assert shell["id"] == diagnostic["details"]["request_id"]
    response = trace[shell["response_index"]]["response"]
    assert response["id"] == shell["id"]
    assert response["result"] == diagnostic["details"]["native_response"]
    assert response["result"]["isError"] is True
    assert shell["error_preview"] == response["result"]["content"][0]["text"]
    assert not any(row["tool"] == "measure" for row in index["exchanges"])
    assert (output / "error.log").is_file()
    assert (output / "native-stderr.log").is_file()
    for artifact in result["artifacts"]:
        data = (output / artifact["path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == artifact["sha256"]
