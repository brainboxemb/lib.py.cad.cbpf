"""Prove history record rules without rendering or publishing a page."""

import subprocess
import sys

import pytest

from forge_dev_tools.pages.history.records import append_record


def test_development_history_cannot_skip_accepted_steps():
    def record(step):
        return {
            "step": step,
            "snapshot": "a" * 40,
            "source": "b" * 40,
            "evidence": "c" * 40,
            "row": "Scope | passed | 1 | 0 | 0",
        }

    prior = {"step0113": record("step0113")}
    with pytest.raises(ValueError, match="missing accepted step"):
        append_record(prior, record("step0115"), contiguous=True)
    assert "step0115" in append_record(prior, record("step0115"))
    parked = {"step0090": record("step0090")}
    assert "step0092" in append_record(parked, record("step0092"), contiguous=True)


def test_history_publisher_does_not_load_content_generator():
    subprocess.run(
        [
            sys.executable,
            "-c",
            "import sys; import forge_dev_tools.pages.history_publish; "
            "assert 'forge_dev_tools.pages.content.generator' not in sys.modules",
        ],
        check=True,
    )
