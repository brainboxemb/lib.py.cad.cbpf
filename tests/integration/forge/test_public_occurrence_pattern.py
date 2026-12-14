"""Verify the documented component-row example through the public chain."""

from pathlib import Path

import pytest


@pytest.mark.verifies(
    "VER-OCCURRENCE-PATTERN-PUBLIC", id="TEST-OCCURRENCE-PATTERN-PUBLIC"
)
def test_public_component_row_example(native_case, forge_session):
    """Given: The public three-occurrence example.
    When: Compile and execute it through Forge.
    Then: Measure three closed solids and one shared definition.
    """
    output, command = native_case("public_occurrence_pattern")
    example = (
        Path(__file__).resolve().parents[3] / "examples/occurrence_pattern/model.py"
    )
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(example)
        authored = model.to_dict()
        result = forge.execute(model)
        assert model.to_dict() == authored
        (part,) = result.created_components
        (pattern,) = result.occurrence_patterns
        assert pattern.component == part.component
        assert pattern.source == part.occurrence
        assert pattern.parent == 0
        assert len(pattern.generated_occurrences) == 2
        assert not result.created_occurrences
        assert pattern.feature in result.created_features
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == 3
        for i, body in enumerate(measured):
            assert body.closed
            assert body.minimum == pytest.approx((15 * i - 3, -2, -2))
            assert body.maximum == pytest.approx((15 * i + 3, 2, 2))
            assert body.volume_mm3 == pytest.approx(96)
