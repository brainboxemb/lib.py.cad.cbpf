"""Evaluate symmetric public modeling compositions before library changes."""

from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures"

# Independent CadQuery 2.8 geometry, including the 1 mm lower chamfer.
# Order: installed nominal, installed wide, free wide, free nominal.
VOLUMES = (5333.239518958, 5274.569835999, 5331.160784109, 5390.215656825)


@pytest.mark.parametrize("method", ["mirrored", "sketch_mirror"])
def test_split_stem_saved_edits(method, native_case, forge_session, native_query):
    """Given: A split stem with one rounded quarter mirrored in 2D or 3D.
    When: Build, save, reopen, edit width and taper, then restore both.
    Then: Each state has the independent closed volume and unchanged Z bounds.
    """
    filename = f"split_stem_{method}.py.txt"
    source = (FIXTURES / filename).read_text()
    expected = VOLUMES
    output, command = native_case(f"split_stem_{method}")
    path = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename=filename.removesuffix(".txt")))
        _verify(forge, backend, native_query, expected[0])
        forge.save(path)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(path)})
        _verify(forge, backend, native_query, expected[0])
        for name, value, volume in (
            ("slot_width_mm", 1.6, expected[1]),
            ("base_diameter_mm", 20.2, expected[2]),
            ("slot_width_mm", 1.5, expected[3]),
            ("base_diameter_mm", 20, expected[0]),
            ("corner_radius_mm", 0.6, 5331.719511239),
            ("corner_radius_mm", 0.5, expected[0]),
            ("root_radius_mm", 0.4, 5331.811341486),
            ("root_radius_mm", 0.5, expected[0]),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify(forge, backend, native_query, volume)
        forge.save(output / "restored.sc")


def _verify(forge, backend, query, volume):
    (body,) = forge.measure()
    assert body.closed and body.name == "Stem"
    assert body.volume_mm3 == pytest.approx(volume, abs=0.001, rel=0)
    assert body.minimum[2] == pytest.approx(-20, abs=1e-6)
    assert body.maximum[2] == pytest.approx(0, abs=1e-6)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    root_planes = [
        face
        for face in faces
        if face.get("plane_normal") == pytest.approx([0, 0, -1], abs=1e-9)
        and abs(face["centroid"][2] + 4) < 1e-6
    ]
    assert len(root_planes) == 1
