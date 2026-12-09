"""Research witness for a chamfer pattern on the existing MFT worktop."""

import hashlib
import json
import math
import time
from pathlib import Path

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces

FIXTURE = (
    Path(__file__).parents[1] / "extended" / "fixtures" / "simple_mft" / "model.py.txt"
)


@pytest.mark.parametrize("method", ["pattern", "direct"])
def test_mft_chamfer_pattern_probe(method, native_case, forge_session, native_query):
    """Given: The pinned MFT with 51 surviving dog holes and eight slots.
    When: Repeat one chamfer with twelve omissions or chamfer all top hole edges.
    Then: All dog holes are beveled, slots remain sharp and saved edits agree.
    """
    raw = FIXTURE.read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == (
        "da8f0de9b5413107197d27e167bf87f85b044ce9"
    )
    source = raw.decode().replace("from forge import (", "from cbpf import (", 1)
    output, command = native_case(f"mft_chamfer_{method}")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="mft_probe.py"))
        (owner,) = result.created_components
        (body,) = forge.measure()
        name = body.name
        _verify(forge, backend, native_query, 76, 0)
        native_query(backend, "component.activate", {"component": owner.component})
        native_query(
            backend,
            "parameters.add",
            {"name": "dog_chamfer_mm", "expression": 0.5, "unit": "mm"},
        )
        edges = _hole_edges(backend, native_query, name)
        selected = [edges[(-304, -228)]] if method == "pattern" else edges.values()
        started = time.monotonic()
        response = native_query(
            backend,
            "solid.chamfer",
            {
                "body": name,
                "edges": [{"body": name, "index": index} for index in selected],
                "distance": "dog_chamfer_mm",
                "name": "DogHoleChamfer",
                "tangent_chain": False,
            },
        )
        chamfer_seconds = time.monotonic() - started
        identity = response["feature"]
        observed = native_query(backend, "timeline.inspect", {"feature": identity})
        feature = observed["name"]
        assert isinstance(feature, str) and feature
        pattern_seconds = 0.0
        skips = []
        pattern_identity = None
        if method == "pattern":
            # SolidCraft slots are original-inclusive, second direction varying first.
            skips = [
                1 + (i + 4) * 7 + (j + 3)
                for i in range(-4, 5)
                for j in range(-3, 4)
                if abs(i) == abs(j) and 1 <= abs(i) <= 3
            ]
            assert len(skips) == 12 and 1 not in skips
            backend.save(output / "before-pattern.sc")
            started = time.monotonic()
            pattern = native_query(
                backend,
                "solid.pattern.rectangular",
                {
                    "features": [feature],
                    "dir1": [1, 0, 0],
                    "dir2": [0, 1, 0],
                    "count1": 9,
                    "count2": 7,
                    "spacing1": "hole_pitch_mm",
                    "spacing2": "hole_pitch_mm",
                    "skip": skips,
                    "name": "DogHoleChamfers",
                },
            )
            pattern_seconds = time.monotonic() - started
            pattern_identity = pattern["feature"]
        (output / "modifier.json").write_text(
            json.dumps(
                {
                    "method": method,
                    "chamfer_feature": feature,
                    "pattern_identity": pattern_identity,
                    "skip": skips,
                    "chamfer_seconds": chamfer_seconds,
                    "pattern_seconds": pattern_seconds,
                },
                indent=2,
            )
        )
        native_query(backend, "component.activate", {"component": "root"})
        _verify(forge, backend, native_query, 76, 0.5)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify(forge, backend, native_query, 76, 0.5)
        for parameter, value, pitch, bevel in (
            ("hole_pitch_mm", 75, 75, 0.5),
            ("dog_chamfer_mm", 0.7, 75, 0.7),
            ("dog_chamfer_mm", 0.5, 75, 0.5),
            ("hole_pitch_mm", 76, 76, 0.5),
        ):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": parameter, "expression": value},
            )
            assert edit["errors"] == [], (parameter, value, edit)
            _verify(forge, backend, native_query, pitch, bevel)
        forge.save(output / "restored.sc")


def _hole_edges(backend, query, name):
    """Observe the 51 exact hole-top adjacencies for this research witness."""
    faces = query(backend, "model.faces", {"body": name})["faces"]
    (top,) = [
        f["name"]
        for f in faces
        if f.get("plane_normal") == pytest.approx([0, 0, 1], abs=1e-9)
    ]
    bores = {
        f["name"]: tuple(round(v, 5) for v in f["cylinder"]["origin"][:2])
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(10)
    }
    assert len(bores) == 51
    names = {f["name"] for f in faces}
    edges = query(backend, "model.edges", {"body": name})["edges"]
    rings = [(adjacent_faces(e["name"], names), e["index"]) for e in edges]
    result = {}
    for bore, center in bores.items():
        (edge,) = [index for pair, index in rings if pair == {top, bore}]
        assert center not in result
        result[center] = edge
    assert len(set(result.values())) == 51
    return result


def _verify(forge, backend, query, pitch, bevel):
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-402.5, -277.5, 0), abs=1e-4)
    assert body.maximum == pytest.approx((402.5, 277.5, 18), abs=1e-4)
    expected = (
        805 * 555 - 2 * 20**2 - 51 * math.pi * 10**2 - 8 * (80 * 24 + math.pi * 12**2)
    ) * 18 - 51 * math.pi * bevel**2 * (10 + bevel / 3)
    assert body.volume_mm3 == pytest.approx(expected, abs=0.05, rel=0)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    cylinders = [f for f in faces if f.get("cylinder")]
    holes = [f for f in cylinders if f["cylinder"]["radius"] == pytest.approx(10)]
    slots = [f for f in cylinders if f["cylinder"]["radius"] == pytest.approx(12)]
    assert len(holes) == 51 and len(slots) == 16 and len(cylinders) == 67
    stations = {
        (i * pitch, j * pitch)
        for i in range(-4, 5)
        for j in range(-3, 4)
        if not (abs(i) == abs(j) and 1 <= abs(i) <= 3)
    }
    assert {
        tuple(round(v, 5) for v in f["cylinder"]["origin"][:2]) for f in holes
    } == stations
    for face in holes:
        assert face["area"] == pytest.approx(
            2 * math.pi * 10 * (18 - bevel), abs=0.05, rel=0
        )
    for face in slots:
        assert face["area"] == pytest.approx(math.pi * 12 * 18, abs=0.05, rel=0)
    cones = [f for f in faces if f.get("cone")]
    assert len(cones) == (51 if bevel else 0)
    assert {tuple(round(v, 5) for v in f["cone"]["apex"][:2]) for f in cones} == (
        stations if bevel else set()
    )
    print(f"MFT pitch={pitch}, bevel={bevel}, volume={body.volume_mm3:.6f}")
