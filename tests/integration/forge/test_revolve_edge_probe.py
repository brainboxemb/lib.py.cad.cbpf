"""Measure exact full-turn circular boundary identity before public selection."""

import math

import pytest

from cbpf import Axis, Close, LineTo, Parameter, Path2D, Sketch, Start
from cbpf.backend.solidcraft.edges import adjacent_faces
from cbpf.ir import ModelIR


def test_revolved_outer_rim_replay(native_case, native_session, native_query):
    """Given: A stepped annular revolution with two coplanar circular rims.
    When: Chamfer the observed outer rim and edit the upstream radii/station.
    Then: The inner rim and exact independent volume survive saved edits.
    """
    output, command = native_case("revolved_outer_rim")
    path = output / "model.sc"
    query = native_query
    stem = Parameter("stem_mm", 5)
    bore = Parameter("bore_mm", 2)
    shoulder = Parameter("shoulder_mm", 10)
    with Sketch("Radial") as profile:
        Path2D(
            [
                Start(0, bore, name="inner_bottom"),
                LineTo(0, stem, name="bottom"),
                LineTo(shoulder, stem, name="stem"),
                LineTo(shoulder, 9, name="shoulder"),
                LineTo(20, 9, name="head"),
                LineTo(20, bore, name="top"),
                Close(name="bore"),
            ]
        )
    body = profile.revolve(axis=Axis.X, name="Turned")

    def ring(backend, station, radius):
        edges = query(backend, "model.edges", {"body": "Turned"})["edges"]
        faces = query(backend, "model.faces", {"body": "Turned"})["faces"]
        exact = {face["name"] for face in faces if face.get("exact") is True}
        matches = []
        for edge in edges:
            if edge["length"] != pytest.approx(2 * math.pi * radius, abs=1e-5):
                continue
            points = [edge[key] for key in ("start", "end", "mid")]
            if not all(
                p[0] == pytest.approx(station, abs=1e-6)
                and math.hypot(p[1], p[2]) == pytest.approx(radius, abs=1e-6)
                for p in points
            ):
                continue
            pair = adjacent_faces(edge["name"], exact)
            if pair is not None and len(pair) == 2:
                matches.append(edge)
        assert len(matches) == 1
        return matches[0]

    def check(backend, stem_r, bore_r, station, chamfer):
        (measured,) = backend.measure()
        expected = math.pi * (
            (stem_r**2 - bore_r**2) * station
            + (81 - bore_r**2) * (20 - station)
            - (stem_r * chamfer**2 - chamfer**3 / 3)
        )
        assert measured.name == "Turned" and measured.closed
        assert measured.volume_mm3 == pytest.approx(expected, abs=1e-4)
        assert ring(backend, 0, bore_r)["name"] == inner_name
        assert ring(backend, station, stem_r)["name"] == shoulder_name

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((body.to_ir(),)))
        inner_name = ring(backend, 0, 2)["name"]
        shoulder_name = ring(backend, 10, 5)["name"]
        outer = ring(backend, 0, 5)
        assert outer["name"] != inner_name
        query(
            backend,
            "parameters.add",
            {"name": "chamfer_mm", "expression": 1, "unit": "mm"},
        )
        query(
            backend,
            "solid.chamfer",
            {
                "body": "Turned",
                "edges": [{"body": "Turned", "index": outer["index"]}],
                "distance": "chamfer_mm",
                "tangent_chain": False,
            },
        )
        check(backend, 5, 2, 10, 1)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 5, 2, 10, 1)
        for key, value, expected in (
            ("stem_mm", 6, (6, 2, 10, 1)),
            ("bore_mm", 2.5, (6, 2.5, 10, 1)),
            ("shoulder_mm", 12, (6, 2.5, 12, 1)),
            ("chamfer_mm", 1.5, (6, 2.5, 12, 1.5)),
        ):
            edit = query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == []
            check(backend, *expected)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, *expected)
