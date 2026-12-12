"""Research only: distinguish floor identity from exact boundary classification."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf import Face, Faces, ForgeError
from cbpf.backend.solidcraft.faces import shell_descendants
from cbpf.backend.solidcraft.hole_entry import entry_rays, validate_entry
from cbpf.backend.solidcraft.shell_faces import shell_face_name

_TRAY = """
from cbpf import BOTTOM, Box, Faces, Hole, Vector

body = Box(60, 40, 20, anchor=BOTTOM, name="Tray")
body = body.shell(2, open=Faces.TOP)
body = body + Hole(d=8, direction=Vector(0, 0, -1)).at(0, 0, 2)
body = body + Box(10, 10, 2, anchor=BOTTOM).move(x=33)
"""

_SPLIT = """
from cbpf import BOTTOM, Box, Circle2D, Edges, Faces, Sketch, Text2D

width_mm = 95
depth_mm = 66
height_mm = 24
wall_mm = 2
radius_mm = 5
body = Box(width_mm, depth_mm, height_mm, anchor=BOTTOM, name="Tray")
body = body.fillet(radius_mm, edges=Edges.VERTICAL)
body = body.shell(wall_mm, open=Faces.TOP)
with Sketch("Front port", plane=body.face(Faces.OUTER_FRONT)) as port:
    Circle2D(d=4).move(y=12)
body = body - port.extrude(-wall_mm)
with Sketch("Outer floor vent", plane=body.face(Faces.OUTER_BOTTOM)) as vent:
    Circle2D(d=4).move(x=20)
body = body - vent.extrude(-wall_mm)
with Sketch("Inner floor", plane=body.face(Faces.INNER_BOTTOM)) as label:
    Text2D("IO", height=6).move(x=-10, y=-3)
body = body - label.extrude(-0.6)
"""


def _query_result(backend, query, command, params):
    try:
        return {"result": query(backend, command, params)}
    except ForgeError as error:
        assert error.code == "BACKEND_COMMAND_FAILED", error
        return {"error": {"code": error.code, "message": str(error)}}


@pytest.mark.parametrize("case", ["tray", "split"])
def test_shell_floor_query_observations(case, native_case, forge_session, native_query):
    """Given: A tray with a vent and exterior tab, or two split floor faces.
    When: Compare read-only exact ray and point-classification observations.
    Then: Retain actual face identities and errors without changing the model.
          Record differences rather than accepting a new Boss contract.
    """
    output, command = native_case(f"shell_floor_query_{case}")
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(_TRAY if case == "tray" else _SPLIT)
        execution = forge.execute(model)
        assert execution.created_bodies == ("Tray",)
        (body,) = forge.measure()
        assert body.name == "Tray" and body.closed
        if case == "tray":
            expected = 60 * 40 * 20 - 56 * 36 * 18 - 32 * math.pi + 160
        else:
            outer = 95 * 66 - (4 - math.pi) * 25
            inner = 91 * 62 - (4 - math.pi) * 9
            expected = outer * 24 - inner * 22 - 16 * math.pi - 30.9410358408 * 0.6
        assert body.volume_mm3 == pytest.approx(expected, rel=0, abs=1e-4)
        revision = native_query(backend, "document.revision", {})
        topology = native_query(backend, "model.faces", {"body": "Tray"})
        reference = Face(model.objects[0], Faces.INNER_BOTTOM)
        name = shell_face_name(reference, backend._solid_executor.topology.shell_faces)
        candidates = shell_descendants(reference, "Tray", topology, name)
        assert len(candidates) == (1 if case == "tray" else 2)
        assert all(face.exact and face.name for face in candidates)
        assert all(face.point[2] == pytest.approx(2) for face in candidates)
        if case == "tray":
            points = {
                "interior": (10, 0, 2),
                "vent_center": (0, 0, 2),
                "vent_rim": (4, 0, 2),
                "wall_edge": (28, 0, 2),
                "wall_corner": (28, 18, 2),
                "coplanar_tab": (34, 0, 2),
                "inside_wall": (29, 0, 2),
            }
        else:
            points = {
                f"descendant_{index}": face.point
                for index, face in enumerate(candidates)
            }
        records = []
        for label, point in points.items():
            params = {"body": "Tray", "points": [list(point)]}
            classification = native_query(backend, "inspect.classify_points", params)
            assert classification["body"] == "Tray"
            assert len(classification["results"]) == 1
            row = {
                "case": label,
                "point": point,
                "classification": classification,
                "named": {},
            }
            for face in candidates:
                row["named"][face.name] = _query_result(
                    backend, native_query, "inspect.classify_points",
                    {**params, "face": face.name},
                )
            try:
                rays = entry_rays(point, topology)
                picks = native_query(
                    backend, "view.pick",
                    {"rays": rays, "bodies": ["Tray"], "clouds": False},
                )
                row["rays"] = picks
                row["ray_face"] = validate_entry("Tray", point, picks, topology)
            except ForgeError as error:
                row["ray_error"] = {"code": error.code, "message": str(error)}
            records.append(row)
        assert native_query(backend, "document.revision", {}) == revision
        assert forge.measure() == (body,)
        evidence = {
            "body": asdict(body),
            "floor_candidates": [asdict(face) for face in candidates],
            "observations": records,
            "read_only": True,
        }
        (output / "floor-query.json").write_text(json.dumps(evidence, indent=2))
        print("FLOOR_QUERY_OBSERVATIONS", json.dumps(evidence))


@pytest.mark.parametrize(
    ("case", "point"),
    [
        ("interior", (10, 0, 2)),
        ("vent_rim", (4, 0, 2)),
        ("wall_edge", (28, 0, 2)),
        ("wall_corner", (28, 18, 2)),
    ],
)
@pytest.mark.parametrize("explicit", [False, True])
def test_direct_boss_geometry(
    case, point, explicit, native_case, forge_session, native_query
):
    """Given: The original floor and an entry proven to be on it.
    When: Send plastic.boss directly, with omitted or upward direction.
    Then: Record the actual feature result and independent geometry.
          Do not turn observed boundary outcomes into a new contract.
    """
    output, command = native_case(f"direct_floor_boss_{case}_{explicit}")
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(_TRAY)
        assert forge.execute(model).created_bodies == ("Tray",)
        (before,) = forge.measure()
        topology = native_query(backend, "model.faces", {"body": "Tray"})
        reference = Face(model.objects[0], Faces.INNER_BOTTOM)
        name = shell_face_name(reference, backend._solid_executor.topology.shell_faces)
        (floor,) = shell_descendants(reference, "Tray", topology, name)
        membership = native_query(
            backend,
            "inspect.classify_points",
            {"body": "Tray", "points": [list(point)], "face": floor.name},
        )
        assert membership["results"] == [
            {"class": "on", "face": floor.name, "normal": [0, 0, 1]}
        ]
        params = {
            "body": "Tray", "position": list(point), "diameter": 6,
            "height": 4, "hole_diameter": 2.5,
        }
        if explicit:
            params["direction"] = [0, 0, 1]
        row = _query_result(backend, native_query, "plastic.boss", params)
        row.update(case=case, explicit_direction=explicit, before=asdict(before))
        after = backend.measure()
        row["after"] = [asdict(body) for body in after]
        row["timeline"] = native_query(backend, "document.inspect", {})
        if "result" in row:
            assert len(after) == 1 and after[0].closed and after[0].name == "Tray"
            row["added_mm3"] = after[0].volume_mm3 - before.volume_mm3
            faces = native_query(backend, "model.faces", {"body": "Tray"})
            row["boss_cylinders"] = [
                face["cylinder"]
                for face in faces["faces"]
                if face.get("cylinder")
                and any(
                    math.isclose(face["cylinder"]["radius"], radius, abs_tol=1e-6)
                    for radius in (3, 1.25)
                )
            ]
            if case == "interior":
                assert row["added_mm3"] == pytest.approx(
                    math.pi * (9 - 1.25**2) * 4, rel=0, abs=1e-5
                )
        else:
            assert after == (before,)
        (output / "direct-boss.json").write_text(json.dumps(row, indent=2))
        print("DIRECT_BOSS_OBSERVATION", json.dumps(row))


def test_direct_floor_boss_saved_edits(
    native_case, forge_session, native_session, native_query
):
    """Given: A shell floor and a direct Boss with its explicit upward normal.
    When: Save, reopen, edit wall thickness and Boss height, and restore both.
    Then: The closed receiver matches independent volume and material checks.
          Record the support behavior without changing the Boss contract.
    """
    output, command = native_case("direct_floor_boss_saved_edits")
    source = """
from cbpf import BOTTOM, Box, Faces

wall_mm = 2
body = Box(60, 40, 20, anchor=BOTTOM, name="Tray").shell(wall_mm, open=Faces.TOP)
"""
    observations = []

    def verify(backend, wall, height):
        (body,) = backend.measure()
        expected = 60 * 40 * 20 - (60 - 2 * wall) * (40 - 2 * wall) * (20 - wall)
        expected += math.pi * (9 - 1.25**2) * height
        assert body.name == "Tray" and body.closed
        assert body.minimum == pytest.approx((-30, -20, 0))
        assert body.maximum == pytest.approx((30, 20, 20))
        assert body.volume_mm3 == pytest.approx(expected, rel=0, abs=1e-4)
        points = [
            [10, 0, wall - 0.1],
            [10, 0, wall + 0.1],
            [12, 0, wall + height - 0.1],
            [12, 0, wall + height + 0.1],
        ]
        classification = native_query(
            backend, "inspect.classify_points", {"body": "Tray", "points": points}
        )
        assert classification["body"] == "Tray"
        assert [row["class"] for row in classification["results"]] == [
            "inside",
            "outside",
            "inside",
            "outside",
        ]
        observations.append(
            {
                "wall": wall,
                "height": height,
                "body": asdict(body),
                "expected_mm3": expected,
                "points": points,
                "classification": classification,
            }
        )

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source)
        assert forge.execute(model).created_bodies == ("Tray",)
        topology = native_query(backend, "model.faces", {"body": "Tray"})
        reference = Face(model.objects[0], Faces.INNER_BOTTOM)
        name = shell_face_name(reference, backend._solid_executor.topology.shell_faces)
        (floor,) = shell_descendants(reference, "Tray", topology, name)
        point = [10, 0, 2]
        membership = native_query(
            backend, "inspect.classify_points",
            {"body": "Tray", "points": [point], "face": floor.name},
        )
        assert membership["results"] == [
            {"class": "on", "face": floor.name, "normal": [0, 0, 1]}
        ]
        native_query(
            backend, "parameters.add",
            {"name": "boss_height_mm", "expression": 4, "unit": "mm"},
        )
        result = native_query(
            backend, "plastic.boss",
            {
                "body": "Tray", "position": point, "diameter": 6,
                "height": "boss_height_mm", "hole_diameter": 2.5,
                "direction": membership["results"][0]["normal"],
            },
        )
        assert result["changed_bodies"] == ["Tray"]
        assert not result.get("warning")
        verify(backend, 2, 4)
        forge.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        verify(backend, 2, 4)
        for parameter, value, wall, height in (
            ("wall_mm", 3, 3, 4),
            ("boss_height_mm", 5, 3, 5),
            ("wall_mm", 2, 2, 5),
            ("boss_height_mm", 4, 2, 4),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": parameter, "expression": value}
            )
            assert edit["errors"] == [], (parameter, edit)
            verify(backend, wall, height)
        backend.save(output / "restored.sc")
    (output / "saved-boss.json").write_text(json.dumps(observations, indent=2))
