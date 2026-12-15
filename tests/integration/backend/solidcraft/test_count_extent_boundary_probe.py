"""Research original-inclusive count and extent without a new CBPF contract."""

import pytest

from cbpf.ir import BoxIR, Circle2DIR, ModelIR, ShapeIR, SketchIR
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize("kind", ["body", "sketch"])
@pytest.mark.parametrize("centered", [False, True])
def test_count_extent_original_only_replay(
    kind, centered, native_case, native_session, native_query
):
    """Given: A single seed and independent count and extent parameters.
    When: Start at count one, grow, edit extent, shrink and reopen.
    Then: Preserve the seed and verify physical stations and saved associations.
    """
    output, command = native_case(f"count_extent_{kind}_{centered}")
    path = output / "model.sc"
    query = native_query
    count, extent = 1, 60

    def verify(backend):
        expected = _stations(count, extent, centered)
        if kind == "body":
            bodies = backend.measure()
            assert len(bodies) == count + 1
            by_name = {body.name: body for body in bodies}
            witness = by_name.pop("Witness")
            assert witness.volume_mm3 == pytest.approx(8)
            assert witness.minimum == pytest.approx((-1, 99, -1))
            assert witness.maximum == pytest.approx((1, 101, 1))
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(24)
                for body in by_name.values()
            )
            positions = {
                name: (body.minimum[0] + body.maximum[0]) / 2
                for name, body in by_name.items()
            }
            assert positions["Seed"] == pytest.approx(0)
            assert sorted(positions.values()) == pytest.approx(expected)
            row = query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == feature_name
            return {}
        state = query(backend, "sketch.inspect", {"sketch": sketch})
        circles = [curve for curve in state["curves"] if curve["type"] == "circle"]
        assert len(circles) == count
        assert all(
            curve["radius"] == pytest.approx(2)
            and curve["center_at"][1] == pytest.approx(0, abs=1e-6)
            for curve in circles
        )
        positions = {curve["id"]: curve["center_at"][0] for curve in circles}
        assert positions[seed] == pytest.approx(0, abs=1e-6)
        assert sorted(positions.values()) == pytest.approx(expected, abs=1e-6)
        assert not state["failing"]
        assert backend.measure() == ()
        pitch = extent / (count - 1) if count > 1 else 1
        return {round(x / pitch): identity for identity, x in positions.items()}

    with native_session(output, command, role="build") as backend:
        if kind == "body":
            backend.execute(
                ModelIR(
                    (
                        ShapeIR(BoxIR(4, 3, 2), name="Seed"),
                        ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness"),
                    )
                )
            )
        else:
            (sketch,) = backend.execute(
                ModelIR((SketchIR("SeedSketch", Plane.XY, (Circle2DIR(4),)),))
            ).created_sketches
            (curve,) = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            seed = curve["id"]
        for name, value, unit in (
            ("copies_count", count, ""),
            ("extent_mm", extent, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        options = {
            "distance1": "count_extent",
            "extent1": "extent_mm",
            "alignment": "center" if centered else "right",
            "reversed": centered,
        }
        if kind == "body":
            result = query(
                backend,
                "solid.pattern.rectangular",
                {
                    "bodies": ["Seed"],
                    "count1": "copies_count",
                    "dir1": [1, 0, 0],
                    **options,
                },
            )
            feature = result["feature"]
            feature_name = query(backend, "timeline.inspect", {"feature": feature})[
                "name"
            ]
        else:
            query(backend, "sketch.edit", {"sketch": sketch})
            result = query(
                backend,
                "sketch.pattern.rectangular",
                {
                    "sketch": sketch,
                    "entities": [seed],
                    "count": "copies_count",
                    "dir": [1, 0],
                    **options,
                },
            )
            assert result["pattern"]
            query(backend, "sketch.finish", {})
        previous = verify(backend)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert verify(backend) == previous
        for name, value in (
            ("copies_count", 4),
            ("extent_mm", 90),
            ("copies_count", 3),
            ("copies_count", 1),
            ("copies_count", 4),
        ):
            result = query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == [], result
            if name == "copies_count":
                count = value
            else:
                extent = value
            current = verify(backend)
            # Sketch instance identity is distinct from generated body names.
            assert all(
                current[slot] == previous[slot]
                for slot in current.keys() & previous.keys()
            )
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert verify(backend) == current
            previous = current


def _stations(count, extent, centered):
    if count == 1:
        return [0]
    pitch = extent / (count - 1)
    if centered:
        # Original, negative, positive, negative, ... for reversed center.
        return sorted(
            (-(index + 1) // 2 if index % 2 else index // 2) * pitch
            for index in range(count)
        )
    return [index * pitch for index in range(count)]
