"""Measure semantic slot rim selection and complete repeated slot geometry."""

import math

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces


def _reply_before(backend, command, before_index):
    requests = [
        row["request"]
        for row in backend.trace[:before_index]
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == command
    ]
    request = requests[-1]
    (response,) = [
        row["response"]
        for row in backend.trace[:before_index]
        if row.get("response", {}).get("id") == request["id"]
    ]
    return backend._payload(response["result"])


def _assert_exact_seed_rim(backend, selected, modifier):
    index = next(
        i
        for i, row in enumerate(backend.trace)
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == f"solid.{modifier}"
    )
    cut = _reply_before(backend, "solid.extrude", index)["feature"]
    faces = _reply_before(backend, "model.faces", index)["faces"]
    edges = _reply_before(backend, "model.edges", index)["edges"]
    names = {face["name"] for face in faces}
    (top,) = [
        face["name"]
        for face in faces
        if face.get("plane_normal") == pytest.approx([0, 0, 1], abs=1e-9)
    ]
    expected = []
    lengths = []
    for edge in edges:
        pair = adjacent_faces(edge["name"], names)
        if pair and top in pair and any(name.startswith(f"F{cut}:") for name in pair):
            expected.append(edge["index"])
            lengths.append(edge["length"])
    assert len(expected) == 4
    assert {edge["index"] for edge in selected} == set(expected)
    assert sorted(lengths) == pytest.approx(sorted([20, 20, math.pi * 4, math.pi * 4]))


@pytest.mark.parametrize("modifier", ["chamfer", "fillet"])
@pytest.mark.parametrize("repeat", [False, True])
@pytest.mark.verifies("VER-CUT-RIM-GEOMETRY", id="TEST-CUT-RIM-GEOMETRY")
def test_named_cut_rim_saved_geometry(
    repeat, modifier, native_case, forge_session, native_query
):
    """Given: A named slot extrusion cut and an unrelated central hole.
    When: Chamfer or fillet the exact upper rim and optionally repeat the full slot.
    Then: Preserve the sharp underside, independent bore, and saved dimensions.
    """
    output, command = native_case(f"named_slot_rim_{modifier}_{repeat}")
    source = f"""
from cbpf import Box, Edges, Faces, Hole, Plane, Sketch, SlotCenterToCenter2D, feature

thickness_mm = 10
size_mm = 0.5
pitch_mm = 35
board = Box(200, 120, thickness_mm, name="Plate")
board = board + Hole(d=5).on(board.top)
with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
    SlotCenterToCenter2D((20, 15), (40, 15), 8)
tool = slot.extrude(through_all=True)
with feature("Slot"):
    cut = board - tool
finished = cut.{modifier}(
    size_mm, edges=Edges.from_operation("Slot", faces=(Faces.TOP,)), name="SlotRim"
)
model = finished
"""
    if repeat:
        source += """
pair = finished.linear_pattern([tool, finished], count=2, spacing=pitch_mm)
upper = pair.mirror(Plane.YZ, source=[tool, finished, pair])
model = upper.mirror(Plane.XZ, source=[tool, finished, pair, upper])
"""
    values = {"thickness_mm": 10, "size_mm": 0.5, "pitch_mm": 35}

    def verify(forge, backend):
        t = values["thickness_mm"]
        c = values["size_mm"]
        pitch = values["pitch_mm"]
        stations = {(20, 15), (40, 15)}
        if repeat:
            stations = {
                (sx * x, sy * 15)
                for x in (20, 40, 20 + pitch, 40 + pitch)
                for sx in (-1, 1)
                for sy in (-1, 1)
            }
        n = len(stations) // 2
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        assert body.minimum == pytest.approx((-100, -60, -t / 2), abs=1e-6)
        assert body.maximum == pytest.approx((100, 60, t / 2), abs=1e-6)
        if modifier == "chamfer":
            removal = c**2 * (20 + math.pi * (4 + c / 3))
        else:
            area = c**2 * (1 - math.pi / 4)
            moment = c**3 * (5 / 6 - math.pi / 4)
            removal = (40 + 8 * math.pi) * area + 2 * math.pi * moment
        volume = (
            200 * 120 * t
            - math.pi * 2.5**2 * t
            - n * ((2 * 4 * 20 + math.pi * 4**2) * t + removal)
        )
        assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        caps = [
            face
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(4)
        ]
        assert len(caps) == 2 * n
        assert {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2]) for face in caps
        } == stations
        assert all(
            face["area"] == pytest.approx(math.pi * 4 * (t - c)) for face in caps
        )
        (bore,) = [
            face
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2.5)
        ]
        assert bore["cylinder"]["origin"][:2] == pytest.approx([0, 0])
        assert bore["area"] == pytest.approx(2 * math.pi * 2.5 * t)
        if modifier == "chamfer":
            cones = [face for face in faces if face.get("cone")]
            assert len(cones) == 2 * n
            assert {
                tuple(round(v, 6) for v in face["cone"]["apex"][:2]) for face in cones
            } == stations
            assert all(
                face["area"] == pytest.approx(math.pi * (8 + c) * c * math.sqrt(2) / 2)
                for face in cones
            )
            slopes = [
                face
                for face in faces
                if face.get("plane_normal")
                and abs(face["plane_normal"][2]) == pytest.approx(1 / math.sqrt(2))
            ]
            assert len(slopes) == 2 * n
            assert all(
                face["area"] == pytest.approx(20 * c * math.sqrt(2)) for face in slopes
            )
        edges = native_query(backend, "model.edges", {"body": "Plate"})["edges"]
        names = {face["name"] for face in faces}
        (bottom,) = [
            face["name"]
            for face in faces
            if face.get("plane_normal") == pytest.approx([0, 0, -1], abs=1e-9)
        ]
        (top,) = [
            face["name"]
            for face in faces
            if face.get("plane_normal") == pytest.approx([0, 0, 1], abs=1e-9)
        ]
        for face in caps:
            (blend,) = [
                next(iter(pair - {face["name"]}))
                for edge in edges
                if (pair := adjacent_faces(edge["name"], names))
                and len(pair) == 2
                and face["name"] in pair
                and bottom not in pair
                and edge["length"] == pytest.approx(math.pi * 4)
            ]
            assert blend not in {top, bottom}
            (upper,) = [
                edge["length"]
                for edge in edges
                if adjacent_faces(edge["name"], names) == {blend, top}
            ]
            assert upper == pytest.approx(math.pi * (4 + c))
            if modifier == "fillet":
                (surface,) = [f for f in faces if f["name"] == blend]
                assert surface["area"] == pytest.approx(
                    math.pi * c * ((4 + c) * math.pi / 2 - c)
                )
        (bore_top,) = [
            edge["length"]
            for edge in edges
            if adjacent_faces(edge["name"], names) == {bore["name"], top}
        ]
        assert bore_top == pytest.approx(2 * math.pi * 2.5)
        for face in [*caps, bore]:
            (rim,) = [
                edge["length"]
                for edge in edges
                if adjacent_faces(edge["name"], names) == {face["name"], bottom}
            ]
            length = 2 * math.pi * 2.5 if face is bore else math.pi * 4
            assert rim == pytest.approx(length)
        assert (
            sum(
                edge["length"] == pytest.approx(20)
                and bottom in (adjacent_faces(edge["name"], names) or set())
                for edge in edges
            )
            == 2 * n
        )

    design = output / "model.sc"
    with forge_session(output, command, role="build") as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="named_slot_rim.py"))
        assert result.created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        assert sum(item["command"] == "solid.extrude" for item in commands) == 1
        assert sum(item["command"] == "solid.hole" for item in commands) == 1
        (rim,) = [item for item in commands if item["command"] == f"solid.{modifier}"]
        assert len(rim["params"]["edges"]) == 4
        _assert_exact_seed_rim(backend, rim["params"]["edges"], modifier)
        assert sum(
            item["command"] == "solid.pattern.rectangular" for item in commands
        ) == int(repeat)
        assert sum(item["command"] == "solid.mirror" for item in commands) == 2 * int(
            repeat
        )
        assert not any(
            item["command"] in ("solid.combine", "solid.remove") for item in commands
        )
        verify(forge, backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(forge, backend)
        edits = [("thickness_mm", 12), ("size_mm", 0.7)]
        if repeat:
            edits.append(("pitch_mm", 32))
        for name, value in [
            *edits,
            *((name, values[name]) for name, _ in reversed(edits)),
        ]:
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            verify(forge, backend)
