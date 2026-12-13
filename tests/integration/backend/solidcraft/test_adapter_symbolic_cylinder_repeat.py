"""Measure a symbolically placed applied cylinder repeat through neutral IR."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.ir.shape import BodyMoveIR, BodyPatternIR, BooleanIR
from cbpf.shared.geometry import Anchor, Axis


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-GEOMETRY", id="TEST-SHAPE-SYMBOLIC-CYLINDER-GEOMETRY"
)
@pytest.mark.parametrize("axis", [Axis.Z, -Axis.Z])
def test_symbolic_cylinder_repeat(axis, native_case, native_session, native_query):
    """Given: A symbolic cylinder join and an initial one-member grid.
    When: Edit both counts and pitches, plate and cylinder sizes, save and reopen.
    Then: The exact receiver alone retains all expected stations and volume.
    """
    output, command = native_case(f"symbolic_cylinder_repeat_{axis == Axis.Z}")
    design = output / "model.sc"
    values = {
        "length_mm": 64,
        "width_mm": 25,
        "inset_mm": 4,
        "height_mm": 2,
        "diameter_mm": 8,
        "pitch_x_mm": 56,
        "pitch_y_mm": 12,
        "nx_count": 1,
        "ny_count": 1,
    }
    parameters = {
        name: ParameterIR(
            name, LiteralIR(value), "" if name.endswith("_count") else "mm"
        )
        for name, value in values.items()
    }
    plate = ShapeIR(
        BoxIR(add_scalar(parameters["length_mm"], 18), parameters["width_mm"], 2),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    seed = ShapeIR(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"], axis),
        anchor=Anchor.BOTTOM,
    )
    tool = ShapeIR(
        BodyMoveIR(
            seed,
            (
                add_scalar(
                    scale_scalar(parameters["length_mm"], -0.5),
                    parameters["inset_mm"],
                ),
                scale_scalar(parameters["pitch_y_mm"], -0.5),
                2,
            ),
        )
    )
    joined = ShapeIR(BooleanIR(plate, tool, "join"))
    root = ShapeIR(
        BodyPatternIR(
            joined,
            "rectangular",
            (parameters["nx_count"], parameters["ny_count"]),
            (parameters["pitch_x_mm"], parameters["pitch_y_mm"]),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_ref=0,
        )
    )
    model = ModelIR((root,))
    authored = model.to_dict()

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length = values["length_mm"] + 18
        width = values["width_mm"]
        height = values["height_mm"]
        radius = values["diameter_mm"] / 2
        nx, ny = values["nx_count"], values["ny_count"]
        expected = 2 * length * width + nx * ny * math.pi * radius**2 * height
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length / 2, -width / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (length / 2, width / 2, 2 + height), abs=1e-5
        )
        x0 = -values["length_mm"] / 2 + values["inset_mm"]
        y0 = -values["pitch_y_mm"] / 2
        stations = [
            (i, j, x0 + i * values["pitch_x_mm"], y0 + j * values["pitch_y_mm"])
            for i in range(2)
            for j in range(2)
        ]
        points = [
            (x + offset, y, 2 + height if i < nx and j < ny and offset == 0 else 2)
            for i, j, x, y in stations
            for offset in (0, 5)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 20], "dir": [0, 0, -1]}
                    for x, y, _ in points
                ],
            },
        )["hits"]
        assert len(hits) == len(points)
        for hit, expected_point in zip(hits, points, strict=True):
            assert hit["point"] == pytest.approx(expected_point, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert result.created_bodies == ("Plate",)
        assert model.to_dict() == authored
        commands = [item.to_dict() for item in backend.last_commands]
        (cylinder,) = [
            row for row in commands if row["command"] == "solid.cylinder"
        ]
        assert cylinder["params"]["operation"] == "join"
        assert cylinder["params"]["targets"] == ["Plate"]
        assert "length_mm" in cylinder["params"]["base"][0]
        assert "inset_mm" in cylinder["params"]["base"][0]
        assert "pitch_y_mm" in cylinder["params"]["base"][1]
        assert cylinder["params"]["diameter"] == "diameter_mm"
        assert cylinder["params"]["height"] == "height_mm"
        (pattern,) = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        assert pattern["params"]["features"] == [_observed_seed(backend, native_query)]
        assert pattern["params"]["count1"] == "nx_count"
        assert pattern["params"]["count2"] == "ny_count"
        assert pattern["params"]["spacing1"] == "pitch_x_mm"
        assert pattern["params"]["spacing2"] == "pitch_y_mm"
        assert "bodies" not in pattern["params"]
        assert not any(
            row["command"] in {"solid.combine", "solid.move"} for row in commands
        )
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for name, value in (
            ("nx_count", 2),
            ("ny_count", 2),
            ("length_mm", 68),
            ("width_mm", 29),
            ("inset_mm", 5),
            ("pitch_x_mm", 58),
            ("pitch_y_mm", 14),
            ("height_mm", 3),
            ("diameter_mm", 7),
            ("nx_count", 1),
            ("nx_count", 2),
            ("ny_count", 1),
            ("ny_count", 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            values[name] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


def _observed_seed(backend, native_query):
    (request,) = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == "solid.cylinder"
    ]
    (response,) = [
        row["response"]
        for row in backend.trace
        if row.get("response", {}).get("id") == request["id"]
    ]
    identity = backend._payload(response["result"])["feature"]
    assert type(identity) is int and identity >= 0
    return native_query(backend, "timeline.inspect", {"feature": identity})["name"]
