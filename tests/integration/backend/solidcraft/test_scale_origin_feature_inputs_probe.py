"""Investigate whether feature inputs can share derived rotation origins."""

import itertools
import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


def test_reuse_associated_origin_feature_inputs(
    native_case, native_session, native_query
):
    """Given: A scaled corner-anchored box and an editable rotation origin.
    When: Reuse the first rotation's actual named coordinate inputs.
    Then: Preserve the shared symbolic origin without extra user parameters.
    """
    output, command = native_case("reuse_associated_origin_feature_inputs")
    design = output / "model.sc"
    length = ParameterIR("length_mm", LiteralIR(6), "mm")
    width = ParameterIR("width_mm", LiteralIR(4), "mm")
    height = ParameterIR("height_mm", LiteralIR(8), "mm")
    stock = ShapeIR(
        BoxIR(length, width, height),
        position=(10, 3, 0),
        anchor="front_bottom_left",
        name="Stock",
    )
    sentinel = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((stock, sentinel))
    values = {
        "length_mm": 6,
        "width_mm": 4,
        "height_mm": 8,
        "factor_n": 1.5,
        "first_deg": 35,
        "last_deg": -20,
    }

    def expected_origin():
        f = values["factor_n"]
        return tuple(
            a + (1 - f) * values[key]
            for a, key in zip(
                (10, 3, 0), ("length_mm", "width_mm", "height_mm"), strict=True
            )
        )

    def verify(backend, second):
        f = values["factor_n"]
        origin = expected_origin()
        angles = (values["first_deg"], values["last_deg"] if second else 0)
        c, s = math.cos(math.radians(angles[0])), math.sin(math.radians(angles[0]))
        u, v = math.cos(math.radians(angles[1])), math.sin(math.radians(angles[1]))
        points = []
        for x, y, z in itertools.product(
            (0, values["length_mm"]),
            (0, values["width_mm"]),
            (0, values["height_mm"]),
        ):
            a, b, d = f * x, f * y, f * z
            a, b = c * a - s * b, s * a + c * b
            a, d = u * a + v * d, -v * a + u * d
            points.append(tuple(o + q for o, q in zip(origin, (a, b, d), strict=True)))
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(
            tuple(min(p[i] for p in points) for i in range(3)), abs=1e-5
        )
        assert body.maximum == pytest.approx(
            tuple(max(p[i] for p in points) for i in range(3)), abs=1e-5
        )
        assert body.volume_mm3 == pytest.approx(
            values["length_mm"] * values["width_mm"] * values["height_mm"] * f**3
        )
        witness = measured["Sentinel"]
        assert witness.closed and witness.volume_mm3 == pytest.approx(8)
        assert witness.minimum == pytest.approx((69, -1, 0))
        assert witness.maximum == pytest.approx((71, 1, 2))

    def parameter_rows(backend, filter_name):
        return native_query(backend, "parameters.list", {"filter": filter_name})[
            "parameters"
        ]

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        for key in ("factor_n", "first_deg", "last_deg"):
            native_query(
                backend,
                "parameters.add",
                {
                    "name": key,
                    "expression": values[key],
                    "unit": "deg" if key.endswith("_deg") else "",
                },
            )
        point = (16, 7, 8)
        edges = native_query(backend, "model.edges", {"body": "Stock"})["edges"]
        names = [
            edge["name"]
            for edge in edges
            if any(edge[key] == pytest.approx(point) for key in ("start", "end"))
        ]
        assert len(names) == len(set(names)) == 3
        scale = native_query(
            backend,
            "solid.scale",
            {
                "bodies": ["Stock"],
                "name": "CornerScale",
                "about": {"type": "vertex", "at": list(point), "edges": names},
                "factor": "factor_n",
            },
        )
        assert scale["changed_bodies"] == ["Stock"]
        first = native_query(
            backend,
            "solid.move",
            {
                "bodies": ["Stock"],
                "name": "FirstRotate",
                "axis": [0, 0, 1],
                "angle": "first_deg",
                "origin": [
                    "10 mm + (1-factor_n)*length_mm",
                    "3 mm + (1-factor_n)*width_mm",
                    "(1-factor_n)*height_mm",
                ],
            },
        )
        assert first["changed_bodies"] == ["Stock"]
        verify(backend, False)
        rows = parameter_rows(backend, "feature")
        rotation_rows = [row for row in rows if row.get("feature") == "FirstRotate"]
        # Do not infer input aliases from undocumented naming conventions.
        references = []
        for value in expected_origin():
            candidates = [
                row["name"]
                for row in rotation_rows
                if row["unit"] == "mm" and row["value"] == pytest.approx(value)
            ]
            assert len(candidates) == 1, {
                "expected": value,
                "rotation_inputs": rotation_rows,
                "all_feature_inputs": rows,
            }
            references.append(candidates[0])
        assert len(set(references)) == 3
        last = native_query(
            backend,
            "solid.move",
            {
                "bodies": ["Stock"],
                "name": "SecondRotate",
                "axis": [0, 1, 0],
                "angle": "last_deg",
                "origin": references,
            },
        )
        assert last["changed_bodies"] == ["Stock"]
        verify(backend, True)
        assert {row["name"] for row in parameter_rows(backend, "user")} == set(values)
        features = [(x["feature"], x["name"]) for x in (scale, first, last)]
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, True)
        for key, value in (
            ("factor_n", 0.75),
            ("length_mm", 11),
            ("width_mm", 9),
            ("height_mm", 5),
            ("first_deg", 65),
            ("last_deg", 80),
            ("factor_n", 1),
            ("factor_n", 2),
        ):
            response = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert response["errors"] == [], response
            values[key] = value
            verify(backend, True)
            assert {row["name"] for row in parameter_rows(backend, "user")} == set(
                values
            )
            for feature, name in features:
                row = native_query(backend, "timeline.inspect", {"feature": feature})
                assert row["id"] == feature and row["name"] == name
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, True)
