"""Research whether a fixed scale selection follows a changing body producer."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


def test_scale_follows_complete_pattern_result(
    native_case, native_session, native_query
):
    """Given: A saved two-body pattern and a scale of its complete initial result.
    When: Grow and shrink the original count, then restore it.
    Then: Test the intended complete-set scale, not just fixed initial names.
    """
    output, command = native_case("research_dynamic_scale")
    design = output / "model.sc"
    seed = ShapeIR(BoxIR(6, 4, 2), position=(10, 0, 0), anchor="bottom", name="Seed")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(100, 100, 1), name="Sentinel")
    model = ModelIR((seed, witness))
    feature = None

    def geometry(backend):
        measured = {body.name: body for body in backend.measure()}
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((99, 99, 0))
        assert sentinel.maximum == pytest.approx((101, 101, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == {*measured, "Sentinel"}
        assert all(body.closed for body in measured.values())
        return sorted(
            (
                tuple(round(v, 6) for v in body.minimum),
                tuple(round(v, 6) for v in body.maximum),
                round(body.volume_mm3, 6),
            )
            for body in measured.values()
        )

    def expected(count):
        return [
            ((14 + 30 * i, -4, 0), (26 + 30 * i, 4, 4), 192)
            for i in range(count)
        ]

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "count_n", "expression": 2, "unit": ""},
        )
        pattern = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "bodies": ["Seed"],
                "dir1": [1, 0, 0],
                "count1": "count_n",
                "spacing1": 15,
                "name": "Grid",
            },
        )
        members = ["Seed", *pattern["created_bodies"]]
        assert len(members) == len(set(members)) == 2
        scale = native_query(
            backend,
            "solid.scale",
            {
                "bodies": members,
                "factor": 2,
                "origin": [0, 0, 0],
                "name": "Resize",
            },
        )
        feature = scale["feature"]
        assert type(feature) is int
        assert set(scale["changed_bodies"]) == set(members)
        assert geometry(backend) == expected(2)
        backend.save(design)
    failures = []
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        assert geometry(backend) == expected(2)
        for count in (4, 1, 3, 2):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "count_n", "expression": count},
            )
            if edit["errors"]:
                failures.append((count, "errors", edit["errors"]))
                continue
            actual = geometry(backend)
            if actual != expected(count):
                failures.append((count, "geometry", actual, expected(count)))
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == "Resize"
            )
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            assert geometry(backend) == actual
    assert not failures, failures
