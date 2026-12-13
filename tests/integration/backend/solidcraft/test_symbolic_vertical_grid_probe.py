"""Research symbolically placed cylinder features on vertical grids."""

import math

import pytest

from cbpf.backend.solidcraft.translators.primitives3d.cylinder import CylinderTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.shared.geometry import Axis


@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("plane", ["XZ", "YZ"])
@pytest.mark.parametrize("layout", ["start", "mixed"])
def test_symbolic_vertical_grid(
    operation, plane, layout, native_case, native_session, native_query
):
    """Given: A symbolic cylinder crossing a vertical receiver face.
    When: Apply and repeat the material feature on XZ or YZ and edit saved parameters.
    Then: Preserve the measured station positions, half-cylinder volumes and bounds.
    """
    output, command = native_case(f"symbolic_vertical_grid_{plane}_{operation}_{layout}")
    design = output / "model.sc"
    cut = operation == "cut"
    u, v, normal = (0, 2, 1) if plane == "XZ" else (1, 2, 0)
    axis = Axis.Y if plane == "XZ" else Axis.X
    if cut:
        axis = -axis
    initial = {
        "length_mm": 70, "width_mm": 50, "thickness_mm": 6,
        "inset_mm": 12, "diameter_mm": 4, "height_mm": 4,
        "pitch_u_mm": 22, "pitch_v_mm": 18,
        "nu_count": 1, "nv_count": 1,
    }
    mixed = layout == "mixed"
    if mixed:
        initial.update(length_mm=110, width_mm=100, inset_mm=51)
    values = initial.copy()
    parameters = {
        name: ParameterIR(
            name, LiteralIR(value), "" if name.endswith("_count") else "mm"
        )
        for name, value in initial.items()
    }

    def xyz(a, b, c):
        result = [0, 0, 0]
        result[u], result[v], result[normal] = a, b, c
        return tuple(result)

    plate = ShapeIR(
        BoxIR(*xyz(
            parameters["length_mm"], parameters["width_mm"], parameters["thickness_mm"]
        )),
        name="Plate",
    )
    center = xyz(
        add_scalar(scale_scalar(parameters["length_mm"], -0.5), parameters["inset_mm"]),
        scale_scalar(parameters["pitch_v_mm"], 0.5 if mixed else -0.5),
        scale_scalar(parameters["thickness_mm"], 0.5),
    )
    command_seed = CylinderTranslator().translate(
        CylinderIR(parameters["diameter_mm"], parameters["height_mm"], axis),
        center, operation, "Plate",
    )

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        length, width, thickness = (
            values["length_mm"], values["width_mm"], values["thickness_mm"]
        )
        r, h = values["diameter_mm"] / 2, values["height_mm"]
        nu, nv = values["nu_count"], values["nv_count"]
        expected = length * width * thickness + (
            (-1 if cut else 1) * nu * nv * math.pi * r**2 * h / 2
        )
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx(
            xyz(-length / 2, -width / 2, -thickness / 2), abs=1e-5
        )
        assert body.maximum == pytest.approx(
            xyz(length / 2, width / 2, thickness / 2 if cut else (thickness + h) / 2),
            abs=1e-5,
        )
        a0 = -length / 2 + values["inset_mm"]
        b0 = values["pitch_v_mm"] * (0.5 if mixed else -0.5)
        if mixed:
            # Independent explicit physical offsets, including the even-count extra station.
            u_offsets = {1: (0,), 3: (-1, 0, 1), 4: (-2, -1, 0, 1)}[nu]
            v_offsets = {1: (0,), 2: (-1, 0), 3: (-2, -1, 0)}[nv]
            samples_u, samples_v = range(-2, 3), range(-2, 2)
        else:
            u_offsets, v_offsets = range(nu), range(nv)
            samples_u, samples_v = range(2), range(2)
        points = []
        origins = []
        for i in samples_u:
            for j in samples_v:
                a, b = a0 + i * values["pitch_u_mm"], b0 + j * values["pitch_v_mm"]
                for offset in (0, r + 1):
                    face = thickness / 2
                    if i in u_offsets and j in v_offsets and offset == 0:
                        face += -h / 2 if cut else h / 2
                    points.append(xyz(a + offset, b, face))
                    origins.append(xyz(a + offset, b, 30))
        observed = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"], "clouds": False,
                "rays": [
                    {"origin": list(origin), "dir": list(xyz(0, 0, -1))}
                    for origin in origins
                ],
            },
        )
        assert observed["frame"] == "rays" and not observed.get("warnings")
        assert len(observed["hits"]) == len(points)
        for hit, point in zip(observed["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(point, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((plate,)))
        for key, value in initial.items():
            if key not in {"length_mm", "width_mm", "thickness_mm"}:
                native_query(
                    backend, "parameters.add",
                    {"name": key, "expression": value, "unit": parameters[key].unit},
                )
        wire = command_seed.to_dict()
        observed = native_query(backend, wire["command"], wire["params"])
        assert observed["bodies"] == ["Plate"]
        assert observed["created_bodies"] == observed["removed_bodies"] == []
        identity = observed["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert isinstance(name, str) and name
        repeated = native_query(
            backend, "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": "nu_count", "spacing1": "pitch_u_mm",
                "dir1": list(xyz(1, 0, 0)),
                "alignment": "center" if mixed else "right", "reversed": mixed,
                "count2": "nv_count", "spacing2": "pitch_v_mm",
                "dir2": list(xyz(0, 1, 0)),
                "alignment2": "left" if mixed else "right", "reversed2": False,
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
            ("nu_count", 2), ("nv_count", 2),
            ("length_mm", 76), ("width_mm", 54), ("thickness_mm", 8),
            ("inset_mm", 14), ("pitch_u_mm", 24), ("pitch_v_mm", 20),
            ("diameter_mm", 5), ("height_mm", 6),
            ("nu_count", 1), ("nv_count", 1),
            ("nu_count", 2), ("nv_count", 2),
        ]
        if mixed:
            edits = [
                ("nu_count", 3), ("nv_count", 3), ("nu_count", 4),
                ("length_mm", 116), ("width_mm", 104), ("thickness_mm", 8),
                ("inset_mm", 56), ("pitch_u_mm", 24), ("pitch_v_mm", 20),
                ("diameter_mm", 5), ("height_mm", 6),
                ("nu_count", 1), ("nv_count", 1),
                ("nu_count", 4), ("nv_count", 2),
            ]
        edits += list(initial.items())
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
