"""Measure signed rectangular spacing at the original SolidCraft runtime.

Research only: direct commands deliberately bypass CBPF pattern validation.
"""

import math

import pytest

from cbpf.ir import BoxIR, Circle2DIR, ComponentIR, ModelIR, ShapeIR, SketchIR
from cbpf.ir.component import PlacementIR
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize("kind", ["body", "applied", "sketch", "occurrence"])
@pytest.mark.parametrize("layout", ["right", "center_reversed", "grid"])
def test_signed_row_saved_replay(
    kind, layout, native_case, native_session, native_query
):
    """Measure signed spacing without changing the existing public contract.

    Given: One asymmetric solid, applied bore, circle or linked placement.
    When: Author negative pitch, reopen, change its sign, shrink and grow.
    Then: Measure the original and every copy, retaining surviving identities.
    """
    output, command = native_case(f"signed_row_{kind}_{layout}")
    path = output / "model.sc"
    query = native_query
    grid = layout == "grid"
    centered = layout == "center_reversed"
    stages = [
        (None, None, [-15, -30, -45], -12),
        ("pitch_mm", 15, [15, 30, 45], -12),
        ("count_n", 2, [15], -12),
        ("count_n", 4, [15, 30, 45], -12),
        ("pitch_mm", -15, [-15, -30, -45], -12),
    ]
    if centered:
        stages = [
            (None, None, [15, -15, 30], -12),
            ("pitch_mm", 15, [-15, 15, -30], -12),
            ("count_n", 2, [-15], -12),
            ("count_n", 4, [-15, 15, -30], -12),
            ("pitch_mm", -15, [15, -15, 30], -12),
        ]
    if grid:
        stages.append(("second_mm", 12, [-15, -30, -45], 12))

    def verify(backend, xs, y2):
        expected = {
            (i, j): (x, y)
            for i, x in enumerate([0, *xs])
            for j, y in enumerate([0, y2] if grid else [0])
        }
        bodies = backend.measure()
        if kind != "sketch":
            witness = next(body for body in bodies if body.name == "Witness")
            assert witness.closed and witness.volume_mm3 == pytest.approx(8)
            assert witness.minimum == pytest.approx((-1, 99, -1))
            assert witness.maximum == pytest.approx((1, 101, 1))
            bodies = tuple(body for body in bodies if body.name != "Witness")
        observed = {}
        if kind == "body":
            assert len(bodies) == len(expected)
            for body in bodies:
                assert body.closed and body.volume_mm3 == pytest.approx(24)
                x, y = ((body.minimum[n] + body.maximum[n]) / 2 for n in (0, 1))
                assert body.minimum == pytest.approx((x - 2, y - 1.5, -1))
                assert body.maximum == pytest.approx((x + 2, y + 1.5, 1))
                observed[body.name] = (x, y)
            assert observed["Seed"] == pytest.approx((0, 0))
        elif kind == "applied":
            (plate,) = bodies
            assert plate.name == "Plate" and plate.closed
            assert plate.minimum == pytest.approx((-100, -40, -4))
            assert plate.maximum == pytest.approx((100, 40, 4))
            assert plate.volume_mm3 == pytest.approx(
                200 * 80 * 8 - len(expected) * 32 * math.pi
            )
            faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
            centers = {
                tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
                for face in faces
                if face.get("cylinder")
                and face["cylinder"]["radius"] == pytest.approx(2)
            }
            assert sorted(centers) == sorted(expected.values())
            assert (
                query(backend, "timeline.inspect", {"feature": source})["name"]
                == source_name
            )
        elif kind == "sketch":
            assert not bodies
            state = query(backend, "sketch.inspect", {"sketch": sketch})
            assert not state["failing"]
            circles = [c for c in state["curves"] if c["type"] == "circle"]
            assert len(circles) == len(expected)
            for curve in circles:
                assert curve["radius"] == pytest.approx(2)
                observed[curve["id"]] = tuple(curve["center_at"][:2])
            assert observed[seed] == pytest.approx((0, 0), abs=1e-6)
        else:
            nodes = {
                item["id"]: item
                for item in query(backend, "component.list", {})["components"]
            }
            assert set(nodes) == {0, component}
            assert nodes[component]["bodies"] == ["Block"]
            entries = nodes[component]["occurrences"]
            assert len(entries) == len(expected)
            assert {item["id"] for item in entries} == {
                item["id"] for item in nodes[0]["children"]
            }
            for item in entries:
                transform = item["transform"]
                assert transform[0][:3] == pytest.approx((0, 1, 0), abs=1e-6)
                assert transform[1][:3] == pytest.approx((-1, 0, 0), abs=1e-6)
                assert transform[2][:3] == pytest.approx((0, 0, 1), abs=1e-6)
                x, y, z = transform[3][:3]
                assert z == pytest.approx(0)
                observed[item["id"]] = (x - 20, y - 5)
            assert observed[seed] == pytest.approx((0, 0), abs=1e-6)
            assert len(bodies) == len(expected)
            for body, (x, y) in zip(
                sorted(bodies, key=lambda b: b.minimum),
                sorted(expected.values()),
                strict=True,
            ):
                assert body.closed and body.volume_mm3 == pytest.approx(24)
                assert body.minimum == pytest.approx((x + 18.5, y + 3, 0))
                assert body.maximum == pytest.approx((x + 21.5, y + 7, 2))

        if kind != "sketch":
            row = query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == feature_name
        if kind == "applied":
            return {}
        assert len(observed) == len(expected)
        by_slot = {}
        for slot, point in expected.items():
            (identity,) = [
                identity
                for identity, actual in observed.items()
                if all(
                    math.isclose(a, b, abs_tol=1e-6)
                    for a, b in zip(actual, point, strict=True)
                )
            ]
            by_slot[slot] = identity
        assert len(set(by_slot.values())) == len(expected)
        return by_slot

    with native_session(output, command, role="build") as backend:
        witness = ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness")
        if kind == "body":
            backend.execute(ModelIR((witness, ShapeIR(BoxIR(4, 3, 2), name="Seed"))))
            selection = {"bodies": ["Seed"]}
        elif kind == "applied":
            backend.execute(
                ModelIR((witness, ShapeIR(BoxIR(200, 80, 8), name="Plate")))
            )
            source = query(
                backend,
                "solid.cylinder",
                {
                    "diameter": 4,
                    "height": 20,
                    "base": [0, 0, -10],
                    "axis": [0, 0, 1],
                    "operation": "cut",
                    "targets": ["Plate"],
                },
            )["feature"]
            source_name = query(backend, "timeline.inspect", {"feature": source})[
                "name"
            ]
            selection = {"features": [source_name]}
        elif kind == "sketch":
            (sketch,) = backend.execute(
                ModelIR((SketchIR("SeedSketch", Plane.XY, (Circle2DIR(4),)),))
            ).created_sketches
            (curve,) = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            seed = curve["id"]
            selection = {"sketch": sketch, "entities": [seed]}
        else:
            part = ComponentIR(
                "Part",
                (ShapeIR(BoxIR(4, 3, 2), anchor="bottom", name="Block"),),
            )
            result = backend.execute(
                ModelIR(
                    (witness, part, PlacementIR(part, "at", (20, 5, 0), (0, 0, 90)))
                )
            )
            (created,) = result.created_components
            component, seed = created.component, created.occurrence
            selection = {"occurrences": [[seed]]}

        for name, value, unit in (
            ("count_n", 4, ""),
            ("pitch_mm", -15, "mm"),
            ("second_mm", -12, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        options = {
            "alignment": "center" if centered else "right",
            "reversed": centered,
        }
        if grid:
            options.update(count2=2, spacing2="second_mm", alignment2="right")
        if kind == "sketch":
            query(backend, "sketch.edit", {"sketch": sketch})
            result = query(
                backend,
                "sketch.pattern.rectangular",
                {
                    **selection,
                    **options,
                    "count": "count_n",
                    "spacing": "pitch_mm",
                    "dir": [1, 0],
                },
            )
            assert result["pattern"]
            query(backend, "sketch.finish", {})
        else:
            if grid:
                options["dir2"] = [0, 1, 0]
            feature = query(
                backend,
                "solid.pattern.rectangular",
                {
                    **selection,
                    **options,
                    "count1": "count_n",
                    "spacing1": "pitch_mm",
                    "dir1": [1, 0, 0],
                },
            )["feature"]
            feature_name = query(backend, "timeline.inspect", {"feature": feature})[
                "name"
            ]
        previous = verify(backend, stages[0][2], stages[0][3])
        backend.save(path)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert verify(backend, stages[0][2], stages[0][3]) == previous
        for key, value, xs, y2 in stages[1:]:
            edited = query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edited["errors"] == [], (key, edited)
            current = verify(backend, xs, y2)
            if kind in {"sketch", "occurrence"}:
                assert all(
                    current[slot] == previous[slot]
                    for slot in current.keys() & previous.keys()
                )
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert verify(backend, xs, y2) == current
            previous = current


@pytest.mark.parametrize("initial_sign", [-1, 1])
@pytest.mark.parametrize("kind", ["applied", "sketch"])
@pytest.mark.parametrize("layout", ["right", "center_reversed", "grid"])
def test_signed_omission_replay(
    kind, layout, initial_sign, native_case, native_session, native_query
):
    """Distinguish physical initial selection from persistent logical omission.

    Given: Negative pitch and an omitted generated logical slot.
    When: Reverse the pitch, reopen, shrink the grid, and restore its size.
    Then: The same logical slot remains omitted, not the initial physical index.
    """
    output, command = native_case(f"signed_omission_{kind}_{layout}_{initial_sign}")
    path = output / "model.sc"
    query = native_query
    grid = layout == "grid"
    centered = layout == "center_reversed"
    omitted_slot = (2, 1 if grid else 0)
    stages = [
        (None, None, [0, -15, -30, -45]),
        ("pitch_mm", 15, [0, 15, 30, 45]),
        ("count_n", 2, [0, 15]),
        ("count_n", 4, [0, 15, 30, 45]),
        ("pitch_mm", -15, [0, -15, -30, -45]),
    ]
    if centered:
        stages = [
            (None, None, [0, 15, -15, 30]),
            ("pitch_mm", 15, [0, -15, 15, -30]),
            ("count_n", 2, [0, -15]),
            ("count_n", 4, [0, -15, 15, -30]),
            ("pitch_mm", -15, [0, 15, -15, 30]),
        ]

    if initial_sign > 0:
        stages = [
            (key, -value if key == "pitch_mm" else value, [-x for x in xs])
            for key, value, xs in stages
        ]

    def positions(xs):
        return {
            (i, j): (x, y)
            for i, x in enumerate(xs)
            for j, y in enumerate([0, -12] if grid else [0])
        }

    def circles(backend):
        return [
            c
            for c in query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            if c["type"] == "circle"
        ]

    def verify(backend, xs, stage):
        expected = positions(xs)
        omitted = expected.pop(omitted_slot, None)
        if kind == "applied":
            (plate,) = backend.measure()
            assert plate.closed and plate.name == "Plate"
            assert plate.volume_mm3 == pytest.approx(
                200 * 80 * 8 - len(expected) * 32 * math.pi
            )
            faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
            centers = {
                tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
                for face in faces
                if face.get("cylinder")
                and face["cylinder"]["radius"] == pytest.approx(2)
            }
            assert centers == set(expected.values()), stage
        else:
            observed = circles(backend)
            active = {
                tuple(round(v, 6) for v in c["center_at"][:2])
                for c in observed
                if not c.get("construction")
            }
            suppressed = {
                tuple(round(v, 6) for v in c["center_at"][:2])
                for c in observed
                if c.get("construction")
            }
            assert active == set(expected.values()), (
                stage,
                observed,
            )
            assert suppressed == ({omitted} if omitted is not None else set()), stage
            assert len(observed) == len(expected) + (omitted is not None)
            assert all(c["radius"] == pytest.approx(2) for c in observed)
            assert any(c["id"] == seed for c in observed if not c.get("construction"))

    with native_session(output, command, role="build") as backend:
        if kind == "applied":
            backend.execute(ModelIR((ShapeIR(BoxIR(200, 80, 8), name="Plate"),)))
            source = query(
                backend,
                "solid.cylinder",
                {
                    "diameter": 4,
                    "height": 20,
                    "base": [0, 0, -10],
                    "axis": [0, 0, 1],
                    "operation": "cut",
                    "targets": ["Plate"],
                },
            )["feature"]
            name = query(backend, "timeline.inspect", {"feature": source})["name"]
        else:
            (sketch,) = backend.execute(
                ModelIR((SketchIR("SeedSketch", Plane.XY, (Circle2DIR(4),)),))
            ).created_sketches
            (curve,) = circles(backend)
            seed = curve["id"]
        for key, value, unit in (
            ("count_n", 4, ""),
            ("pitch_mm", 15 * initial_sign, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": unit},
            )
        options = {
            "alignment": "center" if centered else "right",
            "reversed": centered,
        }
        if grid:
            options.update(count2=2, spacing2=-12, alignment2="right")
        if kind == "applied":
            if grid:
                options["dir2"] = [0, 1, 0]
            query(
                backend,
                "solid.pattern.rectangular",
                {
                    **options,
                    "features": [name],
                    "count1": "count_n",
                    "spacing1": "pitch_mm",
                    "dir1": [1, 0, 0],
                    "skip": [6 if grid else 3],
                },
            )
        else:
            query(backend, "sketch.edit", {"sketch": sketch})
            query(
                backend,
                "sketch.pattern.rectangular",
                {
                    **options,
                    "sketch": sketch,
                    "entities": [seed],
                    "count": "count_n",
                    "spacing": "pitch_mm",
                    "dir": [1, 0],
                },
            )
            point = positions(stages[0][2])[omitted_slot]
            (target,) = [
                c["id"]
                for c in circles(backend)
                if tuple(round(v, 6) for v in c["center_at"][:2]) == point
            ]
            query(backend, "sketch.construction", {"curves": [target], "value": True})
            query(backend, "sketch.finish", {})
        verify(backend, stages[0][2], "initial")
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        verify(backend, stages[0][2], "initial reopen")
        for key, value, xs in stages[1:]:
            edited = query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edited["errors"] == [], (key, edited)
            verify(backend, xs, f"{key}={value}")
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            verify(backend, xs, f"{key}={value} reopened")


@pytest.mark.parametrize("kind", ["body", "sketch_literal", "sketch_expression"])
def test_circular_count_one_replay(kind, native_case, native_session, native_query):
    """Research whether a one-original circular pattern can later grow.

    Given: One body or circle offset from a fixed rotation center.
    When: Author count one, grow to three, restore one and reopen.
    Then: The original remains, with exactly the requested generated copies.
    """
    output, command = native_case(f"circular_count_one_{kind}")
    path = output / "model.sc"
    query = native_query

    def verify(backend, count):
        expected = []
        for i in range(count):
            angle = 2 * math.pi * i / count
            if kind == "body":
                expected.append((20 * math.cos(angle), 20 * math.sin(angle)))
            else:
                expected.append((20 - 20 * math.cos(angle), -20 * math.sin(angle)))
        if kind == "body":
            bodies = backend.measure()
            assert len(bodies) == count
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(24) for body in bodies
            )
            observed = {
                body.name: tuple(
                    (body.minimum[n] + body.maximum[n]) / 2 for n in (0, 1)
                )
                for body in bodies
            }
            assert observed["Seed"] == pytest.approx((20, 0), abs=1e-6)
            assert (
                query(backend, "timeline.inspect", {"feature": feature})["id"]
                == feature
            )
        else:
            assert not backend.measure()
            state = query(backend, "sketch.inspect", {"sketch": sketch})
            assert not state["failing"]
            circles = [c for c in state["curves"] if c["type"] == "circle"]
            assert len(circles) == count
            assert all(c["radius"] == pytest.approx(2) for c in circles)
            observed = {c["id"]: tuple(c["center_at"]) for c in circles}
            assert observed[seed] == pytest.approx((0, 0), abs=1e-6)
        assert len(observed) == len(expected)
        for point in expected:
            assert (
                sum(
                    all(
                        math.isclose(a, b, abs_tol=1e-6)
                        for a, b in zip(actual, point, strict=True)
                    )
                    for actual in observed.values()
                )
                == 1
            )

    with native_session(output, command, role="build") as backend:
        query(
            backend,
            "parameters.add",
            {"name": "count_n", "expression": 1, "unit": ""},
        )
        if kind == "body":
            backend.execute(
                ModelIR((ShapeIR(BoxIR(4, 3, 2), position=(20, 0, 0), name="Seed"),))
            )
            feature = query(
                backend,
                "solid.pattern.circular",
                {
                    "bodies": ["Seed"],
                    "count": "count_n",
                    "axis": {"dir": [0, 0, 1]},
                    "angle": 360,
                },
            )["feature"]
        else:
            (sketch,) = backend.execute(
                ModelIR((SketchIR("SeedSketch", Plane.XY, (Circle2DIR(4),)),))
            ).created_sketches
            (curve,) = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            seed = curve["id"]
            query(backend, "sketch.edit", {"sketch": sketch})
            pattern = query(
                backend,
                "sketch.pattern.circular",
                {
                    "sketch": sketch,
                    "entities": [seed],
                    "center": [20, 0],
                    "count": 1 if kind == "sketch_literal" else "count_n",
                    "angle": 360,
                },
            )["pattern"]
            query(backend, "sketch.finish", {})
        verify(backend, 1)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        verify(backend, 1)
        for count in (3, 1, 3):
            if kind == "sketch_literal":
                query(backend, "sketch.edit", {"sketch": sketch})
                result = query(
                    backend,
                    "sketch.pattern.circular",
                    {"sketch": sketch, "pattern": pattern, "count": count},
                )
                assert result["pattern"] == pattern
                query(backend, "sketch.finish", {})
            else:
                result = query(
                    backend,
                    "parameters.change",
                    {"name": "count_n", "expression": count},
                )
                assert result["errors"] == [], result
            verify(backend, count)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            verify(backend, count)
