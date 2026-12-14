"""Focused research of explicit half-space retention on accepted S165."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("normal_sign", [-1, 1])
@pytest.mark.parametrize("keep_sign", [-1, 1])
def test_split_keep_one_convex_half_space(
    normal_sign, keep_sign, native_case, native_session, native_query
):
    """Given: A convex box with an oriented editable partition and a witness.
    When: Remove the opposite observed piece once and edit the saved plane.
    Then: Keep exactly the intended half-space without rebuilding the features.
    """
    output, command = native_case(f"split_keep_{normal_sign}_{keep_sign}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    values = {"split_mm": 7, "height_mm": 6}
    keep_left = normal_sign * keep_sign < 0

    def verify(backend):
        x, h = values["split_mm"], values["height_mm"]
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {kept, "Sentinel"}
        body = measured[kept]
        assert body.closed
        lo, hi = (0, x) if keep_left else (x, 20)
        assert body.minimum == pytest.approx((lo, -4, 0))
        assert body.maximum == pytest.approx((hi, 4, h))
        assert body.volume_mm3 == pytest.approx(8 * h * (hi - lo))
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        for identity, name in ((partition, "Partition"), (removal, removal_name)):
            observed = native_query(backend, "timeline.inspect", {"feature": identity})
            assert observed["id"] == identity and observed["name"] == name

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock, witness)))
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
                    "normal": [normal_sign, 0, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        partition = reply["feature"]
        (created,) = reply["created_bodies"]
        assert created not in {"Stock", "Sentinel"}
        kept, discarded = (
            ("Stock", created) if keep_sign > 0 else (created, "Stock")
        )
        reply = native_query(
            backend,
            "solid.remove",
            {"bodies": [discarded], "name": "RetainHalfSpace"},
        )
        removal = reply["feature"]
        assert type(removal) is int and removal != partition
        assert reply["removed_bodies"] == [discarded]
        assert not reply["created_bodies"]
        removal_name = native_query(
            backend, "timeline.inspect", {"feature": removal}
        )["name"]
        assert removal_name
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("split_mm", 12),
            ("height_mm", 9),
            ("split_mm", 3),
            ("split_mm", 17),
            ("height_mm", 6),
            ("split_mm", 7),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
