"""Native geometry and parameter-edit evidence for body and feature patterns."""

import json
import math
from dataclasses import asdict

import pytest


@pytest.mark.parametrize(
    "kind", ["linear", "rectangular", "circular", "feature", "path"]
)
@pytest.mark.verifies("VER-SOLPAT-NATIVE-EXAMPLES", id="TEST-SOLPAT-NATIVE-EXAMPLES")
def test_shape_pattern(
    kind, native_case, native_query, forge_session, snapshot_examples
):
    """Given: A documented body or feature pattern with symbolic count or pitch.
    When: Execute, save, reopen and edit the driving count or pitch.
    Then: Exact counts, centers, volumes, path bounds and feature holes agree.
    """
    name = f"shape_pattern_{kind}"
    output, command = native_case(name)
    folder = snapshot_examples / name
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
        result = forge.execute(model)
        before = forge.measure()
        _verify(before, kind, 4)
        if kind == "feature":
            _assert_hole_centers(backend, native_query, before[0].name, 4)
        if kind == "path":
            assert _centers(before) == {(0, 0, 0), (30, 0, 0), (60, 0, 0), (90, 0, 0)}
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        change = (
            {"name": "pitch_mm", "expression": 50}
            if kind == "path"
            else {"name": "count_count", "expression": 6}
        )
        changed = native_query(reopened, "parameters.change", change)
        assert changed["errors"] == []
        after = fresh.measure()
        _verify(after, kind, 4 if kind == "path" else 6)
        if kind == "feature":
            _assert_hole_centers(reopened, native_query, after[0].name, 6)
        if kind == "path":
            assert _centers(after) == {(0, 0, 0), (50, 0, 0), (100, 0, 0), (120, 30, 0)}
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(b) for b in before],
                "edited": [asdict(b) for b in after],
            },
            indent=2,
        )
    )


def _verify(bodies, kind, count):
    assert all(body.closed for body in bodies)
    if kind == "feature":
        assert len(bodies) == 1
        assert bodies[0].volume_mm3 == pytest.approx(
            200 * 80 * 10 - count * math.pi * 16 * 10
        )
    else:
        assert len(bodies) == count * (2 if kind == "rectangular" else 1)
        assert all(body.volume_mm3 == pytest.approx(240) for body in bodies)
        centers = _centers(bodies)
        if kind == "linear":
            assert centers == {(i * 30, 0, 0) for i in range(count)}
        elif kind == "rectangular":
            assert centers == {
                (i * 30, j * 20, 0) for i in range(count) for j in range(2)
            }
        elif kind == "circular":
            assert all(math.hypot(x, y) == pytest.approx(30) for x, y, _ in centers)
            # Full circle: independently expected evenly spaced angular positions.
            assert centers == {
                (
                    round(30 * math.cos(2 * math.pi * i / count), 6),
                    round(30 * math.sin(2 * math.pi * i / count), 6),
                    0,
                )
                for i in range(count)
            }
        elif kind == "path":
            # The 10 x 6 x 4 seed must not turn with the path tangent.
            for body in bodies:
                dimensions = tuple(
                    hi - lo for lo, hi in zip(body.minimum, body.maximum)
                )
                assert dimensions == pytest.approx((10, 6, 4), abs=1e-6)


def _centers(bodies):
    return {
        tuple(round((lo + hi) / 2, 6) for lo, hi in zip(b.minimum, b.maximum))
        for b in bodies
    }


def _assert_hole_centers(backend, native_query, body, count):
    faces = native_query(backend, "model.faces", {"body": body})["faces"]
    actual = {
        tuple(round(value, 6) for value in face["cylinder"]["origin"][:2])
        for face in faces
        if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(4)
    }
    assert actual == {(-60 + i * 30, 0) for i in range(count)}
