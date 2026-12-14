"""Measure an editable plane partition and its exact material inventory."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import SplitIR
from cbpf.shared.geometry import Anchor, Plane


@pytest.mark.verifies("VER-SC-SHAPE-PLANE-PARTITION-REPLAY", id="TEST-SPLIT-REPLAY")
def test_partition_saved_plane_and_height(native_case, native_session, native_query):
    """Given: A box and separate witness with an editable partition plane.
    When: Change plane position and height and reopen the saved document.
    Then: Preserve the full material volume, exact bounds and managed feature.
    """
    output, command = native_case("split_replay")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(7), "mm")
    stock = ShapeIR(
        BoxIR(20, 8, height),
        position=(10, 0, 0),
        anchor=Anchor.BOTTOM,
        name="Stock",
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(40, 0, 0), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0))
    model = ModelIR((witness, ShapeIR(SplitIR(stock, plane))))
    values = {"height_mm": 6, "section_mm": 7}

    def verify(backend):
        h, x = values["height_mm"], values["section_mm"]
        bodies = {body.name: body for body in backend.measure()}
        assert len(bodies) == 3
        sentinel = bodies.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((39, -1, -1))
        assert sentinel.maximum == pytest.approx((41, 1, 1))
        left, right = sorted(bodies.values(), key=lambda body: body.minimum[0])
        assert left.closed and right.closed
        assert left.minimum == pytest.approx((0, -4, 0))
        assert left.maximum == pytest.approx((x, 4, h))
        assert right.minimum == pytest.approx((x, -4, 0))
        assert right.maximum == pytest.approx((20, 4, h))
        assert left.volume_mm3 == pytest.approx(8 * h * x)
        assert right.volume_mm3 == pytest.approx(8 * h * (20 - x))
        assert left.volume_mm3 + right.volume_mm3 == pytest.approx(160 * h)
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == {*bodies, "Sentinel"}

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        verify(backend)
        assert len(result.created_bodies) == 3
        wire = [item.to_dict() for item in backend.last_commands]
        (split,) = [
            row["params"] for row in wire if row["command"] == "solid.split_body"
        ]
        assert split["body"] == "Stock"
        assert type(split["plane"]) is int
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (("section_mm", 13), ("height_mm", 9), ("section_mm", 7)):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": key, "expression": value},
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == feature_name
            )
