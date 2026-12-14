"""Measure neutral joint-cut execution, cardinality and saved edits."""

import pytest

from cbpf.ir import BoxIR, ExtrudeIR, ModelIR, Rectangle2DIR, ShapeIR, SketchIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, JointCutIR
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize(
    ("split", "initial_depth", "include_sentinel"),
    [(True, 2, True), (True, 10, True), (False, 10, True), (False, 10, False)],
)
def test_joint_cut_adapter_replay(
    split, initial_depth, include_sentinel, native_case, native_session, native_query
):
    """Given: Two stable scalar roots and an unrelated intersecting body.
    When: Execute one neutral joint cut through the production adapter.
    Then: The exact result inventory and saved geometry agree across edits.
    """
    output, command = native_case(
        f"joint_cut_adapter_{split}_{initial_depth}_{include_sentinel}"
    )
    design = output / "model.sc"
    sources = (("A", 0), ("B", 10))
    if include_sentinel:
        sources += (("Sentinel", 30),)
    roots = tuple(
        ShapeIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        for name, x in sources
    )

    def verify(backend, depth):
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured)
        if include_sentinel:
            sentinel = bodies.pop("Sentinel")
            assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(250)
            assert sentinel.minimum == pytest.approx((30, 0, 0))
            assert sentinel.maximum == pytest.approx((35, 5, 10))
        if depth < 10:
            assert bodies.keys() == {"A", "B"}
            a, b = bodies["A"], bodies["B"]
            area = 5 if split else 25
            assert a.closed and a.volume_mm3 == pytest.approx(250 - area * depth)
            assert a.minimum == pytest.approx((0, 0, 0 if split else depth))
            assert a.maximum == pytest.approx((5, 5, 10))
            assert b.closed and b.volume_mm3 == pytest.approx(25 * (10 - depth))
            assert b.minimum == pytest.approx((10, 0, depth))
            assert b.maximum == pytest.approx((15, 5, 10))
        elif split:
            expected = (((0, 0, 0), (2, 5, 10)), ((3, 0, 0), (5, 5, 10)))
            assert len(bodies) == 2 and "B" not in bodies
            for body, (lo, hi) in zip(
                sorted(bodies.values(), key=lambda item: item.minimum[0]),
                expected,
                strict=True,
            ):
                assert body.closed and body.volume_mm3 == pytest.approx(100)
                assert body.minimum == pytest.approx(lo)
                assert body.maximum == pytest.approx(hi)
        else:
            assert not bodies
        return set(bodies)

    depth = ParameterIR("cut_depth_mm", LiteralIR(initial_depth), "mm")
    first = (
        Rectangle2DIR(1, 7, (2.5, 2.5)) if split else Rectangle2DIR(7, 7, (2.5, 2.5))
    )
    sketch = SketchIR(
        "Cutters",
        Plane.XY,
        (first, Rectangle2DIR(7, 7, (12.5, 2.5)), Rectangle2DIR(7, 7, (32.5, 2.5))),
    )
    tool = ShapeIR(ExtrudeIR(sketch, depth))
    root = ShapeIR(JointCutIR((roots[1], roots[0]), tool))
    model = ModelIR((*roots[2:], root))

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        expected = verify(backend, initial_depth)
        if include_sentinel:
            expected.add("Sentinel")
        assert set(result.created_bodies) == expected
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["B", "A"]
        assert wire["distance"] == "cut_depth_mm"
        assert wire["profiles"] == "all"
        assert wire["operation"] == "cut"
        assert len(result.created_features) == len(set(result.created_features))
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_depth)
        for depth in (5, 10, 2, 10, initial_depth):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": depth},
            )
            assert edit["errors"] == [], (depth, edit)
            verify(backend, depth)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, depth)
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == feature_name
            )


def test_joint_cut_adapter_without_initial_contact(
    native_case, native_session, native_query
):
    """Given: Two independently moved roots initially outside the cutter.
    When: Execute a joint cut and edit the saved move and cut depth.
    Then: The complete fixed result participates even without initial contact.
    """
    output, command = native_case("joint_cut_adapter_no_contact")
    design = output / "model.sc"
    shift = ParameterIR("shift_mm", LiteralIR(30), "mm")
    targets = []
    for name, x in (("A", 0), ("B", 10)):
        seed = ShapeIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        targets.append(ShapeIR(BodyMoveIR(seed, (shift, 0, 0)), name=name))
    sentinel = ShapeIR(BoxIR(2, 2, 4), position=(7.5, 2.5, 2), name="Sentinel")
    depth = ParameterIR("depth_mm", LiteralIR(3), "mm")
    sketch = SketchIR("Cutter", Plane.XY, (Rectangle2DIR(19, 7, (8.5, 2.5)),))
    tool = ShapeIR(ExtrudeIR(sketch, depth))
    model = ModelIR((sentinel, ShapeIR(JointCutIR(tuple(targets), tool))))
    values = {"shift_mm": 30, "depth_mm": 3}
    feature = None
    feature_name = None

    def verify(backend):
        offset, depth = values["shift_mm"], values["depth_mm"]
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured) == 3
        assert bodies.keys() == {"A", "B", "Sentinel"}
        fixed = bodies.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(16)
        assert fixed.minimum == pytest.approx((6.5, 1.5, 0))
        assert fixed.maximum == pytest.approx((8.5, 3.5, 4))
        for name, origin in (("A", 0), ("B", 10)):
            body = bodies[name]
            left = origin + offset
            overlap = max(0, min(left + 5, 18) - left)
            assert body.closed
            assert body.volume_mm3 == pytest.approx(250 - 5 * overlap * depth)
            assert body.minimum == pytest.approx(
                (left, 0, depth if overlap == 5 else 0)
            )
            assert body.maximum == pytest.approx((left + 5, 5, 10))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"A", "B", "Sentinel"}
        (wire,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["A", "B"]
        assert wire["distance"] == "depth_mm"
        assert wire["profiles"] == "all"
        assert len(result.created_features) == len(set(result.created_features))
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("shift_mm", 1),
            ("shift_mm", 5),
            ("depth_mm", 6),
            ("shift_mm", 30),
            ("shift_mm", 1),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
