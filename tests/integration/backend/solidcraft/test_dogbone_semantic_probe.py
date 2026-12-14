"""Research CNC corner relief using existing semantic operation edges."""

import math

import pytest

from cbpf.backend.solidcraft.edges import (
    adjacent_faces,
    generated_faces,
    select_edges,
    select_operation_edges,
)
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.shared.geometry import Axis, Edges


@pytest.mark.parametrize("groove", [False, True])
def test_dogbone_operation_edges_replay(
    groove, native_case, native_session, native_query
):
    """Given: A named rectangular cut, unrelated material and its exact faces.
    When: Bind operation edges parallel to the cutter axis, apply relief and edit.
    Then: Retain the selected concave corners using one managed relief feature.
    """
    output, command = native_case(f"dogbone_operation_edges_{groove}")
    design = output / "model.sc"
    plate = ShapeIR(
        BoxIR(40, 30, 10), position=(20, 15, 0), anchor="bottom", name="Plate"
    )
    witness = ShapeIR(
        BoxIR(2, 2, 2), position=(60, 0, 0), anchor="bottom", name="Sentinel"
    )
    values = {"pocket_width": 20, "bit_diameter": 3}
    corners = 2 if groove else 4
    x_start = -1 if groove else 10

    def verify(backend):
        width, diameter = (values[key] for key in ("pocket_width", "bit_diameter"))
        radius = diameter / 2
        cut_length = width - 1 if groove else width
        expected = 12000 - cut_length * 14 * 6
        expected -= corners * (math.pi / 2 - 1) * radius**2 * 6
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Plate", "Sentinel"}
        body = measured["Plate"]
        assert body.closed
        assert body.minimum == pytest.approx((0, 0, 0))
        assert body.maximum == pytest.approx((40, 30, 10))
        assert body.volume_mm3 == pytest.approx(expected, rel=1e-7)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((59, -1, 0))
        assert sentinel.maximum == pytest.approx((61, 1, 2))
        points = []
        for x, y, sx, sy in (
            (x_start, 8, 1, 1),
            (x_start + width, 8, -1, 1),
            (x_start + width, 22, -1, -1),
            (x_start, 22, 1, -1),
        ):
            if groove and sx > 0:
                continue
            points.append(
                (
                    x + sx * radius / math.sqrt(2),
                    y - sy * radius / 10,
                    4,
                )
            )
        points.append((2, 2, 10))
        reply = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 20], "dir": [0, 0, -1]} for x, y, _ in points
                ],
            },
        )
        assert reply["frame"] == "rays" and not reply.get("warnings")
        assert len(reply["hits"]) == len(points)
        for hit, point in zip(reply["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(point, abs=1e-5)
        for feature, name in ((pocket, "Pocket"), (relief, "Reliefs")):
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((plate, witness)))
        for key, value in values.items():
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": "mm"},
            )
        before = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        result = native_query(
            backend,
            "solid.box",
            {
                "length": "pocket_width",
                "width": 14,
                "height": 7,
                "corner": [x_start, 8, 4],
                "operation": "cut",
                "targets": ["Plate"],
                "name": "Pocket",
            },
        )
        pocket = result["feature"]
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        edges = native_query(backend, "model.edges", {"body": "Plate"})["edges"]
        created = generated_faces(before, faces, pocket)
        candidates = select_operation_edges(
            Edges.from_operation("Pocket"), created, edges, faces
        )
        parallel = set(select_edges(Edges.parallel(Axis.Z), edges, faces))
        axial = tuple(index for index in candidates if index in parallel)
        assert len(axial) == 4
        # Open grooves also expose two axial edges at the outer stock face.
        # For this rectangular cut, require both adjacent faces to originate
        # from the cut; do not infer general concavity from face provenance.
        observed = {edge["index"]: edge for edge in edges}
        face_names = {face["name"] for face in faces}
        selected = []
        for index in axial:
            pair = adjacent_faces(observed[index]["name"], face_names)
            assert pair is not None and len(pair) == 2
            if pair <= created:
                selected.append(index)
        assert len(selected) == corners, (axial, selected, created, observed)
        result = native_query(
            backend,
            "solid.dogbone",
            {
                "body": "Plate",
                "edges": [{"body": "Plate", "index": index} for index in selected],
                "diameter": "bit_diameter",
                "along": "Z",
                "name": "Reliefs",
            },
        )
        relief = result["feature"]
        assert result["relieved"] == corners and result["skipped"] == [], result
        assert len(result["relieved_edges"]) == corners
        assert result["changed_bodies"] == ["Plate"]
        assert not result.get("created_bodies") and not result.get("removed_bodies")
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("pocket_width", 24),
            ("bit_diameter", 4.5),
            ("pocket_width", 16),
            ("bit_diameter", 2),
            ("pocket_width", 20),
            ("bit_diameter", 3),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
        native_query(
            backend,
            "solid.box",
            {
                "length": 40,
                "width": 30,
                "height": 4,
                "operation": "intersect",
                "targets": ["Plate"],
            },
        )
        floor = next(body for body in backend.measure() if body.name == "Plate")
        assert floor.closed
        assert floor.volume_mm3 == pytest.approx(4800)
        assert floor.minimum == pytest.approx((0, 0, 0))
        assert floor.maximum == pytest.approx((40, 30, 4))
