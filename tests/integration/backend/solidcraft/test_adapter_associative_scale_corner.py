"""Measure owner-qualified vertex selection on an affine box."""

import itertools
import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, BodyRotateIR, ScaleIR
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.scale_pivot import ScalePivot


@pytest.mark.parametrize("corner", list(itertools.product((-1, 1), (-1, 1), (0, 1))))
@pytest.mark.verifies(
    "VER-SC-SHAPE-ASSOCIATIVE-SCALE-REPLAY", id="TEST-ASSOCIATIVE-SCALE-CORNERS"
)
def test_exact_affine_corner_replay(corner, native_case, native_session, native_query):
    """Given: A transformed box and an independent coincident corner.
    When: Bind its exact incident edges and scale, then rotate again.
    Then: Preserve the authored corner, origin and ownership through saved edits.
    """
    output, command = native_case(f"scale_affine_corner_{corner}")
    design = output / "model.sc"
    sx, sy, sz = corner
    values = {
        "length_mm": 6,
        "height_mm": 6,
        "position_mm": 10,
        "angle_deg": 30,
        "first_n": 1.5,
        "move_mm": 4,
        "second_n": 0.75,
        "last_deg": -20,
    }

    def parameter(name):
        unit = "mm" if name.endswith("_mm") else "deg" if name.endswith("_deg") else ""
        return ParameterIR(name, LiteralIR(values[name]), unit)

    def first_transform(point):
        x, y, z = point
        angle = math.radians(values["angle_deg"])
        c, s = math.cos(angle), math.sin(angle)
        px = values["position_mm"] + c * x - s * y
        py = 3 + s * x + c * y
        return (
            2 + values["first_n"] * (px - 2) + values["move_mm"],
            -3 + 0.5 * (py + 1),
            2 + 2 * z,
        )

    def pivot():
        return first_transform(
            (sx * values["length_mm"] / 2, sy * 2, sz * values["height_mm"])
        )

    point = pivot()
    stock = Shape3DIR(
        BoxIR(parameter("length_mm"), 4, parameter("height_mm")),
        position=(0, 3, 0),
        anchor="bottom",
        name="Stock",
    )
    shifted = Shape3DIR(
        BodyMoveIR(stock, (parameter("position_mm"), 0, 0)), name="Stock"
    )
    rotated = Shape3DIR(
        BodyRotateIR(shifted, (0, 0, parameter("angle_deg"))), name="Stock"
    )
    scaled = Shape3DIR(
        ScaleIR(rotated, (parameter("first_n"), 0.5, 2), (2, -1, 1)),
        name="Stock",
    )
    moved = Shape3DIR(BodyMoveIR(scaled, (parameter("move_mm"), -2, 3)), name="Stock")
    witness = Shape3DIR(
        BoxIR(2, 2, 2), position=tuple(v + 1 for v in point), name="A_Witness"
    )
    anchor = next(a for a in Anchor if a.vector == (sx, sy, 2 * sz - 1))
    associated = Shape3DIR(
        ScaleIR(
            moved,
            (parameter("second_n"), 1.25, 0.75),
            ScalePivot.vertex(anchor),
        ),
        name="Stock",
    )
    root = Shape3DIR(
        BodyRotateIR(associated, (0, 0, parameter("last_deg"))), name="Stock"
    )
    model = ModelIR((witness, root))

    def second_transform(p):
        factors = (values["second_n"], 1.25, 0.75)
        return tuple(
            o + f * (x - o)
            for o, f, x in zip(pivot(), factors, first_transform(p), strict=True)
        )

    def verify(backend):
        length, height, first, second = (
            values[key] for key in ("length_mm", "height_mm", "first_n", "second_n")
        )
        ox, oy, _ = second_transform((0, 0, 0))
        c = math.cos(math.radians(values["last_deg"]))
        s = math.sin(math.radians(values["last_deg"]))
        corners = []
        for p in itertools.product((-length / 2, length / 2), (-2, 2), (0, height)):
            px, py, pz = second_transform(p)
            corners.append(
                (
                    ox + c * (px - ox) - s * (py - oy),
                    oy + s * (px - ox) + c * (py - oy),
                    pz,
                )
            )
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "A_Witness"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(
            tuple(min(p[i] for p in corners) for i in range(3)), abs=1e-5
        )
        assert body.maximum == pytest.approx(
            tuple(max(p[i] for p in corners) for i in range(3)), abs=1e-5
        )
        assert body.volume_mm3 == pytest.approx(
            length * 4 * height * first * second * 1.25 * 0.75
        )
        sentinel = measured["A_Witness"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx(point, abs=1e-5)
        assert sentinel.maximum == pytest.approx(tuple(v + 2 for v in point), abs=1e-5)
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"Stock", "A_Witness"}
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in result.created_features
        ]
        transforms = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.scale"
        ]
        assert len(transforms) == 2
        selected = transforms[1]
        assert selected["bodies"] == ["Stock"]
        assert selected["factors"] == ["second_n", 1.25, 0.75]
        assert "origin" not in selected
        assert selected["about"]["type"] == "vertex"
        assert selected["about"]["at"] == pytest.approx(point, abs=1e-5)
        assert len(set(selected["about"]["edges"])) == 3
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value, reopen in (
            ("angle_deg", 65, False),
            ("length_mm", 9, False),
            ("height_mm", 8, True),
            ("position_mm", 15, False),
            ("first_n", 2, False),
            ("move_mm", 7, False),
            ("second_n", 1.5, True),
            ("last_deg", 80, False),
            ("angle_deg", -35, True),
            ("first_n", 0.75, False),
            ("second_n", 0.5, True),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            if reopen:
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)
