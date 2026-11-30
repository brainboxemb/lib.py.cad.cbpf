from pathlib import Path

import pytest

from forge import Box, ForgeError, Model
from forge.backend import Backend, ExecutionResult
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_generic_backend_dispatch(tmp_path: Path) -> None:
    class RecordingBackend(Backend):
        def execute(self, model: ModelIR, output: Path) -> ExecutionResult:
            assert model == Model(Box(1, 2, 3)).to_ir()
            return ExecutionResult(
                "test", "fake", (), output / "model", output / "preview"
            )

    result = Forge().execute(Model(Box(1, 2, 3)).to_ir(), RecordingBackend(), tmp_path)
    assert result.backend == "fake"


def test_unsupported_geometry(tmp_path: Path) -> None:
    with pytest.raises(ForgeError) as caught:
        Forge().execute(ModelIR(()), SolidCraftBackend(), tmp_path)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"


def test_missing_runtime(tmp_path: Path) -> None:
    with pytest.raises(ForgeError) as caught:
        Forge().execute(
            Model(Box(1, 2, 3)).to_ir(),
            SolidCraftBackend((str(tmp_path / "not-installed"),)),
            tmp_path,
        )
    assert caught.value.code == "BACKEND_UNAVAILABLE"
    assert caught.value.details["execution_id"]
    assert (tmp_path / "execution.json").is_file()
