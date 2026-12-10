"""Compile the documented compensation example without a CAD runtime."""

import json
from pathlib import Path

import pytest

from cbpf.compilation.compiler import compile_model_source

EXAMPLE = Path(__file__).resolve().parents[3] / "examples/dimensional_compensation"


@pytest.mark.verifies("VER-COMPENSATION-SOURCE", id="TEST-COMPENSATION-SOURCE")
def test_compensation_example_preserves_exact_ir():
    """Given: The public compensation example and independently authored IR.
    When: Compile the example through the actual public source loader.
    Then: Preserve the full bounded expression and one original user input.
    """
    model = compile_model_source((EXAMPLE / "model.py").read_text(), "model.py")
    assert model.to_dict() == json.loads((EXAMPLE / "expected-ir.yml").read_text())
    assert [(p.name, p.unit) for p in model.parameters] == [("nominal_mm", "mm")]
