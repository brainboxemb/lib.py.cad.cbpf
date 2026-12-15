"""Research oriented convex retention after editable plane rotation."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import SplitIR
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize("side", [-1, 1])
def test_retain_oriented_convex_side(side, native_case, native_session, native_query):
    """Given: A convex box partitioned by a parameterized angled plane.
    When: Remove the opposite side and edit the plane past a normal reversal.
    Then: Retain the intended oriented side and recover an invalid plane edit.
    """
    output, command = native_case(f"split_oriented_keep_{side}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    section = ParameterIR("section_mm", LiteralIR(2), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(30), "deg")
    stock = ShapeIR(BoxIR(20, 8, height), anchor="bottom", name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    plane = ConstructionPlaneIR(Plane.YZ, (section, 0, 0), ((0, 0, angle),))
    model = ModelIR((witness, ShapeIR(SplitIR(stock, plane))))
    values = {"height_mm": 6, "section_mm": 2, "angle_deg": 30}

    def expected(side):
        theta = math.radians(values["angle_deg"])
        nx, ny = math.cos(theta), math.sin(theta)
        x, h = values["section_mm"], values["height_mm"]
        corners = [(-10, -4), (10, -4), (10, 4), (-10, 4)]
        polygon = []
        for a, b in zip(corners, corners[1:] + corners[:1], strict=True):
            da = side * (nx * (a[0] - x) + ny * a[1])
            db = side * (nx * (b[0] - x) + ny * b[1])
            if da >= 0:
                polygon.append(a)
            if (da < 0 < db) or (db < 0 < da):
                fraction = da / (da - db)
                polygon.append(
                    tuple(u + fraction * (v - u) for u, v in zip(a, b, strict=True))
                )
        assert len(polygon) >= 3
        area = (
            abs(
                sum(
                    a[0] * b[1] - a[1] * b[0]
                    for a, b in zip(polygon, polygon[1:] + polygon[:1], strict=True)
                )
            )
            / 2
        )
        xs, ys = zip(*polygon, strict=True)
        return (min(xs), min(ys), 0), (max(xs), max(ys), h), area * h

    def verify(backend):
        measured = {body.name: body for body in backend.measure()}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        witness_body = measured.pop("Sentinel")
        assert witness_body.closed and witness_body.volume_mm3 == pytest.approx(8)
        assert witness_body.minimum == pytest.approx((49, -1, 0))
        assert witness_body.maximum == pytest.approx((51, 1, 2))
        assert set(measured) == {kept}
        body = measured[kept]
        lo, hi, volume = expected(side)
        assert body.closed
        assert body.minimum == pytest.approx(lo, abs=1e-5)
        assert body.maximum == pytest.approx(hi, abs=1e-5)
        assert body.volume_mm3 == pytest.approx(volume, rel=1e-6)
        for identity, name in ((partition, partition_name), (removal, removal_name)):
            row = native_query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert len(result.created_bodies) == 3
        (created,) = set(result.created_bodies) - {"Stock", "Sentinel"}
        kept, discarded = ("Stock", created) if side > 0 else (created, "Stock")
        partition = result.created_features[-1]
        partition_name = native_query(
            backend, "timeline.inspect", {"feature": partition}
        )["name"]
        response = native_query(
            backend, "solid.remove", {"bodies": [discarded], "name": "RetainSide"}
        )
        removal = response["feature"]
        assert type(removal) is int and removal != partition
        assert response["removed_bodies"] == [discarded]
        assert not response["created_bodies"]
        removal_name = native_query(
            backend, "timeline.inspect", {"feature": removal}
        )["name"]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        failed = native_query(
            backend,
            "parameters.change",
            {"name": "section_mm", "expression": 40},
        )
        assert any(
            error["feature"] == partition_name and "does not cut" in error["error"]
            for error in failed["errors"]
        ), failed
        for key, value in (
            ("section_mm", 2),
            ("angle_deg", 60),
            ("section_mm", -1),
            ("height_mm", 9),
            ("angle_deg", -45),
            ("angle_deg", 90),
            ("angle_deg", 135),
            ("angle_deg", 180),
            ("angle_deg", 225),
            ("angle_deg", 270),
            ("section_mm", 2),
            ("height_mm", 6),
            ("angle_deg", 30),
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
