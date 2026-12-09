"""Evaluate symmetric public modeling compositions before library changes."""

import math
from pathlib import Path

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces

FIXTURES = Path(__file__).parent / "fixtures"

# Independent CadQuery 2.8 geometry, including the 1 mm lower chamfer.
# Order: installed nominal, installed wide, free wide, free nominal.
VOLUMES = {
    "mirrored": (5333.239518958, 5274.569835999, 5331.160784109, 5390.215656825),
    "two_cuts": (5341.797151893, 5284.354572848, 5340.961175095, 5398.785006463),
}


@pytest.mark.parametrize("method", ["mirrored", "two_cuts"])
def test_split_stem_saved_edits(method, native_case, forge_session, native_query):
    """Given: A split stem with either one mirrored tool or two rounded slots.
    When: Build, save, reopen, edit width and taper, then restore both.
    Then: Each state has the independent closed volume and unchanged Z bounds.
    """
    filename = f"split_stem_{method}.py.txt"
    source = (FIXTURES / filename).read_text()
    expected = VOLUMES[method]
    output, command = native_case(f"split_stem_{method}")
    path = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename=filename.removesuffix(".txt")))
        _verify(forge, backend, native_query, expected[0], method)
        forge.save(path)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(path)})
        _verify(forge, backend, native_query, expected[0], method)
        for name, value, volume in (
            ("slot_width_mm", 1.6, expected[1]),
            ("base_diameter_mm", 20.2, expected[2]),
            ("slot_width_mm", 1.5, expected[3]),
            ("base_diameter_mm", 20, expected[0]),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify(forge, backend, native_query, volume, method)
        forge.save(output / "restored.sc")


def _verify(forge, backend, query, volume, method):
    (body,) = forge.measure()
    assert body.closed and body.name == "Stem"
    assert body.volume_mm3 == pytest.approx(volume, abs=0.001, rel=0)
    assert body.minimum[2] == pytest.approx(-20, abs=1e-6)
    assert body.maximum[2] == pytest.approx(0, abs=1e-6)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    root_planes = [
        face
        for face in faces
        if face.get("plane_normal") == [0, 0, -1]
        and abs(face["centroid"][2] + 4) < 1e-6
    ]
    assert len(root_planes) == (1 if method == "mirrored" else 0)


def test_split_stem_mouth_fillet(native_case, forge_session, native_query):
    """Given: A mirrored rounded slot and a previously chamfered stem.
    When: Fillet the exact outer-wall/slot intersections and reopen the model.
    Then: The fourfold blend retains independent volume and chamfer geometry.
    """
    filename = "split_stem_mirrored.py.txt"
    source = (FIXTURES / filename).read_text()
    output, command = native_case("split_stem_mouth_fillet")
    path = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename=filename.removesuffix(".txt")))
        faces = native_query(backend, "model.faces", {"body": "Stem"})["faces"]
        edges = native_query(backend, "model.edges", {"body": "Stem"})["edges"]
        by_name = {face["name"]: face for face in faces}
        outer = {face["name"] for face in faces if _outer_face(face)}
        assert outer
        references = []
        for edge in edges:
            pair = adjacent_faces(edge["name"], set(by_name))
            assert pair is not None, edge
            if len(pair) != 2 or len(pair & outer) != 1:
                continue
            (other,) = pair - outer
            normal = by_name[other].get("plane_normal")
            if normal and abs(normal[2]) > 1 - 1e-7:
                continue
            assert all(by_name[name].get("exact") is True for name in pair)
            references.append({"body": "Stem", "index": edge["index"]})
        assert len(references) == 24, (outer, references, edges, faces)
        # Feasibility only: observe exact face identities, then issue the
        # SolidCraft command. This is not a proposed public selector.
        native_query(
            backend,
            "solid.fillet",
            {
                "body": "Stem",
                "edges": references,
                "radius": 0.2,
                "fit": "exact",
                "tangent_chain": False,
            },
        )
        _verify_mouth(forge, backend, native_query, 5331.818391058, 18.371324294)
        forge.save(path)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(path)})
        _verify_mouth(forge, backend, native_query, 5331.818391058, 18.371324294)
        for name, value, volume, area in (
            ("slot_width_mm", 1.6, 5273.129518155, 18.226975714),
            ("base_diameter_mm", 20.2, 5329.723341969, 18.397848613),
            ("slot_width_mm", 1.5, 5388.795264455, 18.541758176),
            ("base_diameter_mm", 20, 5331.818391058, 18.371324294),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_mouth(forge, backend, native_query, volume, area)
        forge.save(output / "restored.sc")


def _outer_face(face):
    cylinder, cone = face.get("cylinder"), face.get("cone")
    if cylinder:
        axis, point = cylinder["axis"], cylinder["origin"]
    elif cone:
        axis, point = cone["axis"], cone["apex"]
    else:
        return False
    return abs(axis[2]) > 1 - 1e-7 and math.hypot(*point[:2]) < 1e-6


def _verify_mouth(forge, backend, query, volume, chamfer_area):
    _verify(forge, backend, query, volume, "mirrored")
    faces = query(backend, "model.faces", {"body": "Stem"})["faces"]
    chamfers = [
        face
        for face in faces
        if _outer_face(face) and face["centroid"][2] < -19
    ]
    assert len(chamfers) == 4
    for face in chamfers:
        assert face["area"] == pytest.approx(chamfer_area, abs=0.001, rel=0)
