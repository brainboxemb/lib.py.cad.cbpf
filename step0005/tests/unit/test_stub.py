from pathlib import Path

import pytest

from forge import Box, ForgeError
from forge.backend.stub import StubBackend
from forge.forge import Forge
from forge.ir import ModelIR


def test_session_and_identity_sequence() -> None:
    backend = StubBackend()
    forge = Forge()
    forge.configure_backend(backend)
    model = ModelIR((Box(1, 2, 3).to_ir(),))
    assert backend.trace == ()
    with pytest.raises(ForgeError, match="Open"):
        forge.execute(model)
    with forge:
        forge.open()
        first = forge.execute(model)
        second = forge.execute(model)
        assert first.backend == "stub"
        assert first.execution_id == "stub-execution-1"
        assert first.created_bodies == ("stub-body-1",)
        assert second.execution_id == "stub-execution-2"
        assert second.created_bodies == ("stub-body-2",)
        assert [item["operation"] for item in backend.trace] == [
            "open",
            "execute",
            "execute",
        ]
        assert backend.trace[1]["model"] == model.to_dict()
        assert backend.trace[1]["simulated"] is True
        copy = backend.trace
        copy[1]["model"] = {}
        assert backend.trace[1]["model"] == model.to_dict()
    forge.close()
    assert backend.trace[-1] == {"operation": "close"}
    with forge:
        assert forge.execute(model) == first
        assert len(backend.trace) == 2


def test_rejections_do_not_create_output_or_end_session(tmp_path: Path) -> None:
    backend = StubBackend()
    forge = Forge()
    forge.configure_backend(backend)
    model = ModelIR((Box(1, 2, 3).to_ir(),))
    with forge:
        with pytest.raises(ForgeError) as caught:
            forge.execute(ModelIR(()))
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
        with pytest.raises(ForgeError) as caught:
            forge.measure()
        assert caught.value.details["operation"] == "measure"
        with pytest.raises(ForgeError) as caught:
            forge.save(tmp_path / "model.sc")
        assert caught.value.details["operation"] == "save"
        with pytest.raises(ForgeError) as caught:
            forge.screenshot(tmp_path / "preview.png")
        assert caught.value.details["operation"] == "screenshot"
        assert not list(tmp_path.iterdir())
        assert forge.execute(model).execution_id == "stub-execution-1"
    assert [item["operation"] for item in backend.trace] == [
        "open",
        "execute",
        "measure",
        "save",
        "screenshot",
        "execute",
        "close",
    ]
    assert all("error" in item for item in backend.trace[1:5])


def test_direct_backend_requires_open_session() -> None:
    backend = StubBackend()
    with pytest.raises(ForgeError) as caught:
        backend.execute(ModelIR((Box(1, 2, 3).to_ir(),)))
    assert caught.value.code == "BACKEND_NOT_OPEN"
    backend.open()
    backend.close()
    with pytest.raises(ForgeError) as caught:
        backend.measure()
    assert caught.value.code == "BACKEND_NOT_OPEN"


@pytest.mark.parametrize(
    "intent",
    [
        Box(1, 2, 3) + Box(2, 3, 4),
        Box(1, 2, 3).move(z=5),
        Box(1, 2, 3) | Box(2, 3, 4).move(z=3),
    ],
)
def test_new_intent_simulates_one_result(intent) -> None:
    backend = StubBackend()
    backend.open()
    model = ModelIR((intent.to_ir(),))
    result = backend.execute(model)
    assert result.created_bodies == ("stub-body-1",)
    assert backend.trace[-1]["model"] == model.to_dict()
    assert backend.trace[-1]["simulated"] is True
    backend.close()
