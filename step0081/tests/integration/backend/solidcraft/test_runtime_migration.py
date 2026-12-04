"""Native adapter persistence: open and edit a retained 0.50 design."""

import math
from pathlib import Path

import pytest

FIXTURE = Path(__file__).resolve().parents[3] / "fixtures" / "parameter_box_050.sc"


def test_open_and_edit_previous_runtime_design(
    native_case, native_session, native_query
):
    """Verify compatibility of a historical parametric design with this runtime.

    Given: The unchanged 0.50 native fixture with a 54 x 57 x 10 mm body.
    When: The adapter opens it, edits width, saves, reopens and edits scale.
    Then: The original dependency and body identity remain, the dimensions
          become 74 x 77 x 10 and 74 x 77 x 15, and the fixture is unchanged.
    """
    output, command = native_case("parameter_box_migration")
    original = output / "original_050.sc"
    original.write_bytes(FIXTURE.read_bytes())
    with native_session(output, command) as backend:
        native_query(backend, "doc.open", {"path": str(original)})
        before = backend.measure()
        response = native_query(backend, "parameters.list", {"filter": "user"})
        assert response["cycles"] == []
        table = {row["name"]: row for row in response["parameters"]}
        assert set(table["inner_mm"]["uses"]) == {"width_mm", "wall_mm"}
        assert table["inner_mm"]["value"] == pytest.approx(54)

        result = native_query(
            backend, "parameters.change", {"name": "width_mm", "expression": 80}
        )
        assert result["errors"] == [] and result["recomputed"] >= 1
        after = backend.measure()
        assert before[0].name == after[0].name
        response = native_query(backend, "parameters.list", {"filter": "user"})
        assert response["cycles"] == []
        table = {row["name"]: row for row in response["parameters"]}
        assert table["inner_mm"]["value"] == pytest.approx(74)
        backend.save(output / "migrated_0541.sc")

    with native_session(output, command, "reopen-session.json") as backend:
        native_query(
            backend, "doc.open", {"path": str(output / "migrated_0541.sc")}
        )
        assert backend.measure() == after
        changed = native_query(
            backend, "parameters.change", {"name": "scale_ratio", "expression": 3}
        )
        assert changed["errors"] == []
        final = backend.measure()
        assert final[0].name == before[0].name
        backend.save(output / "edited_0541.sc")

    for bodies, dimensions in zip(
        (before, after, final), ((54, 57, 10), (74, 77, 10), (74, 77, 15)), strict=True
    ):
        (body,) = bodies
        assert body.closed
        assert body.volume_mm3 == pytest.approx(math.prod(dimensions))
        assert body.minimum == pytest.approx(tuple(-v / 2 for v in dimensions))
        assert body.maximum == pytest.approx(tuple(v / 2 for v in dimensions))
    assert original.read_bytes() == FIXTURE.read_bytes()
