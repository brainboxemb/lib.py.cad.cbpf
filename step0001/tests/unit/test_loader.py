from pathlib import Path

import pytest

from forge.engine import ForgeEngine
from forge.ir import BoxIR


def test_load_user_dimensions(tmp_path: Path) -> None:
    script = tmp_path / "model.py"
    script.write_text(
        "from forge import Box\nmodel = Box(7 * 2, 4, 3)\n", encoding="utf-8"
    )
    assert ForgeEngine().load_model(script) == BoxIR(14, 4, 3)


@pytest.mark.parametrize(
    ("source", "error"),
    [("other = 1", ValueError), ("model = 1", TypeError)],
)
def test_invalid_result(tmp_path: Path, source: str, error: type[Exception]) -> None:
    script = tmp_path / "model.py"
    script.write_text(source, encoding="utf-8")
    with pytest.raises(error):
        ForgeEngine().load_model(script)
