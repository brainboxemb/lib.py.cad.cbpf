"""Measure direct SolidCraft symbolic cylinder cuts before changing composition."""

import math

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives3d.cylinder import CylinderTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.shared.geometry import Anchor, Axis


@pytest.mark.parametrize("axis", [Axis.Z, -Axis.Z])
def test_symbolic_cylinder_cut_grid(axis, native_case, native_session, native_query):
    """Given: A direct cylindrical pocket with parameter-dependent position.
    When: Repeat the cut and edit count, pitch, position, depth and diameter.
    Then: Measure the original receiver and every pocket across saved reopening.
    """
    output, command = native_case(f"symbolic_cylinder_cut_grid_{axis == Axis.Z}")
    design = output / "model.sc"
    values = {
        "length_mm": 64,
        "width_mm": 30,
        "inset_mm": 8,
        "height_mm": 4,
        "diameter_mm": 6,
        "depth_mm": 2,
        "pitch_x_mm": 48,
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
    stock = ShapeIR(
        BoxIR(parameters["length_mm"], parameters["width_mm"], 5),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    cylinder = ShapeIR(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"], axis),
        anchor=Anchor.BOTTOM,
    )
    cx, cy, cz = cylinder.primitive_center_coordinates()
    center = (
        add_scalar(
            cx,
            add_scalar(scale_scalar(parameters["length_mm"], -0.5), parameters["inset_mm"]),
        ),
        add_scalar(cy, scale_scalar(parameters["pitch_y_mm"], -0.5)),
        add_scalar(cz, add_scalar(5, scale_scalar(parameters["depth_mm"], -1))),
    )
    seed = CylinderTranslator().translate(cylinder.geometry, center, "cut", "Plate")

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length, width = values["length_mm"], values["width_mm"]
        radius = values["diameter_mm"] / 2
        depth = values["depth_mm"]
        nx, ny = values["nx_count"], values["ny_count"]
        expected = 5 * length * width - nx * ny * math.pi * radius**2 * depth
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length / 2, -width / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx((length / 2, width / 2, 5), abs=1e-5)
        x0 = -length / 2 + values["inset_mm"]
        y0 = -values["pitch_y_mm"] / 2
        stations = [
            (i, j, x0 + i * values["pitch_x_mm"], y0 + j * values["pitch_y_mm"])
            for i in range(2)
            for j in range(2)
        ]
        points = [
            (x + offset, y, 5 - depth if i < nx and j < ny and offset == 0 else 5)
            for i, j, x, y in stations
            for offset in (0, 4)
        ]
        picks = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 20], "dir": [0, 0, -1]} for x, y, _ in points
                ],
            },
        )
        assert picks["frame"] == "rays" and not picks.get("warnings")
        assert len(picks["hits"]) == len(points)
        for hit, expected_point in zip(picks["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(expected_point, abs=1e-5)
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        walls = [face for face in faces if face.get("cylinder")]
        assert len(walls) >= nx * ny
        for i, j, x, y in stations:
            matched = [
                face
                for face in walls
                if face["cylinder"]["origin"][:2] == pytest.approx((x, y), abs=1e-5)
                and face["cylinder"]["radius"] == pytest.approx(radius, abs=1e-5)
            ]
            if i >= nx or j >= ny:
                assert not matched
                continue
            assert matched
            area = sum(face["area"] for face in matched)
            assert area == pytest.approx(2 * math.pi * radius * depth, abs=1e-4)
            centroid = sum(face["area"] * face["centroid"][2] for face in matched) / area
            assert centroid == pytest.approx(5 - depth / 2, abs=1e-4)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock,)))
        for key, value in values.items():
            if key not in {"length_mm", "width_mm"}:
                native_query(
                    backend,
                    "parameters.add",
                    {"name": key, "expression": value, "unit": parameters[key].unit},
                )
        request = seed.to_dict()
        observed = native_query(backend, request["command"], request["params"])
        assert observed["bodies"] == ["Plate"]
        assert observed["changed_bodies"] == ["Plate"]
        assert observed["created_bodies"] == observed["removed_bodies"] == []
        identity = observed["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert isinstance(name, str) and name
        repeated = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": "nx_count",
                "spacing1": native_scalar(parameters["pitch_x_mm"]),
                "dir1": [1, 0, 0],
                "alignment": "right",
                "reversed": False,
                "count2": "ny_count",
                "spacing2": native_scalar(parameters["pitch_y_mm"]),
                "dir2": [0, 1, 0],
                "alignment2": "right",
                "reversed2": False,
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("nx_count", 2),
            ("ny_count", 2),
            ("length_mm", 68),
            ("width_mm", 34),
            ("inset_mm", 9),
            ("pitch_x_mm", 50),
            ("pitch_y_mm", 14),
            ("depth_mm", 3),
            ("height_mm", 5),
            ("diameter_mm", 7),
            ("nx_count", 1),
            ("ny_count", 1),
            ("nx_count", 2),
            ("ny_count", 2),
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
