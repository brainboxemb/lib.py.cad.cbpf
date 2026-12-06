"""Qualify the pinned, unmodified Simple MFT consumer against production."""

import hashlib
import json
import math
from pathlib import Path
from shutil import copyfile

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge


def test_simple_mft_consumer_production_parity(native_case, native_query):
    """Compare complete MFT source, native topology and saved configuration edits.

    Given: Byte-verified source, independent STEP and expected parameter/face data.
    When: Forge builds and reopens the table, then applies the retained edits.
    Then: Native cut identities, 67 cylindrical walls, bounds, mass, appearance,
          volume and STEP parity satisfy the independent fixture.
    """
    output, command = native_case("simple_mft_consumer")
    fixtures = Path(__file__).parent / "fixtures" / "simple_mft"
    source = fixtures / "model.py.txt"
    expected = json.loads((fixtures / "model.expected.json").read_text())
    reference = fixtures / "production-reference.step"
    assert _blob(source) == "da8f0de9b5413107197d27e167bf87f85b044ce9"
    assert _blob(reference) == expected["reference_step"]["git_blob"]
    candidate_source = output / "model.py"
    original = source.read_bytes()
    assert original.count(b"from forge import (") == 1
    adapted = original.replace(b"from forge import (", b"from cbpf import (", 1)
    assert adapted.replace(b"from cbpf import (", b"from forge import (", 1) == original
    candidate_source.write_bytes(adapted)
    (output / "source-identity.json").write_text(
        json.dumps(
            {
                "original_git_blob": _blob(source),
                "adapted_git_blob": _blob(candidate_source),
                "adaptation": "from forge import -> from cbpf import",
            },
            indent=2,
        )
    )
    forge = Forge()
    model = forge.load_file_model(candidate_source)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(model)
            assert not result.simulated
            (candidate,) = forge.measure()
            table = _table(backend, native_query)
            for name, parameter in expected["parameters"].items():
                assert table[name]["value"] == pytest.approx(parameter["value"])
                assert table[name]["unit"] == parameter["unit"]
            commands = [c.to_dict() for c in backend.last_commands]
            for name, count in expected["native_commands"].items():
                assert sum(c["command"] == name for c in commands) == count
            for cut in (
                c["params"] for c in commands if c["command"] == "solid.extrude"
            ):
                assert cut["operation"] == "cut"
                assert cut["through_all"] is True
                assert "distance" not in cut
            identities = _sketch_identities(
                backend, result.created_sketches, native_query
            )
            forge.save(design)
            forge.screenshot(output / "preview.png")
            target = output / reference.name
            copyfile(reference, target)
            imported = native_query(
                backend,
                "file.insert_step",
                {"path": str(target.resolve()), "name": "Reference", "link": False},
            )
            assert (
                imported["content_sha256"]
                == hashlib.sha256(reference.read_bytes()).hexdigest()
            )
            (ref,) = [b for b in forge.measure() if b.name != candidate.name]
            comparison = native_query(
                backend,
                "inspect.compare",
                {
                    "a": candidate.name,
                    "b": ref.name,
                    "tolerance": expected["reference_step"]["tolerance_mm"],
                    "spacing": expected["reference_step"]["spacing_mm"],
                    "measure_regions": False,
                },
            )
            (output / "production-comparison.json").write_text(
                json.dumps(comparison, indent=2)
            )
            assert comparison["identical"]
            assert (
                comparison["deviation"]["max_mm"]
                <= expected["reference_step"]["tolerance_mm"]
            )
            assert (
                abs(comparison["difference"]["volume_mm3"])
                <= expected["reference_step"]["volume_tolerance_mm3"]
            )
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            native_query(reopened, "doc.open", {"path": str(design.resolve())})
            _verify(fresh, reopened, expected, native_query)
            assert (
                _sketch_identities(reopened, result.created_sketches, native_query)
                == identities
            )
            for edit in expected["edits"]:
                change = native_query(
                    reopened,
                    "parameters.change",
                    {"name": edit["name"], "expression": edit["value"]},
                )
                assert change["errors"] == []
                assert _table(reopened, native_query)[edit["name"]][
                    "value"
                ] == pytest.approx(edit["value"])
                _verify(fresh, reopened, {**expected, **edit}, native_query)
                assert (
                    _sketch_identities(reopened, result.created_sketches, native_query)
                    == identities
                )
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def _sketch_identities(backend, sketches, native_query):
    assert len(sketches) == 2
    observed = [
        native_query(backend, "sketch.inspect", {"sketch": identity})
        for identity in sketches
    ]
    assert [len(s["profiles"]) for s in observed] == [63, 8]
    return [
        {c["id"] for c in s["curves"] if not c.get("construction")} for s in observed
    ]


def _verify(forge, backend, expected, native_query):
    (body,) = forge.measure()
    (wanted,) = expected["bodies"]
    tolerance = expected["tolerance_mm"]
    assert body.closed is wanted["closed"]
    assert body.minimum == pytest.approx(wanted["minimum"], abs=tolerance, rel=0)
    assert body.maximum == pytest.approx(wanted["maximum"], abs=tolerance, rel=0)
    walls, overlap = _material_union(expected["cylindrical_walls"], tolerance)
    assert body.volume_mm3 == pytest.approx(
        wanted["volume_mm3"] + overlap, abs=expected["tolerance_mm3"], rel=0
    )
    faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
    cylinders = [f for f in faces if f.get("cylinder")]
    assert len(cylinders) == len(walls) == 67
    for wall in walls:
        center = wall["center_mm"]
        radius = wall["radius_mm"]
        (face,) = [
            f
            for f in cylinders
            if math.dist(f["cylinder"]["origin"][:2], center) <= tolerance
            and abs(f["cylinder"]["radius"] - radius) <= tolerance
        ]
        cylinders.remove(face)
        low, high = wall["axial_interval_mm"]
        assert wall["axis"] == "z"
        axis = face["cylinder"]["axis"]
        assert abs(axis[2]) == pytest.approx(1, abs=tolerance, rel=0)
        sweep = wall.get("sweep_deg", 360)
        area = math.radians(sweep) * radius * (high - low)
        assert face["area"] == pytest.approx(area, abs=0.05, rel=0)
        centroid = face["centroid"]
        assert centroid[2] == pytest.approx(
            (low + high) / 2, abs=wall["axial_centroid_tolerance_mm"], rel=0
        )
        if "radial_direction" in wall:
            delta = [centroid[i] - center[i] for i in range(2)]
            length = math.hypot(*delta)
            assert length > 0
            assert [v / length for v in delta] == pytest.approx(
                wall["radial_direction"], abs=0.001, rel=0
            )
    assert not cylinders
    response = native_query(
        backend, "assembly.mass_properties", {"every_placement": True}
    )
    (part,) = [
        b
        for occurrence in response["occurrences"]
        for b in occurrence["bodies"]
        if b["name"] == body.name
    ]
    presentation = expected["presentation"]
    assert part["material"] == presentation["material"]
    assert part["mass_kg"] == pytest.approx(
        body.volume_mm3 * presentation["density_g_cm3"] / 1e6
    )
    look = native_query(backend, "appearance.list", {"body": body.name})
    assert look["body"]["appearance"]["color"].upper() == presentation["color"]
    return body


def _material_union(walls, tolerance):
    """Correct the pinned additive oracle using independent containment geometry.

    The authored 59 dog-hole profiles include eight centered exactly at slot
    caps. Those disks are entirely inside the larger capsule cut, so they
    cannot be counted twice or have surviving cylindrical walls.
    """
    holes = [w for w in walls if w.get("through")]
    caps = [w for w in walls if w.get("sweep_deg") == 180]
    assert len(holes) == 59 and len(caps) == 16
    segments = list(zip(caps[::2], caps[1::2], strict=True))
    for a, b in segments:
        assert math.dist(a["center_mm"], b["center_mm"]) == pytest.approx(80)
        assert a["radius_mm"] == b["radius_mm"] == 12
    surviving = []
    overlap = 0.0
    removed = 0
    for hole in holes:
        center, radius = hole["center_mm"], hole["radius_mm"]
        matching = [
            cap for cap in caps if math.dist(center, cap["center_mm"]) <= tolerance
        ]
        if matching:
            (cap,) = matching
            assert radius < cap["radius_mm"]
            assert hole["axial_interval_mm"] == cap["axial_interval_mm"]
            low, high = hole["axial_interval_mm"]
            overlap += math.pi * radius**2 * (high - low)
            removed += 1
        else:
            for a, b in segments:
                assert (
                    _distance_to_segment(center, a["center_mm"], b["center_mm"])
                    > radius + a["radius_mm"]
                )
            surviving.append(hole)
    assert removed == 8
    return [*surviving, *caps], overlap


def _distance_to_segment(point, start, end):
    dx, dy = end[0] - start[0], end[1] - start[1]
    px, py = point[0] - start[0], point[1] - start[1]
    t = max(0, min(1, (px * dx + py * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - t * dx, py - t * dy)


def _table(backend, native_query):
    response = native_query(backend, "parameters.list", {"filter": "user"})
    assert response["cycles"] == []
    return {row["name"]: row for row in response["parameters"]}
