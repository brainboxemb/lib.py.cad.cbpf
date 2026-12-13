"""Research receiver-bound sphere patterns on accepted S160."""

import math

import pytest

from cbpf.backend.solidcraft.translators.primitives3d.sphere import SphereTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import SphereIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.shared.geometry import Anchor


@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("initial_count", [1, 3])
def test_sphere_pattern_grid(
    operation, initial_count, native_case, native_session, native_query
):
    """Given: A sphere centered on the receiver top with symbolic XYZ and radius.
    When: Apply and repeat its observed material feature and edit saved parameters.
    Then: Measure the independent half-sphere volumes and exact surface stations.
    """
    output, command = native_case(f"sphere_grid_{operation}_{initial_count}")
    design = output / "model.sc"
    cut = operation == "cut"
    initial = {
        "length_mm": 100,
        "width_mm": 60,
        "thickness_mm": 5,
        "inset_mm": 20,
        "radius_mm": 2,
        "pitch_x_mm": 18,
        "pitch_y_mm": 20,
        "nx_count": initial_count,
        "ny_count": 1,
    }
    values = initial.copy()
    parameters = {
        name: ParameterIR(
            name, LiteralIR(value), "" if name.endswith("_count") else "mm"
        )
        for name, value in initial.items()
    }
    plate = ShapeIR(
        BoxIR(
            parameters["length_mm"],
            parameters["width_mm"],
            parameters["thickness_mm"],
        ),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    center = (
        add_scalar(
            scale_scalar(parameters["length_mm"], -0.5), parameters["inset_mm"]
        ),
        scale_scalar(parameters["pitch_y_mm"], -0.5),
        parameters["thickness_mm"],
    )
    seed = SphereTranslator().translate(
        SphereIR(parameters["radius_mm"]), center, operation, "Plate"
    )

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length, width, thickness = (
            values["length_mm"], values["width_mm"], values["thickness_mm"]
        )
        radius = values["radius_mm"]
        nx, ny = values["nx_count"], values["ny_count"]
        expected = length * width * thickness + (
            (-1 if cut else 1) * nx * ny * 2 * math.pi * radius**3 / 3
        )
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length / 2, -width / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (length / 2, width / 2, thickness if cut else thickness + radius),
            abs=1e-5,
        )
        x0 = -length / 2 + values["inset_mm"]
        y0 = -values["pitch_y_mm"] / 2
        points = []
        for i in range(3):
            for j in range(2):
                x = x0 + i * values["pitch_x_mm"]
                y = y0 + j * values["pitch_y_mm"]
                for offset, rise in (
                    # Do not query the singular spherical pole; the bounds
                    # and volume independently check the full hemisphere.
                    (-0.6 * radius, 0.8 * radius),
                    (0.3 * radius, math.sqrt(0.91) * radius),
                    (0.6 * radius, 0.8 * radius),
                    (radius + 1, 0),
                ):
                    z = thickness
                    if i < nx and j < ny:
                        z += -rise if cut else rise
                    points.append((x, y + offset, z))
        picks = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"], "clouds": False,
                "rays": [
                    {"origin": [x, y, 30], "dir": [0, 0, -1]} for x, y, _ in points
                ],
            },
        )
        assert picks["frame"] == "rays" and not picks.get("warnings")
        assert len(picks["hits"]) == len(points)
        for hit, point in zip(picks["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(point, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((plate,)))
        for key, value in initial.items():
            if key not in {"length_mm", "width_mm", "thickness_mm"}:
                native_query(
                    backend, "parameters.add",
                    {"name": key, "expression": value, "unit": parameters[key].unit},
                )
        wire = seed.to_dict()
        observed = native_query(backend, wire["command"], wire["params"])
        assert observed["bodies"] == ["Plate"]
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
                "count1": "nx_count", "spacing1": "pitch_x_mm",
                "dir1": [1, 0, 0], "alignment": "right", "reversed": False,
                "count2": "ny_count", "spacing2": "pitch_y_mm",
                "dir2": [0, 1, 0], "alignment2": "right", "reversed2": False,
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [
            ("nx_count", 3), ("ny_count", 2),
            ("length_mm", 106), ("width_mm", 64),
            ("thickness_mm", 6), ("inset_mm", 22),
            ("pitch_x_mm", 20), ("pitch_y_mm", 22),
            ("radius_mm", 3), ("nx_count", 1), ("ny_count", 1),
            ("nx_count", 3), ("ny_count", 2),
        ] + list(initial.items())
        for key, value in edits:
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
