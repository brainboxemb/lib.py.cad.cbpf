"""Read-only qualification probe; not a public selector implementation."""

import json
import math
from dataclasses import asdict

import pytest
from test_parameters_native import _query, _runtime

from forge import (
    Close, Direction, Down, Edges, Faces, Left, Parameter,
    Path2D, Plane, Right, Sketch, Start, Up,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.backend.solidcraft.edges import adjacent_faces, generated_faces
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("corner", ["sharp", "fillet", "chamfer"])
def test_corner_bracket_face_provenance_probe(corner):
    """Prove actual profile/operation face adjacency before designing a selector."""
    output, command = _runtime("corner_bracket_provenance_" + corner)
    width = Parameter("arm_width_mm", 24)
    with Sketch("Profile", plane=Plane.XZ) as sketch:
        Path2D([
            Start(0, 0),
            Right(60, name="inner_horizontal"),
            Up(12, name="horizontal_tip"),
            Left(72, name="outer_horizontal"),
            Down(72, name="outer_vertical"),
            Right(12, name="vertical_tip"),
            Close(name="inner_vertical"),
        ])
    body = sketch.extrude(width, dir=Direction.BOTH, name="CornerBracket")
    if corner != "sharp":
        modifier = getattr(body, corner)
        body = modifier(
            4, edges=Edges.at_start("inner_horizontal"), name="inner_corner"
        )
    body = body.chamfer(
        6, edges=Edges.at_start("outer_vertical"), name="outer_corner"
    )
    body = body.chamfer(
        3,
        edges=Edges.at_end("horizontal_tip") + Edges.at_start("vertical_tip"),
        name="arm_ends",
    )
    body = body.chamfer(
        2,
        edges=(
            Edges.from_profile(
                "outer_horizontal", "outer_vertical", "horizontal_tip", "vertical_tip"
            )
            + Edges.from_operation("outer_corner", faces=(Faces.FRONT, Faces.BACK))
            + Edges.from_operation("arm_ends", faces=(Faces.FRONT, Faces.BACK))
        ),
        name="side_bevel",
    )

    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(ModelIR((body.to_ir(),)))
            assert not result.simulated
            (before,) = forge.measure()
            name = before.name
            faces = _query(backend, "model.faces", {"body": name})["faces"]
            edges = _query(backend, "model.edges", {"body": name})["edges"]

            initial_faces = _responses(backend, "model.faces")[0]["faces"]
            initial_edges = _responses(backend, "model.edges")[0]["edges"]
            original = {face["name"] for face in initial_faces if face["exact"]}
            profiles = {}
            caps = set()
            # Independent nominal geometry only for this native probe.
            # The public resolver must use observed sketch bindings, not XYZ.
            for label, a, b in (
                ("inner_horizontal", (0, 0), (60, 0)),
                ("inner_vertical", (0, -60), (0, 0)),
                ("horizontal_tip", (60, 0), (60, 12)),
                ("vertical_tip", (-12, -60), (0, -60)),
            ):
                cap_pairs = []
                for y in (-12, 12):
                    start = (a[0], y, a[1])
                    end = (b[0], y, b[1])
                    (edge,) = [
                        e for e in initial_edges
                        if _same_endpoints(e, start, end)
                    ]
                    pair = adjacent_faces(edge["name"], original)
                    assert pair is not None and len(pair) == 2
                    cap_pairs.append(pair)
                (side,) = cap_pairs[0] & cap_pairs[1]
                profiles[label] = side
                caps.update((cap_pairs[0] | cap_pairs[1]) - {side})

            prior = _responses(backend, "model.faces")[-2]["faces"]
            side_feature = _responses(backend, "solid.chamfer")[-1]["feature"]
            sides = generated_faces(prior, faces, side_feature)
            current = {face["name"] for face in faces if face["exact"]}
            inside = {profiles["inner_horizontal"], profiles["inner_vertical"]}
            tips = {profiles["horizontal_tip"], profiles["vertical_tip"]}
            if corner != "sharp":
                inner_feature = _responses(backend, "solid." + corner)[0]["feature"]
                inside.update(
                    n for n in current if n.startswith(f"F{inner_feature}:")
                )

            junctions = {}
            for edge in edges:
                pair = adjacent_faces(edge["name"], current)
                if pair is None or len(pair) != 2:
                    continue
                if pair & inside and pair & (sides | tips | caps):
                    junctions[edge["index"]] = sorted(pair)
            report = {
                "corner": corner,
                "profiles": profiles,
                "caps": sorted(caps),
                "side_bevel_faces": sorted(sides),
                "mounting_faces": sorted(inside),
                "junctions": junctions,
                "before": asdict(before),
                "faces": faces,
                "edges": edges,
            }
            (output / "topology.json").write_text(json.dumps(report, indent=2))
            assert set(profiles.values()) <= current
            for profile in ("inner_horizontal", "inner_vertical"):
                matches = [
                    pair for pair in junctions.values()
                    if profiles[profile] in pair and set(pair) & sides
                ]
                assert len(matches) == 2, (profile, matches)
            # Direct native call only in this feasibility probe, using exact
            # observed indices. No consumer workaround or new public API.
            _query(
                backend,
                "solid.chamfer",
                {
                    "body": name,
                    "distance": 0.6,
                    "edges": [
                        {"body": name, "index": i} for i in junctions
                    ],
                    "tangent_chain": False,
                    "name": "print_relief",
                },
            )
            (after,) = forge.measure()
            assert after.closed
            assert 0 < after.volume_mm3 < before.volume_mm3
            assert after.minimum == pytest.approx(before.minimum)
            assert after.maximum == pytest.approx(before.maximum)
            report["after"] = asdict(after)
            forge.save(output / "model.sc")
            _query(
                backend, "parameters.change",
                {"name": "arm_width_mm", "expression": 26},
            )
            (edited,) = forge.measure()
            assert edited.closed and edited.volume_mm3 > after.volume_mm3
            assert edited.maximum[1] == pytest.approx(13)
            assert edited.minimum[1] == pytest.approx(-13)
            report["edited"] = asdict(edited)
            (output / "topology.json").write_text(json.dumps(report, indent=2))
        finally:
            (output / "session.json").write_text(
                json.dumps(backend.trace, indent=2)
            )


def _responses(backend, command):
    """Extract native evidence from correlated request and response IDs."""
    requests = {}
    responses = []
    for entry in backend.trace:
        request = entry.get("request", {})
        if request.get("method") == "tools/call":
            arguments = request.get("params", {}).get("arguments", {})
            if arguments.get("command") == command:
                requests[request["id"]] = True
        response = entry.get("response", {})
        if response.get("id") in requests and "result" in response:
            responses.append(backend._payload(response["result"]))
    return responses


def _same_endpoints(edge, start, end):
    a, b = edge.get("start"), edge.get("end")
    if a is None or b is None:
        return False
    return (
        math.dist(a, start) < 1e-6 and math.dist(b, end) < 1e-6
    ) or (
        math.dist(b, start) < 1e-6 and math.dist(a, end) < 1e-6
    )
