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
    assert (OUT / "examples/model/model.sc").stat().st_size > 0
    assert (
        (OUT / "examples/model/model.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    )
    for artifact in result["artifacts"]:
        data = (OUT / artifact["path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == artifact["sha256"]
