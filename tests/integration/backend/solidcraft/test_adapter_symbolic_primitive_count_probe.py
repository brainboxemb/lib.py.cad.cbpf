"""Research symbolic primitive repeats with editable count and signed axes."""

import math

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives3d.cylinder import CylinderTranslator
from cbpf.backend.solidcraft.translators.primitives3d.sphere import SphereTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR, SphereIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.shared.geometry import Anchor, Axis


@pytest.mark.parametrize("kind", ["cylinder", "sphere"])
def test_symbolic_primitive_count_one(kind, native_case, native_session, native_query):
    """Given: A symbolic primitive seed and an initially one-member repeat.
    When: Apply the exact primitive feature and edit counts and dimensions.
    Then: The receiver retains the authored anchor and every active station.
    """
    output, command = native_case(f"symbolic_count_{kind}")
    design = output / "model.sc"
    join = kind == "cylinder"
    values = {"length_mm": 64 if join else 82, "width_mm": 25, "nx": 1, "ny": 1}
    if join:
        values["height_mm"] = 2
    params = {
        name: ParameterIR(name, LiteralIR(value), "" if name in {"nx", "ny"} else "mm")
        for name, value in values.items()
    }
    length, width = params["length_mm"], params["width_mm"]
    stock = ShapeIR(
        BoxIR(add_scalar(length, 18) if join else length, width, 2),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    if join:
        height = params["height_mm"]
        primitive = ShapeIR(CylinderIR(8, height, -Axis.Z), anchor=Anchor.BOTTOM)
        center = primitive.primitive_center_coordinates()
        seed = CylinderTranslator().translate(
            primitive.geometry,
            (
                add_scalar(center[0], add_scalar(scale_scalar(length, -0.5), 4)),
                add_scalar(center[1], -0.5),
                add_scalar(center[2], 2),
            ),
            "join",
            "Plate",
        )
        pitch = add_scalar(length, -8)
    else:
        seed = SphereTranslator().translate(
            SphereIR(1),
            (add_scalar(scale_scalar(length, 0.5), -6), scale_scalar(width, 0.5), -0.1),
            "cut",
            "Plate",
        )
        pitch = add_scalar(length, -12)

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        size, w, nx, ny = (values[key] for key in ("length_mm", "width_mm", "nx", "ny"))
        plate_length = size + 18 if join else size
        expected = plate_length * w * 2
        if join:
            h = values["height_mm"]
            expected += nx * math.pi * 16 * h
            xs = (-size / 2 + 4, size / 2 - 4)
            points = [(x, -0.5 + offset, 10) for x in xs for offset in (0, 5)]
            heights = [2 + h if i < nx else 2 for i in range(2) for _ in (0, 1)]
            heights[1] = heights[3] = 2
        else:
            expected -= nx * ny * math.pi * 0.9**2 * (1 - 0.9 / 3) / 2
            xs = (size / 2 - 6, -size / 2 + 6)
            points = [
                (x + offset, sign * (w / 2 - 0.2), -5)
                for x in xs
                for sign in (1, -1)
                for offset in (0, 1.2)
            ]
            heights = [
                -0.1 + math.sqrt(1 - 0.2**2) if i < nx and j < ny and offset == 0 else 0
                for i in range(2) for j in range(2) for offset in (0, 1.2)
            ]
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-plate_length / 2, -w / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (plate_length / 2, w / 2, 2 + values["height_mm"] if join else 2),
            abs=1e-5,
        )
        hits = native_query(
            backend,
            "view.pick",
            {"bodies": ["Plate"], "clouds": False,
             "rays": [
                 {"origin": list(point), "dir": [0, 0, -1 if join else 1]}
                 for point in points
             ]},
        )["hits"]
        assert len(hits) == len(points)
        for hit, (x, y, _), z in zip(hits, points, heights, strict=True):
            assert hit["point"] == pytest.approx((x, y, z), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock,)))
        for key in ("nx", "ny", "height_mm") if join else ("nx", "ny"):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": params[key].unit},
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
                "count1": "nx",
                "spacing1": native_scalar(pitch),
                "dir1": [1, 0, 0],
                "alignment": "right",
                "reversed": not join,
                "count2": "ny",
                "spacing2": native_scalar(width),
                "dir2": [0, 1, 0],
                "alignment2": "right",
                "reversed2": not join,
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [("nx", 2), ("length_mm", values["length_mm"] + 6), ("width_mm", 29)]
        edits += [("height_mm", 3)] if join else [("ny", 2)]
        edits += [("nx", 1), ("nx", 2), ("length_mm", values["length_mm"]), ("width_mm", 25)]
        edits += [("height_mm", 2)] if join else [("ny", 1), ("ny", 2)]
        for name, value in edits:
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            values[name] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
