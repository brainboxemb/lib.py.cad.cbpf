"""Research ordered cut and dependent fillet replay on one material receiver."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf.ir import BoxIR, ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR, EdgeModifierIR, Face
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Faces, Plane


@pytest.mark.parametrize("detached", [False, True])
def test_cut_fillet_circular_group(detached, native_case, native_session, native_query):
    """Given: A detached Combine cut or direct sketch cut and its upper rim fillet.
    When: Repeat the two observed features together, edit and reopen the model.
    Then: Compare all stations, volume and history with independent expectations;
          record a detached replay refusal without treating it as supported.
    """
    case = "combine" if detached else "direct"
    output, command = native_case(f"cut_fillet_group_{case}")
    design = output / "model.sc"
    diameter = ParameterIR("diameter_mm", LiteralIR(6), "mm")
    size = ParameterIR("blend_mm", LiteralIR(0.5), "mm")
    plate = ShapeIR(BoxIR(80, 80, 10), name="Plate")
    sketch = SketchIR(
        "Bore", Plane.XY if detached else Face(plate, Faces.TOP),
        (Circle2DIR(diameter, (20, 0)),),
        offset=-10 if detached else 0,
    )
    tool = ShapeIR(ExtrudeIR(sketch, 20 if detached else -20))
    cut = ShapeIR(BooleanIR(plate, tool, "cut"))
    seed = ShapeIR(
        EdgeModifierIR(
            cut, size, Edges("points", points=((23, 0, 5),)), kind="fillet"
        )
    )
    evidence = {"case": case, "observations": []}

    def observe(backend, n, d, c):
        bodies = backend.measure()
        radius = d / 2
        area = c**2 * (1 - math.pi / 4)
        moment = c**3 * (5 / 6 - math.pi / 4)
        expected = 64000 - n * (
            math.pi * radius**2 * 10 + 2 * math.pi * (radius * area + moment)
        )
        stations = sorted(
            (round(20 * math.cos(2 * math.pi * i / n), 5),
             round(20 * math.sin(2 * math.pi * i / n), 5))
            for i in range(n)
        )
        row = {
            "count": n, "diameter_mm": d, "blend_mm": c,
            "expected_mm3": expected,
            "bodies": [asdict(body) for body in bodies],
            "timeline": native_query(backend, "document.inspect", {}),
            "matches_expected": False,
        }
        if len(bodies) == 1 and bodies[0].name == "Plate":
            body = bodies[0]
            faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
            bores = [
                face for face in faces if face.get("cylinder")
                and math.isclose(face["cylinder"]["radius"], radius, abs_tol=1e-6)
            ]
            row["stations"] = sorted(
                tuple(round(v, 5) for v in face["cylinder"]["origin"][:2])
                for face in bores
            )
            row["matches_expected"] = (
                body.closed
                and math.isclose(body.volume_mm3, expected, abs_tol=1e-4, rel_tol=0)
                and body.minimum == pytest.approx((-40, -40, -5))
                and body.maximum == pytest.approx((40, 40, 5))
                and row["stations"] == stations
                and all(
                    face["area"] == pytest.approx(2 * math.pi * radius * (10 - c))
                    for face in bores
                )
            )
        evidence["observations"].append(row)
        (output / "group-result.json").write_text(json.dumps(evidence, indent=2))
        return row

    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((seed,)))
        assert executed.created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        cut_command = "solid.combine" if detached else "solid.extrude"
        assert sum(item["command"] == cut_command for item in commands) == 1
        names = [
            _feature_name(backend, native_query, kind)
            for kind in (cut_command, "solid.fillet")
        ]
        evidence["sources"] = names
        assert len(set(names)) == 2
        assert observe(backend, 1, 6, 0.5)["matches_expected"]
        native_query(
            backend, "parameters.add",
            {"name": "count_count", "expression": "4", "unit": ""},
        )
        try:
            reply = native_query(
                backend, "solid.pattern.circular",
                {"features": names, "count": "count_count", "angle": 360,
                 "axis": {"dir": [0, 0, 1]}},
            )
        except ForgeError as error:
            evidence["refusal"] = {"code": error.code, "message": str(error)}
            (output / "group-result.json").write_text(json.dumps(evidence, indent=2))
            if not detached:
                raise
            return
        evidence["pattern_reply"] = reply
        assert observe(backend, 4, 6, 0.5)["matches_expected"], evidence
        assert reply["created_bodies"] == [] and reply["removed_bodies"] == []
        assert reply["bodies"] == ["Plate"]
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        assert observe(backend, 4, 6, 0.5)["matches_expected"]
        for name, value, n, d, c in (
            ("count_count", 3, 3, 6, 0.5),
            ("count_count", 6, 6, 6, 0.5),
            ("diameter_mm", 7, 6, 7, 0.5),
            ("blend_mm", 0.7, 6, 7, 0.7),
            ("count_count", 4, 4, 7, 0.7),
            ("diameter_mm", 6, 4, 6, 0.7),
            ("blend_mm", 0.5, 4, 6, 0.5),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            assert observe(backend, n, d, c)["matches_expected"]
            if name == "count_count":
                saved = output / f"count-{n}.sc"
                backend.save(saved)
                native_query(backend, "doc.open", {"path": str(saved)})
                assert observe(backend, n, d, c)["matches_expected"]


def _feature_name(backend, query, command):
    (request,) = [
        row["request"] for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == command
    ]
    (response,) = [
        row["response"] for row in backend.trace
        if row.get("response", {}).get("id") == request["id"]
    ]
    identity = backend._payload(response["result"])["feature"]
    assert type(identity) is int and identity >= 0
    return query(backend, "timeline.inspect", {"feature": identity})["name"]
