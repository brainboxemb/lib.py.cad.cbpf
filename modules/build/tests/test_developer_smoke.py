"""Validate pilot command extraction and isolated mutation boundaries."""

import pytest

from forge_dev_tools.developer_smoke import _command, _seed_zero_regression


def test_command_uses_authored_section():
    guide = (
        "## Setup\n\n```sh\npython -m pip install .\n```\n\n"
        "### Targeted feedback\n```sh\npython -m pytest -q 'tests/a b.py'\n```\n"
    )
    assert _command(guide, "Setup") == ["python", "-m", "pip", "install", "."]
    assert _command(guide, "Targeted feedback")[-1] == "tests/a b.py"
    with pytest.raises(ValueError, match="Missing workflow heading"):
        _command(guide, "Verify")


def test_regression_requires_exact_boundary():
    original = b"if dimension <= 0:\n    raise ValueError()\n"
    assert _seed_zero_regression(original) == original.replace(b"<=", b"<")
    for invalid in (b"unrelated", original + original):
        with pytest.raises(ValueError, match="boundary changed"):
            _seed_zero_regression(invalid)
