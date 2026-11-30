import json
from pathlib import Path

import pytest

from forge import Box, ForgeError
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


class RecordingSession:
    """Test transport recording independent library calls."""

    def __init__(self, command, workspace):
        self.trace = []
        self.stderr = ""
        self.calls = []
        self.active = False
        self.fail_screenshot = False

    def open(self):
        self.active = True

    def close(self):
        self.active = False

    def call(self, name, arguments):
        assert self.active
        self.calls.append((name, arguments))
        if name == "execute":
            if arguments["params"]["operation"] == "new":
                value = {"created_bodies": ["ObservedBody"]}
            else:
                assert arguments["params"]["targets"] == ["ObservedBody"]
                value = {
                    "created_bodies": [],
                    "changed_bodies": ["ObservedBody"],
                    "removed_bodies": [],
                    "bodies": ["ObservedBody"],
                }
        elif name == "measure":
            value = {
                "body_count": 1,
                "bodies": [
                    {
                        "name": "ObservedBody",
                        "closed": True,
                        "volume_mm3": 6,
                        "bbox": {"min": [-0.5, -1, -1.5], "max": [0.5, 1, 1.5]},
                    }
                ],
            }
        elif name == "save":
            Path(arguments["path"]).write_text("native design", encoding="utf-8")
            value = {}
        elif name == "screenshot":
            if self.fail_screenshot:
                raise ForgeError(
                    "BACKEND_COMMAND_FAILED", "preview failed", "screenshot"
                )
            return {
                "content": [
                    {"type": "image", "mimeType": "image/png", "data": "iVBORw0KGgo="}
                ]
            }
        else:
            raise AssertionError(name)
        return {"content": [{"type": "text", "text": json.dumps(value)}]}


@pytest.fixture
def recording(monkeypatch, tmp_path):
    session = RecordingSession((), tmp_path)
    monkeypatch.setattr(
        "forge.backend.solidcraft.backend.SolidCraftSession",
        lambda command, workspace: session,
    )
    return session


def test_independent_operations(recording, tmp_path: Path) -> None:
    backend = SolidCraftBackend(workspace=tmp_path)
    forge = Forge()
    forge.configure_backend(backend)
    assert not recording.active
    with forge:
        result = forge.execute(ModelIR((Box(1, 2, 3).to_ir(),)))
        assert result.created_bodies == ("ObservedBody",)
        assert [name for name, _ in recording.calls] == ["execute"]
        assert not list(tmp_path.iterdir())
        assert recording.active
        body = forge.measure()[0]
        assert body.volume_mm3 == 6
        assert body.minimum == (-0.5, -1, -1.5)
        assert body.maximum == (0.5, 1, 1.5)
        forge.save(tmp_path / "model.sc")
        forge.screenshot(
            tmp_path / "preview.png",
            view="top",
            width=320,
            height=240,
            grid=True,
            axes=True,
        )
        assert recording.calls[-1] == (
            "screenshot",
            {"view": "top", "width": 320, "height": 240, "grid": True, "axes": True},
        )
        assert [name for name, _ in recording.calls] == [
            "execute",
            "measure",
            "save",
            "screenshot",
        ]
    assert not recording.active
    assert (tmp_path / "model.sc").is_file()
    assert (tmp_path / "preview.png").is_file()


def test_optional_output_failure_is_independent(recording, tmp_path: Path) -> None:
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(workspace=tmp_path))
    with forge:
        result = forge.execute(ModelIR((Box(1, 2, 3).to_ir(),)))
        recording.fail_screenshot = True
        with pytest.raises(ForgeError) as caught:
            forge.screenshot(tmp_path / "preview.png")
        assert caught.value.code == "BACKEND_COMMAND_FAILED"
        assert result.created_bodies == ("ObservedBody",)
        assert forge.measure()[0].name == "ObservedBody"
        assert not (tmp_path / "preview.png").exists()
    assert not recording.active


def test_backend_configuration_and_lifecycle(recording, tmp_path: Path) -> None:
    model = ModelIR((Box(1, 2, 3).to_ir(),))
    with pytest.raises(ForgeError) as caught:
        Forge().execute(model)
    assert caught.value.code == "BACKEND_NOT_CONFIGURED"
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(workspace=tmp_path))
    assert not recording.active
    with pytest.raises(ForgeError) as caught:
        forge.execute(model)
    assert caught.value.code == "BACKEND_NOT_OPEN"
    forge.open()
    forge.open()
    assert recording.active
    replacement = SolidCraftBackend(workspace=tmp_path)
    with pytest.raises(ForgeError) as caught:
        forge.configure_backend(replacement)
    assert caught.value.code == "BACKEND_ALREADY_OPEN"
    assert caught.value.phase == "backend_configuration"
    assert forge.execute(model).created_bodies == ("ObservedBody",)
    forge.close()
    forge.configure_backend(replacement)
    assert not recording.active
    forge.open()
    assert recording.active
    forge.close()
    forge.close()
    assert not recording.active


def test_unsupported_geometry(recording, tmp_path: Path) -> None:
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(workspace=tmp_path))
    with forge:
        with pytest.raises(ForgeError) as caught:
            forge.execute(ModelIR(()))
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
        assert not recording.calls


def test_missing_runtime(tmp_path: Path) -> None:
    backend = SolidCraftBackend((str(tmp_path / "not-installed"),), workspace=tmp_path)
    forge = Forge()
    forge.configure_backend(backend)
    with pytest.raises(ForgeError) as caught:
        with forge:
            pytest.fail("Missing runtime must not open")
    assert caught.value.code == "BACKEND_UNAVAILABLE"
    assert not list(tmp_path.iterdir())


def test_composite_binds_observed_target(recording, tmp_path: Path) -> None:
    model = Box(10, 10, 5) + Box(20, 20, 8).move(z=6.5)
    model = (model + Box(10, 10, 5).move(z=13)).move(x=2)
    forge = Forge()
    backend = SolidCraftBackend(workspace=tmp_path)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
    assert result.created_bodies == ("ObservedBody",)
    params = [arguments["params"] for _, arguments in recording.calls]
    assert [p["operation"] for p in params] == ["new", "join", "join"]
    assert params[1]["targets"] == params[2]["targets"] == ["ObservedBody"]
    assert [p["corner"] for p in params] == [
        [-3, -5, -2.5],
        [-8, -10, 2.5],
        [-3, -5, 10.5],
    ]
    assert [cmd.to_dict() for cmd in backend.last_commands] == [
        arguments for _, arguments in recording.calls
    ]


def test_reject_join_that_creates_another_body(recording, tmp_path: Path) -> None:
    original = recording.call

    def unexpected(name, arguments):
        if name == "execute" and arguments["params"]["operation"] == "join":
            return {"content": [{"type": "text", "text": '{"created_bodies":["Other"]}'}]}
        return original(name, arguments)

    recording.call = unexpected
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(workspace=tmp_path))
    with forge, pytest.raises(ForgeError, match="Join did not report"):
        forge.execute(ModelIR(((Box(1, 2, 3) + Box(2, 3, 4)).to_ir(),)))
