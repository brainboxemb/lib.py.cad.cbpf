"""Research recovery after an edited split plane misses its body."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize("outside", [-2, 22])
def test_split_reports_miss_and_recovers_saved_feature(
    outside, native_case, native_session, native_query
):
    """Given: A saved partition of 20 by 8 by 6 mm stock.
    When: An edit misses the stock and a subsequent edit intersects it.
    Then: Report the invalid split and recover the same managed feature.
    """
    output, command = native_case(f"split_error_recovery_{outside}")
    design = output / "model.sc"
    stock = ShapeIR(BoxIR(20, 8, 6), position=(10, 0, 0), anchor="bottom", name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    feature = None

    def verify(backend, x):
        measured = {body.name: body for body in backend.measure()}
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        left, right = sorted(measured.values(), key=lambda item: item.minimum)
        for body, lo, hi, volume in (
            (left, (0, -4, 0), (x, 4, 6), 48 * x),
            (right, (x, -4, 0), (20, 4, 6), 48 * (20 - x)),
        ):
            assert body.closed
            assert body.minimum == pytest.approx(lo)
            assert body.maximum == pytest.approx(hi)
            assert body.volume_mm3 == pytest.approx(volume)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Partition"
        )
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == {*measured, "Sentinel"}

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 7, "unit": "mm"},
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [1, 0, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        verify(backend, 7)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 7)
        failed = native_query(
            backend,
            "parameters.change",
            {"name": "split_mm", "expression": outside},
        )
        assert any(
            error["feature"] == "Partition" and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        # The invalid model is not a successful one-member split. Restore
        # a valid parameter on the original feature, without rebuilding.
        restored = native_query(
            backend,
            "parameters.change",
            {"name": "split_mm", "expression": 12},
        )
        assert restored["errors"] == [], restored
        verify(backend, 12)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 12)
