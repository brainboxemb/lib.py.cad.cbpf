"""Exploratory six-segment CornerBracket against the independent production BRep.

This is a raw backend experiment, not a public selector or modeling example.
The original production command tail retains all wedge cuts and bolt seats.
"""

import hashlib
import json
from pathlib import Path
from shutil import copyfile

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.backend.solidcraft.edges import adjacent_faces
from forge.forge import Forge

BODY = "CornerBracket"
FIXTURES = Path(__file__).parent / "fixtures"


def test_corner_bracket_native_feature_parity_probe():
    output, command = _runtime("corner_bracket_feature_parity_probe")
    old = FIXTURES / "corner_bracket_production.json"
    assert _blob(old) == "05208eb933679194d4ca0eea5a9477097d490af2"
    reference = FIXTURES / "corner_bracket_reference.step"
    assert _blob(reference) == "cb81b2c38c4b41e1f157286b97285809602c8407"
    commands = json.loads(old.read_text())["commands"]
    assert len(commands) == 58
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            for item in commands[:19]:
                _query(backend, item["command"], item["params"])
            _query(
                backend,
                "sketch.create",
                {
                    "name": "Six segment profile",
                    "plane": {
                        "origin": [0, 0, 0],
                        "x_dir": [1, 0, 0],
                        "y_dir": [0, 0, 1],
                    },
                },
            )
            _query(
                backend,
                "sketch.line",
                {
                    "points": [
                        [0, 0],
                        ["horizontal_arm_length", 0],
                        ["horizontal_arm_length", "arm_height"],
                        ["-arm_height", "arm_height"],
                        ["-arm_height", "-vertical_arm_length"],
                        [0, "-vertical_arm_length"],
                    ],
                    "closed": True,
                    "ids": [
                        "inner_horizontal",
                        "horizontal_tip",
                        "outer_horizontal",
                        "outer_vertical",
                        "vertical_tip",
                        "inner_vertical",
                    ],
                },
            )
            _query(backend, "sketch.finish", {})
            _query(backend, "solid.extrude", commands[22]["params"])
            faces, edges = _topology(backend)
            evidence["initial"] = {"faces": faces, "edges": edges}
            cap_names = {
                f["name"]
                for f in faces
                if f["plane_normal"] is not None
                and abs(f["plane_normal"][1]) > 0.999999
            }
            assert len(cap_names) == 2
            # Independent geometrical oracle only for the six original faces.
            # Later selection is exact history adjacency, never nearest point.
            outer_names = {
                _face_at(faces, normal, axis, coordinate)
                for normal, axis, coordinate in (
                    ((1, 0, 0), 0, 60),
                    ((0, 0, 1), 2, 12),
                    ((-1, 0, 0), 0, -12),
                    ((0, 0, -1), 2, -60),
                )
            }
            inner_horizontal = _face_at(faces, (0, 0, -1), 2, 0)
            _modify(backend, "fillet", [(0, 0, 0)], "inside_corner_radius", "Inner")
            corner = _modify(
                backend, "chamfer", [(-12, 0, 12)], "outer_corner_chamfer", "Outer"
            )
            ends = _modify(
                backend,
                "chamfer",
                [(60, 0, 12), (-12, 0, -60)],
                "arm_end_chamfer",
                "ArmEnds",
            )
            tips = _modify(
                backend,
                "chamfer",
                [(60, 0, 0), (0, 0, -60)],
                "elephant_foot_relief",
                "InnerTips",
            )
            faces, edges = _topology(backend)
            evidence["before_broad_face"] = {"faces": faces, "edges": edges}
            generated = {
                face["name"]
                for face in faces
                if face["exact"]
                and face["name"].startswith((f"F{corner}:", f"F{ends}:"))
            }
            assert len(generated) == 3
            assert not any(name.startswith(f"F{tips}:") for name in generated)
            assert outer_names.issubset({face["name"] for face in faces})
            exterior = _perimeter(faces, edges, cap_names, outer_names | generated)
            assert len(exterior) == 14
            evidence["exterior_indices"] = exterior
            _modify(backend, "chamfer", exterior, "side_edge_chamfer", "BroadOuter")
            faces, edges = _topology(backend)
            interior = _perimeter(faces, edges, cap_names, {inner_horizontal})
            assert len(interior) == 2
            evidence["interior_seed_indices"] = interior
            _modify(
                backend,
                "chamfer",
                interior,
                "elephant_foot_relief",
                "BroadInner",
                tangent=True,
            )
            # Preserve the exact old four wedge cuts and 16 native hole calls.
            for item in commands[26:]:
                _query(backend, item["command"], item["params"])
            (candidate,) = forge.measure()
            assert candidate.closed
            assert candidate.minimum == pytest.approx((-12, -12, -60))
            assert candidate.maximum == pytest.approx((60, 12, 12))
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
            target = output / "corner_bracket_reference.step"
            copyfile(reference, target)
            imported = _query(
                backend,
                "file.insert_step",
                {"path": str(target.resolve()), "name": "Reference", "link": False},
            )
            assert imported["content_sha256"] == hashlib.sha256(
                reference.read_bytes()
            ).hexdigest()
            (ref,) = [body for body in forge.measure() if body.name != BODY]
            assert ref.closed
            comparison = _query(
                backend,
                "inspect.compare",
                {
                    "a": BODY,
                    "b": ref.name,
                    "tolerance": 0.05,
                    "spacing": 0.25,
                    "measure_regions": False,
                },
            )
            evidence["comparison"] = comparison
            assert comparison["identical"]
            assert comparison["deviation"]["max_mm"] <= 0.05
            assert abs(comparison["difference"]["volume_mm3"]) <= 0.05
        finally:
            (output / "topology.json").write_text(json.dumps(evidence, indent=2))
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    # Reopen the standalone design without the imported reference body.
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            changed = _query(
                reopened,
                "parameters.change",
                {"name": "inside_corner_radius", "expression": 5},
            )
            assert changed["errors"] == []
            (edited,) = fresh.measure()
            assert edited.closed
            assert edited.volume_mm3 > candidate.volume_mm3
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def _topology(backend):
    return (
        _query(backend, "model.faces", {"body": BODY})["faces"],
        _query(backend, "model.edges", {"body": BODY})["edges"],
    )


def _face_at(faces, normal, axis, coordinate):
    (face,) = [
        f
        for f in faces
        if f["exact"]
        and f["plane_normal"] == pytest.approx(normal)
        and f["centroid"][axis] == pytest.approx(coordinate)
    ]
    return face["name"]


def _modify(backend, kind, edges, size, name, tangent=False):
    params = {
        "body": BODY,
        "edges": [
            {"body": BODY, "index": edge} if isinstance(edge, int) else list(edge)
            for edge in edges
        ],
        "name": name,
        "tangent_chain": tangent,
    }
    params["radius" if kind == "fillet" else "distance"] = size
    result = _query(backend, "solid." + kind, params)
    assert result["changed_bodies"] == [BODY]
    return result["feature"]


def _perimeter(faces, edges, caps, sides):
    names = {face["name"] for face in faces if face["exact"]}
    assert caps.issubset(names) and sides.issubset(names)
    result = []
    for edge in edges:
        pair = adjacent_faces(edge["name"], names)
        assert pair is not None
        if pair & caps and pair & sides:
            result.append(edge["index"])
    return result
