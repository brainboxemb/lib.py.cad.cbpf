"""Investigate exact outer-wall and slot-wall intersection edges."""

import json
import math
from pathlib import Path

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces

FIXTURES = Path(__file__).parent / "fixtures"


def test_split_stem_mouth_fillet(native_case, forge_session, native_query):
    """Given: A mirrored rounded slot and a previously chamfered stem.
    When: Fillet the exact outer-wall/slot intersections and reopen the model.
    Then: The fourfold blend retains independent volume and chamfer geometry.
    """
    filename = "split_stem_mirrored.py.txt"
    source = (
        (FIXTURES / filename)
        .read_text()
        .replace("model = stem - slot", 'slot = slot.rename("Slot")')
    )
    output, command = native_case("split_stem_mouth_fillet")
    path = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename=filename.removesuffix(".txt")))
        before_stem = native_query(backend, "model.faces", {"body": "Stem"})["faces"]
        before_slot = native_query(backend, "model.faces", {"body": "Slot"})["faces"]
        assert {body.name for body in forge.measure()} == {"Stem", "Slot"}
        native_query(
            backend,
            "solid.combine",
            {
                "operation": "cut",
                "target": "Stem",
                "tools": ["Slot"],
                "keep_tools": False,
            },
        )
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
        # Keep the actual pre/post identities for the future selector design.
        report = {
            "stem_before": before_stem,
            "slot_before": before_slot,
            "faces_after": faces,
            "edges_after": edges,
            "outer_after": sorted(outer),
            "selected": references,
        }
        (output / "mouth-provenance.json").write_text(json.dumps(report, indent=2))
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
    (body,) = forge.measure()
    assert body.closed and body.name == "Stem"
    assert body.volume_mm3 == pytest.approx(volume, abs=0.001, rel=0)
    assert body.minimum[2] == pytest.approx(-20, abs=1e-6)
    assert body.maximum[2] == pytest.approx(0, abs=1e-6)
    faces = query(backend, "model.faces", {"body": "Stem"})["faces"]
    chamfers = [
        face for face in faces if _outer_face(face) and face["centroid"][2] < -19
    ]
    assert len(chamfers) == 4
    for face in chamfers:
        assert face["area"] == pytest.approx(chamfer_area, abs=0.001, rel=0)
