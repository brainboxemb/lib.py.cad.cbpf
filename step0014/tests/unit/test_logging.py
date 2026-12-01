import json
import logging
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

from forge import Box, ForgeError
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge
from forge.ir import ModelIR

STEP = Path(__file__).resolve().parents[2]


def test_opt_in_and_collision(tmp_path):
    root_handlers = logging.getLogger().handlers[:]
    a, b = Forge(), Forge()
    assert a.session_directory is None
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda forge: forge.configure_logging(tmp_path), (a, b)))
    assert a.session_directory != b.session_directory
    assert a.session_directory.is_dir() and b.session_directory.is_dir()
    a.load_model(STEP / "examples/model.py")
    a.close()
    b.close()
    assert "Load model" in (a.session_directory / "forge.log").read_text()
    assert "Load model" not in (b.session_directory / "forge.log").read_text()
    assert logging.getLogger().handlers == root_handlers


def test_load_failure_keeps_diagnostic(tmp_path):
    forge = Forge()
    forge.configure_logging(tmp_path, level="WARNING")
    with pytest.raises(ForgeError) as caught:
        forge.load_model(STEP / "examples/unsupported_cone/model.py")
    directory = forge.session_directory
    records = json.loads((directory / "diagnostics.json").read_text())
    assert records == [{**caught.value.to_dict(), "severity": "ERROR"}]
    log = (directory / "forge.log").read_text()
    assert "ERROR" in log and "API_SYMBOL_UNAVAILABLE" in log
    assert "INFO" not in log
    forge.close()


@pytest.mark.parametrize("reject", [False, True])
def test_native_protocol_evidence_from_scripted_connector(tmp_path, reject):
    exchanges = json.loads((STEP / "examples/connector-fixture.json").read_text())
    if reject:
        exchanges[-1]["response"]["result"] = {
            "isError": True,
            "content": [{"type": "text", "text": "Native rejection"}],
        }
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    forge = Forge()
    forge.configure_logging(tmp_path)
    forge.configure_backend(backend)
    model = ModelIR((Box(60, 40, 10).to_ir(),))
    with forge:
        if reject:
            with pytest.raises(ForgeError, match="Native rejection") as caught:
                forge.execute(model)
            assert caught.value.details["operation"] == "solid.box"
        else:
            assert forge.execute(model).simulated
    directory = forge.session_directory
    native = directory / "solidcraft"
    assert json.loads((native / "session.json").read_text()) == list(backend.trace)
    assert (native / "stderr.log").is_file()
    assert json.loads((native / "backend.json").read_text())["simulated"]
    records = json.loads((directory / "diagnostics.json").read_text())
    assert len(records) == int(reject)
    log = (directory / "forge.log").read_text()
    assert "solid.box" in log
    assert ("Native rejection" in log) == reject
