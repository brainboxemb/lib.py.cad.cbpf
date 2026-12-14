"""Check the existing scalar material path when its entire result disappears."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR


@pytest.mark.parametrize("with_sentinel", [False, True])
def test_scalar_cut_empty_material_replays(
    with_sentinel, native_case, native_session, native_query
):
    """Given: A single receiver and a depth-driven cut that consumes it.
    When: Execute the existing neutral scalar cut and edit the saved depth.
    Then: The valid empty material result and restored geometry are exact.

    The optional independent intersecting sentinel must never be consumed.
    This is a feasibility probe of the existing S161 path.
    """
    output, command = native_case(f"scalar_empty_material_{with_sentinel}")
    design = output / "model.sc"
    depth = ParameterIR("cut_depth_mm", LiteralIR(10), "mm")
    receiver = ShapeIR(BoxIR(5, 5, 10), position=(2.5, 2.5, 5), name="A")
    cutter = ShapeIR(BoxIR(7, 7, depth), position=(2.5, 2.5, 0), anchor="bottom")
    cut = ShapeIR(BooleanIR(receiver, cutter, "cut"))
    sentinel = ShapeIR(BoxIR(2, 2, 4), position=(5.5, 2.5, 2), name="Sentinel")
    model = ModelIR((sentinel, cut) if with_sentinel else (cut,))
    feature = None
    feature_name = None

    def verify(backend, height):
        measured = {body.name: body for body in backend.measure()}
        if with_sentinel:
            fixed = measured.pop("Sentinel")
            assert fixed.closed and fixed.volume_mm3 == pytest.approx(16)
            assert fixed.minimum == pytest.approx((4.5, 1.5, 0))
            assert fixed.maximum == pytest.approx((6.5, 3.5, 4))
        if height == 10:
            assert measured == {}
        else:
            assert len(measured) == 1
            (body,) = measured.values()
            assert body.closed and body.volume_mm3 == pytest.approx(25 * (10 - height))
            assert body.minimum == pytest.approx((0, 0, height))
            assert body.maximum == pytest.approx((5, 5, 10))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == ({"Sentinel"} if with_sentinel else set())
        last = backend.last_commands[-1].to_dict()
        assert last["command"] == "solid.box"
        assert last["params"]["operation"] == "cut"
        assert last["params"]["targets"] == ["A"]
        timeline = native_query(
            backend,
            "document.inspect",
            {"timeline": "summary", "bodies": False, "measure": False},
        )["timeline"]
        feature = timeline[-1]["id"]
        feature_name = timeline[-1]["name"]
        assert isinstance(feature_name, str) and feature_name
        verify(backend, 10)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 10)
        for height in (5, 10, 2, 10):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": height},
            )
            assert edit["errors"] == [], edit
            verify(backend, height)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, height)
