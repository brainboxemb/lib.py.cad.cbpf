"""Research original-inclusive count and extent without a new CBPF contract."""

import math

import pytest

from cbpf.ir import BoxIR, Circle2DIR, ModelIR, ShapeIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize("kind", ["body", "sketch"])
@pytest.mark.parametrize("centered", [False, True])
@pytest.mark.parametrize("mode", ["count_extent", "count_list"])
def test_count_extent_original_only_replay(
    kind, centered, mode, native_case, native_session, native_query
):
    """Given: A single seed and independent count and extent parameters.
    When: Start at count one, grow, edit extent, shrink and reopen.
    Then: Preserve the seed and verify physical stations and saved associations.
    """
    output, command = native_case(f"{mode}_{kind}_{centered}")
    path = output / "model.sc"
    query = native_query
    count, distance = 1, 60 if mode == "count_extent" else 10
    parameter = "extent_mm" if mode == "count_extent" else "gap_mm"

    def verify(backend):
        offsets = (
            _extent_offsets(count, distance, centered)
            if mode == "count_extent"
            else _list_offsets(count, distance, centered)
        )
        expected = sorted(offsets)
        if kind == "body":
            bodies = backend.measure()
            assert len(bodies) == count + 1
            by_name = {body.name: body for body in bodies}
            witness = by_name.pop("Witness")
            assert witness.volume_mm3 == pytest.approx(8)
            assert witness.minimum == pytest.approx((-1, 99, -1))
            assert witness.maximum == pytest.approx((1, 101, 1))
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(24)
                for body in by_name.values()
            )
            positions = {
                name: (body.minimum[0] + body.maximum[0]) / 2
                for name, body in by_name.items()
            }
            assert positions["Seed"] == pytest.approx(0)
            assert sorted(positions.values()) == pytest.approx(expected)
            row = query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == feature_name
            return {}
        state = query(backend, "sketch.inspect", {"sketch": sketch})
        circles = [curve for curve in state["curves"] if curve["type"] == "circle"]
        assert len(circles) == count
        assert all(
            curve["radius"] == pytest.approx(2)
            and curve["center_at"][1] == pytest.approx(0, abs=1e-6)
            for curve in circles
        )
        positions = {curve["id"]: curve["center_at"][0] for curve in circles}
        assert positions[seed] == pytest.approx(0, abs=1e-6)
        assert sorted(positions.values()) == pytest.approx(expected, abs=1e-6)
        assert not state["failing"]
        assert backend.measure() == ()
        return {
            slot: next(
                identity
                for identity, x in positions.items()
                if math.isclose(x, offset, abs_tol=1e-6)
            )
            for slot, offset in enumerate(offsets)
        }

    with native_session(output, command, role="build") as backend:
        if kind == "body":
            backend.execute(
                ModelIR(
                    (
                        ShapeIR(BoxIR(4, 3, 2), name="Seed"),
                        ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness"),
                    )
                )
            )
        else:
            (sketch,) = backend.execute(
                ModelIR((SketchIR("SeedSketch", Plane.XY, (Circle2DIR(4),)),))
            ).created_sketches
            (curve,) = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            seed = curve["id"]
        for name, value, unit in (
            ("copies_count", count, ""),
            (parameter, distance, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        options = {
            "distance1": mode,
            "alignment": "center" if centered else "right",
            "reversed": centered,
        }
        if mode == "count_extent":
            options["extent1"] = parameter
        else:
            options["spacing_list1"] = [
                parameter,
                f"2 * {parameter}",
                f"3 * {parameter}",
            ]
        if kind == "body":
            result = query(
                backend,
                "solid.pattern.rectangular",
                {
                    "bodies": ["Seed"],
                    "count1": "copies_count",
                    "dir1": [1, 0, 0],
                    **options,
                },
            )
            feature = result["feature"]
            feature_name = query(backend, "timeline.inspect", {"feature": feature})[
                "name"
            ]
        else:
            query(backend, "sketch.edit", {"sketch": sketch})
            result = query(
                backend,
                "sketch.pattern.rectangular",
                {
                    "sketch": sketch,
                    "entities": [seed],
                    "count": "copies_count",
                    "dir": [1, 0],
                    **options,
                },
            )
            assert result["pattern"]
            query(backend, "sketch.finish", {})
        previous = verify(backend)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert verify(backend) == previous
        edits = [
            ("copies_count", 4),
            (parameter, 90 if mode == "count_extent" else 15),
            ("copies_count", 3),
            ("copies_count", 1),
            ("copies_count", 4),
        ]
        if mode == "count_list":
            edits.extend([("copies_count", 8), ("copies_count", 5)])
        for name, value in edits:
            result = query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == [], result
            if name == "copies_count":
                count = value
            else:
                distance = value
            current = verify(backend)
            # Sketch instance identity is distinct from generated body names.
            assert all(
                current[slot] == previous[slot]
                for slot in current.keys() & previous.keys()
            )
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert verify(backend) == current
            previous = current


@pytest.mark.parametrize("centered", [False, True])
@pytest.mark.parametrize(
    "mode, omit",
    [
        ("count_extent", False),
        ("count_list", False),
        ("count_extent", True),
        ("count_list", True),
        ("spacing_extent", True),
    ],
)
def test_count_extent_applied_cut_replay(
    centered, mode, omit, native_case, native_session, native_query
):
    """Given: A plate with one applied bore and editable count and extent.
    When: Repeat the exact observed cut through growth, shrink and reopening.
    Then: Preserve the receiver, source feature and independent hole positions.
    """
    output, command = native_case(f"{mode}_applied_{centered}_{omit}")
    path = output / "model.sc"
    query = native_query
    width = 240 if mode == "count_extent" else 480
    plate = ShapeIR(BoxIR(width, 40, 8), name="Plate")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness")
    count = 5 if omit else 1
    distance = {"count_extent": 60, "count_list": 10, "spacing_extent": 80}[mode]
    parameter = "gap_mm" if mode == "count_list" else "extent_mm"
    omitted_slot = 6 if mode == "spacing_extent" else 2

    def stations():
        if mode == "count_extent":
            offsets = _extent_offsets(count, distance, centered)
        elif mode == "count_list":
            offsets = _list_offsets(count, distance, centered)
        else:
            reach = distance / 2 if centered else distance
            positive = list(range(15, int(reach) + 1, 15))
            if positive[-1] != reach:
                positive.append(reach)
            offsets = [0]
            for position in positive:
                if centered:
                    offsets.append(-position)
                offsets.append(position)
        return [
            position
            for slot, position in enumerate(offsets)
            if not omit or slot != omitted_slot
        ]

    def verify(backend):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Plate", "Witness"}
        body, sentinel = bodies["Plate"], bodies["Witness"]
        assert body.closed and sentinel.closed
        assert body.minimum == pytest.approx((-width / 2, -20, -4))
        assert body.maximum == pytest.approx((width / 2, 20, 4))
        assert body.volume_mm3 == pytest.approx(
            width * 40 * 8 - len(stations()) * 32 * math.pi
        )
        assert sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((-1, 99, -1))
        assert sentinel.maximum == pytest.approx((1, 101, 1))
        faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert len(centers) == len(stations())
        assert sorted(x for x, _ in centers) == pytest.approx(
            sorted(stations()), abs=1e-6
        )
        assert all(y == 0 for _, y in centers)
        for identity, name in ((source, source_name), (feature, feature_name)):
            row = query(backend, "timeline.inspect", {"feature": identity})
            assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((witness, plate)))
        cut = query(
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
        )
        source = cut["feature"]
        source_name = query(backend, "timeline.inspect", {"feature": source})["name"]
        for name, value, unit in (
            ("copies_count", count, ""),
            (parameter, distance, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        options = {
            "distance1": mode,
            "alignment": "center" if centered else "right",
            "reversed": centered,
        }
        if mode == "spacing_extent":
            options.update(extent1=parameter, spacing1=15, copy_at_end1=True)
        elif mode == "count_extent":
            options.update(extent1=parameter, count1="copies_count")
        else:
            options["count1"] = "copies_count"
            options["spacing_list1"] = [
                parameter,
                f"2 * {parameter}",
                f"3 * {parameter}",
            ]
        if omit:
            options["skip"] = [omitted_slot + 1]
        result = query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": [source_name],
                "dir1": [1, 0, 0],
                **options,
            },
        )
        feature = result["feature"]
        assert feature != source
        feature_name = query(backend, "timeline.inspect", {"feature": feature})["name"]
        verify(backend)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        verify(backend)
        edits = [
            ("copies_count", 4),
            (parameter, 90 if mode == "count_extent" else 15),
            ("copies_count", 3),
            ("copies_count", 1),
            ("copies_count", 4),
        ]
        if mode == "count_list":
            edits.extend([("copies_count", 8), ("copies_count", 5)])
        if omit and mode != "spacing_extent":
            edits.append(("copies_count", 5))
        if mode == "spacing_extent":
            # Keep every surviving 4 mm bore disjoint at the partial endpoint.
            edits = [(parameter, value) for value in (90, 100, 45, 80)]
        for name, value in edits:
            result = query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == [], result
            if name == "copies_count":
                count = value
            else:
                distance = value
            verify(backend)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            verify(backend)


def _extent_offsets(count, extent, centered):
    if count == 1:
        return [0]
    pitch = extent / (count - 1)
    if centered:
        return [
            (-(index + 1) // 2 if index % 2 else index // 2) * pitch
            for index in range(count)
        ]
    return [index * pitch for index in range(count)]


def _list_offsets(count, gap, centered):
    # The cyclic list starts again independently on each side of the original.
    def reach(steps):
        return sum(gap * (1 + index % 3) for index in range(steps))

    if centered:
        return [
            -reach((index + 1) // 2) if index % 2 else reach(index // 2)
            for index in range(count)
        ]
    return [reach(index) for index in range(count)]


@pytest.mark.parametrize("kind", ["body", "sketch"])
@pytest.mark.parametrize("centered", [False, True])
@pytest.mark.parametrize(
    "copy_at_end, fractional", [(False, False), (True, False), (True, True)]
)
def test_spacing_extent_replay(
    kind, centered, copy_at_end, fractional, native_case, native_session, native_query
):
    """Given: A fixed pitch and editable extent without an authored count.
    When: Cross exact divisors and partial end intervals, then reopen.
    Then: Derive the physical stations without duplicate end copies.
    """
    case = f"spacing_extent_{kind}_{centered}_{copy_at_end}"
    output, command = native_case(f"{case}_fractional" if fractional else case)
    path = output / "model.sc"
    query = native_query
    if fractional:
        scale = 2 if centered else 1
        pitch = 10.1
        # The near-divisors on either side of 30.3 differ only by float noise.
        stages = (
            (34.0 * scale, [10.1, 20.2, 30.3, 34.0]),
            (40.4 * scale, [10.1, 20.2, 30.3, 40.4]),
            ((30.3 + 1e-10) * scale, [10.1, 20.2, 30.3]),
            ((30.3 - 1e-10) * scale, [10.1, 20.2, 30.3]),
            (34.0 * scale, [10.1, 20.2, 30.3, 34.0]),
        )
    else:
        pitch = 15
        # Preserve the independently enumerated integer-pitch replay cases.

        def stations(extent):
            limit = extent / 2 if centered else extent
            result = [15 * n for n in range(1, int(limit // 15) + 1)]
            if copy_at_end and not math.isclose(result[-1], limit):
                result.append(limit)
            return result

        stages = tuple((extent, stations(extent)) for extent in (80, 90, 45, 30, 80))
    initial_extent, initial_stations = stages[0]

    def verify(backend, positive):
        expected = (
            sorted([0, *positive, *(-x for x in positive)])
            if centered
            else [0, *positive]
        )
        if kind == "body":
            bodies = backend.measure()
            assert len(bodies) == len(expected)
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(8) for body in bodies
            )
            positions = {
                body.name: (body.minimum[0] + body.maximum[0]) / 2 for body in bodies
            }
            assert positions["Seed"] == pytest.approx(0)
            assert sorted(positions.values()) == pytest.approx(expected)
            return
        state = query(backend, "sketch.inspect", {"sketch": sketch})
        circles = [curve for curve in state["curves"] if curve["type"] == "circle"]
        assert len(circles) == len(expected)
        positions = {curve["id"]: curve["center_at"][0] for curve in circles}
        assert positions[seed] == pytest.approx(0)
        assert sorted(positions.values()) == pytest.approx(expected, abs=1e-6)
        assert not state["failing"]
        return {
            offset: next(
                identity
                for identity, x in positions.items()
                if math.isclose(x, offset, abs_tol=1e-6)
            )
            for offset in expected
        }

    with native_session(output, command, role="build") as backend:
        query(
            backend,
            "parameters.add",
            {"name": "extent_mm", "expression": initial_extent, "unit": "mm"},
        )
        options = {
            "distance1": "spacing_extent",
            "extent1": "extent_mm",
            "copy_at_end1": copy_at_end,
            "alignment": "center" if centered else "right",
        }
        if kind == "body":
            backend.execute(ModelIR((ShapeIR(BoxIR(2, 2, 2), name="Seed"),)))
            query(
                backend,
                "solid.pattern.rectangular",
                {
                    "bodies": ["Seed"],
                    "dir1": [1, 0, 0],
                    "spacing1": pitch,
                    **options,
                },
            )
        else:
            (sketch,) = backend.execute(
                ModelIR((SketchIR("SeedSketch", Plane.XY, (Circle2DIR(2),)),))
            ).created_sketches
            (curve,) = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            seed = curve["id"]
            query(backend, "sketch.edit", {"sketch": sketch})
            query(
                backend,
                "sketch.pattern.rectangular",
                {
                    "sketch": sketch,
                    "entities": [seed],
                    "dir": [1, 0],
                    "spacing": pitch,
                    **options,
                },
            )
            query(backend, "sketch.finish", {})
        previous = verify(backend, initial_stations)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert verify(backend, initial_stations) == previous
        for stage, (extent, positive) in enumerate(stages[1:], start=1):
            result = query(
                backend,
                "parameters.change",
                {"name": "extent_mm", "expression": extent},
            )
            assert result["errors"] == [], result
            current = verify(backend, positive)
            if kind == "sketch":
                # Test surviving physical stations and the partial-to-full end slot.
                assert all(
                    previous[offset] == current[offset]
                    for offset in previous.keys() & current.keys()
                )
                if stage == 1 and copy_at_end:
                    previous_end = initial_stations[-1]
                    current_end = positive[-1]
                    assert previous[previous_end] == current[current_end]
                    if centered:
                        assert previous[-previous_end] == current[-current_end]
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert verify(backend, positive) == current
            previous = current


@pytest.mark.parametrize("mode", ["count_list", "spacing_extent"])
def test_nonuniform_selected_profiles(mode, native_case, native_session, native_query):
    """Given: A nonuniform row and two exact initial circle identities.
    When: Edit its distance and grow or shrink unselected members.
    Then: The cut follows the selected curves, not a changing index set.
    """
    output, command = native_case(f"selected_{mode}")
    path = output / "model.sc"
    query = native_query

    def verify(backend, expected):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Plate", "Witness"}
        plate, witness = bodies["Plate"], bodies["Witness"]
        assert plate.closed and witness.closed
        assert plate.minimum == pytest.approx((-240, -20, -4))
        assert plate.maximum == pytest.approx((240, 20, 4))
        assert plate.volume_mm3 == pytest.approx(480 * 40 * 8 - 64 * math.pi)
        assert witness.volume_mm3 == pytest.approx(8)
        assert witness.minimum == pytest.approx((-1, 99, -1))
        assert witness.maximum == pytest.approx((1, 101, 1))
        circles = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
        selected = {
            tuple(round(v, 6) for v in curve["center_at"])
            for curve in circles
            if curve["id"] in selected_ids
        }
        assert selected == {(0, 0), (expected, 0)}
        faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert centers == selected
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        plate = ShapeIR(BoxIR(480, 40, 8), name="Plate")
        witness = ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness")
        backend.execute(ModelIR((plate, witness)))
        if mode == "count_list":
            parameters = (("copies_count", 4, ""), ("gap_mm", 10, "mm"))
            options = {
                "count": "copies_count",
                "spacing_list1": ["gap_mm", "2 * gap_mm", "3 * gap_mm"],
            }
            initial = 30
            edits = (
                ("gap_mm", 15, 45),
                ("copies_count", 7, 45),
                ("copies_count", 3, 45),
                ("gap_mm", 10, 30),
            )
        else:
            parameters = (("extent_mm", 80, "mm"),)
            options = {
                "spacing": 15,
                "extent1": "extent_mm",
                "copy_at_end1": True,
            }
            initial = 80
            # The old endpoint becomes a regular slot; a new endpoint is unselected.
            edits = (
                ("extent_mm", 90, 90),
                ("extent_mm", 95, 90),
                ("extent_mm", 80, 80),
            )
        for parameter, value, unit in parameters:
            query(
                backend,
                "parameters.add",
                {"name": parameter, "expression": value, "unit": unit},
            )
        sketch = query(
            backend,
            "sketch.create",
            {
                "name": "Selected row",
                "plane": {
                    "origin": [0, 0, 4],
                    "x_dir": [1, 0, 0],
                    "y_dir": [0, 1, 0],
                },
            },
        )["sketch"]
        (seed,) = query(
            backend, "sketch.circle.center", {"center": [0, 0], "radius": 2}
        )["curves"]
        query(
            backend,
            "sketch.pattern.rectangular",
            {
                "entities": [seed],
                "dir": [1, 0],
                "distance1": mode,
                **options,
            },
        )
        query(backend, "sketch.finish", {})
        curves = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
        selected_ids = {
            curve["id"]
            for curve in curves
            if math.isclose(curve["center_at"][0], initial, abs_tol=1e-6)
            or curve["id"] == seed
        }
        assert len(selected_ids) == 2
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "profiles": [
                    {"curves": [identity]} for identity in sorted(selected_ids)
                ],
                "through_all": True,
                "direction": "negative",
                "operation": "cut",
                "targets": ["Plate"],
            },
        )["feature"]
        name = query(backend, "timeline.inspect", {"feature": feature})["name"]
        verify(backend, initial)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        verify(backend, initial)
        for parameter, value, expected in edits:
            result = query(
                backend,
                "parameters.change",
                {"name": parameter, "expression": value},
            )
            assert result["errors"] == []
            verify(backend, expected)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            verify(backend, expected)


@pytest.mark.parametrize(
    "kind", ["body", "sketch", "cut", "sketch_select", "sketch_suppress"]
)
@pytest.mark.parametrize("list_first", [False, True])
def test_mixed_rectangular_distances_replay(
    kind, list_first, native_case, native_session, native_query
):
    """Given: A mixed two-axis grid with independent editable distances.
    When: Edit each parameter and reopen the saved model after each edit.
    Then: Preserve exact seed, grid identities and optional omitted address.
    """
    output, command = native_case(f"mixed_grid_{kind}_{list_first}")
    path = output / "model.sc"
    query = native_query
    is_sketch = kind in ("sketch", "sketch_select", "sketch_suppress")
    is_plate = kind in ("cut", "sketch_select", "sketch_suppress")
    # Independent explicit positions in logical distance-axis coordinates.
    states = (
        ((0, -12, 12, -30), (0, -20, -40, -55)),
        ((0, -16, 16, -40), (0, -20, -40, -55)),
        ((0, -16, 16, -40, 40), (0, -20, -40, -55)),
        ((0, -16, 16, -40, 40), (0, -20, -40, -60)),
        ((0, -16, 16, -40, 40), (0, -20, -40, -60, -75)),
        ((0, -16, 16), (0, -20, -40, -60, -75)),
        ((0,), (0, -20, -40, -60, -75)),
        ((0,), (0, -20, -40, -55)),
        ((0, -16, 16, -40), (0, -20, -40, -55)),
    )

    def xy(a, b):
        return (a, b) if list_first else (b, a)

    def verify_plate(backend, expected):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Plate", "Witness"}
        plate, witness = bodies["Plate"], bodies["Witness"]
        assert plate.closed and witness.closed
        assert plate.minimum == pytest.approx((-120, -120, -4))
        assert plate.maximum == pytest.approx((120, 120, 4))
        assert plate.volume_mm3 == pytest.approx(
            240 * 240 * 8 - len(expected) * 8 * math.pi
        )
        assert witness.minimum == pytest.approx((-1, 199, -1))
        assert witness.maximum == pytest.approx((1, 201, 1))
        assert witness.volume_mm3 == pytest.approx(8)
        faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(1)
        }
        assert centers == set(expected)
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == feature_name

    def verify(backend, index):
        gaps, reaches = states[index]
        slots = {
            (i, j): xy(a, b) for i, a in enumerate(gaps) for j, b in enumerate(reaches)
        }
        if kind == "cut":
            # The address is a pair, not a flattened index in the edited grid.
            slots.pop((1, 2), None)
        expected = sorted(slots.values())
        if kind == "cut":
            verify_plate(backend, expected)
            row = query(backend, "timeline.inspect", {"feature": source})
            assert row["id"] == source and row["name"] == source_name
            return {}
        if kind == "body":
            bodies = backend.measure()
            assert len(bodies) == len(expected)
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(8) for body in bodies
            )
            positions = {
                body.name: tuple(
                    round((lo + hi) / 2, 6)
                    for lo, hi in zip(body.minimum, body.maximum)
                )
                for body in bodies
            }
            assert positions["Seed"] == (0, 0, 0)
            assert sorted(positions.values()) == [(x, y, 0) for x, y in expected]
            row = query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == feature_name
            return {}
        state = query(backend, "sketch.inspect", {"sketch": sketch})
        circles = [curve for curve in state["curves"] if curve["type"] == "circle"]
        assert len(circles) == len(expected)
        assert all(curve["radius"] == pytest.approx(1) for curve in circles)
        assert not state["failing"]
        positions = {
            curve["id"]: tuple(round(v, 6) for v in curve["center_at"])
            for curve in circles
        }
        assert positions[seed] == (0, 0)
        assert sorted(positions.values()) == expected
        identities = {position: identity for identity, position in positions.items()}
        indexed = {slot: identities[position] for slot, position in slots.items()}
        construction = {curve["id"] for curve in circles if curve.get("construction")}
        if kind == "sketch_select":
            assert not construction
            assert indexed[1, 2] == selected_id
            verify_plate(backend, [slots[0, 0], slots[1, 2]])
        elif kind == "sketch_suppress":
            holes = set(expected)
            if index < 6:
                assert indexed[1, 2] == selected_id
                assert construction == {selected_id}
                holes.remove(slots[1, 2])
            else:
                assert not construction
                if (1, 2) in indexed:
                    assert indexed[1, 2] != selected_id
            verify_plate(backend, holes)
        else:
            assert backend.measure() == ()
        return indexed

    with native_session(output, command, role="build") as backend:
        for name, value, unit in (
            ("row_count", 4, ""),
            ("gap_mm", 12, "mm"),
            ("span_mm", 55, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        list_axis, extent_axis = (1, 2) if list_first else (2, 1)
        list_count = "count" if is_sketch else "count1"
        extent_spacing = "spacing" if is_sketch else "spacing1"
        if list_axis == 2:
            list_count = "count2"
        if extent_axis == 2:
            extent_spacing = "spacing2"
        first_dir = "dir" if is_sketch else "dir1"
        options = {
            first_dir: [1, 0] if is_sketch else [1, 0, 0],
            "dir2": [0, 1] if is_sketch else [0, 1, 0],
            f"distance{list_axis}": "count_list",
            f"spacing_list{list_axis}": ["gap_mm", "1.5 * gap_mm"],
            list_count: "row_count",
            f"distance{extent_axis}": "spacing_extent",
            f"extent{extent_axis}": "span_mm",
            f"copy_at_end{extent_axis}": True,
            extent_spacing: 20,
            "alignment": "center" if list_first else "left",
            "alignment2": "left" if list_first else "center",
            "reversed": list_first,
            "reversed2": not list_first,
        }
        if is_plate:
            backend.execute(
                ModelIR(
                    (
                        ShapeIR(BoxIR(240, 240, 8), name="Plate"),
                        ShapeIR(BoxIR(2, 2, 2), position=(0, 200, 0), name="Witness"),
                    )
                )
            )
        if not is_sketch:
            if kind == "cut":
                source = query(
                    backend,
                    "solid.cylinder",
                    {
                        "diameter": 2,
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
                # Both axes initially have four stations. The command's
                # 1-based number selects the same address in either axis order.
                selection = {
                    "features": [source_name],
                    "skip": [7 if list_first else 10],
                }
            else:
                backend.execute(ModelIR((ShapeIR(BoxIR(2, 2, 2), name="Seed"),)))
                selection = {"bodies": ["Seed"]}
            result = query(
                backend,
                "solid.pattern.rectangular",
                {**selection, **options},
            )
            feature = result["feature"]
            feature_name = query(backend, "timeline.inspect", {"feature": feature})[
                "name"
            ]
        else:
            if is_plate:
                sketch = query(
                    backend,
                    "sketch.create",
                    {
                        "name": "Mixed grid",
                        "plane": {
                            "origin": [0, 0, 4],
                            "x_dir": [1, 0, 0],
                            "y_dir": [0, 1, 0],
                        },
                    },
                )["sketch"]
                (seed,) = query(
                    backend, "sketch.circle.center", {"center": [0, 0], "radius": 1}
                )["curves"]
            else:
                (sketch,) = backend.execute(
                    ModelIR((SketchIR("SeedSketch", Plane.XY, (Circle2DIR(2),)),))
                ).created_sketches
                (curve,) = query(backend, "sketch.inspect", {"sketch": sketch})[
                    "curves"
                ]
                seed = curve["id"]
                query(backend, "sketch.edit", {"sketch": sketch})
            result = query(
                backend,
                "sketch.pattern.rectangular",
                {"sketch": sketch, "entities": [seed], **options},
            )
            assert result["pattern"]
            if is_plate:
                state = query(backend, "sketch.inspect", {"sketch": sketch})
                (selected_id,) = (
                    curve["id"]
                    for curve in state["curves"]
                    if curve["type"] == "circle"
                    and tuple(round(v, 6) for v in curve["center_at"]) == xy(-12, -40)
                )
                if kind == "sketch_suppress":
                    query(
                        backend,
                        "sketch.construction",
                        {"curves": [selected_id], "value": True},
                    )
            query(backend, "sketch.finish", {})
            if is_plate:
                profiles = (
                    [{"curves": [seed]}, {"curves": [selected_id]}]
                    if kind == "sketch_select"
                    else "all"
                )
                feature = query(
                    backend,
                    "solid.extrude",
                    {
                        "sketch": sketch,
                        "profiles": profiles,
                        "through_all": True,
                        "direction": "negative",
                        "operation": "cut",
                        "targets": ["Plate"],
                    },
                )["feature"]
                feature_name = query(backend, "timeline.inspect", {"feature": feature})[
                    "name"
                ]
        previous = verify(backend, 0)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert verify(backend, 0) == previous
        edits = (
            ("gap_mm", 16),
            ("row_count", 5),
            ("span_mm", 60),
            ("span_mm", 75),
            ("row_count", 3),
            ("row_count", 1),
            ("span_mm", 55),
            ("row_count", 4),
        )
        if kind == "sketch_select":
            # Fixed selection does not promise survival of a deleted curve.
            edits = edits[:5]
        for index, (parameter, value) in enumerate(edits, start=1):
            result = query(
                backend, "parameters.change", {"name": parameter, "expression": value}
            )
            assert result["errors"] == [], result
            current = verify(backend, index)
            assert all(
                current[slot] == previous[slot]
                for slot in current.keys() & previous.keys()
            )
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert verify(backend, index) == current
            previous = current


@pytest.mark.parametrize("mode", ["count_extent", "count_list"])
def test_nonuniform_auto_suppression_boundary(
    mode, native_case, native_session, native_query
):
    """Given: A count-driven nonuniform row and one exclusive cut.
    When: Switch the count to zero, edit distance, and restore the row.
    Then: The exact cut switches while the original curve stays editable.
    """
    output, command = native_case(f"auto_suppression_{mode}")
    path = output / "model.sc"
    query = native_query
    initial = (0, 30, 60) if mode == "count_extent" else (0, 10, 30)
    expanded = (0, 30, 60, 90) if mode == "count_extent" else (0, 15, 45, 60)

    def verify(backend, expected):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Plate", "Witness"}
        plate, witness = bodies["Plate"], bodies["Witness"]
        assert plate.closed and witness.closed
        assert plate.minimum == pytest.approx((-120, -20, -4))
        assert plate.maximum == pytest.approx((120, 20, 4))
        assert plate.volume_mm3 == pytest.approx(
            240 * 40 * 8 - len(expected) * 32 * math.pi
        )
        assert witness.minimum == pytest.approx((-1, 99, -1))
        assert witness.maximum == pytest.approx((1, 101, 1))
        assert witness.volume_mm3 == pytest.approx(8)
        faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert centers == {(x, 0) for x in expected}
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == name
        assert row["suppressed"] is (not expected)
        assert row["error"] is None
        state = query(backend, "sketch.inspect", {"sketch": sketch})
        circles = [curve for curve in state["curves"] if curve["type"] == "circle"]
        assert len(circles) == max(len(expected), 1)
        assert all(curve["radius"] == pytest.approx(2) for curve in circles)
        positions = {
            curve["id"]: tuple(round(v, 6) for v in curve["center_at"])
            for curve in circles
        }
        assert positions[seed] == (0, 0)
        assert set(positions.values()) == {(x, 0) for x in expected or (0,)}
        assert not state["failing"]
        table = query(backend, "config.table", {})
        assert {rule["id"] for rule in table["rules"]} == {"zero_lt", "zero_ge"}
        assert all(rule["enabled"] for rule in table["rules"])

    with native_session(output, command, role="build") as backend:
        plate = ShapeIR(BoxIR(240, 40, 8), name="Plate")
        witness = ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 0), name="Witness")
        backend.execute(ModelIR((plate, witness)))
        for key, value, unit in (("row_count", 3, ""), ("distance_mm", 10, "mm")):
            query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": unit},
            )
        sketch = query(
            backend,
            "sketch.create",
            {
                "name": "Optional row",
                "plane": {
                    "origin": [0, 0, 4],
                    "x_dir": [1, 0, 0],
                    "y_dir": [0, 1, 0],
                },
            },
        )["sketch"]
        (seed,) = query(
            backend, "sketch.circle.center", {"center": [0, 0], "radius": 2}
        )["curves"]
        options = (
            {"extent1": "6 * distance_mm"}
            if mode == "count_extent"
            else {"spacing_list1": ["distance_mm", "2 * distance_mm"]}
        )
        query(
            backend,
            "sketch.pattern.rectangular",
            {
                "entities": [seed],
                "dir": [1, 0],
                "distance1": mode,
                "count": "if(row_count, row_count, 1)",
                **options,
            },
        )
        query(backend, "sketch.finish", {})
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "profiles": "all",
                "through_all": True,
                "direction": "negative",
                "operation": "cut",
                "targets": ["Plate"],
            },
        )["feature"]
        name = query(backend, "timeline.inspect", {"feature": feature})["name"]
        query(
            backend,
            "config.configure",
            {"params": ["row_count"], "features": [name]},
        )
        query(
            backend,
            "config.row",
            {
                "name": "Default",
                "values": {"param:row_count": "3", f"suppress:{name}": "false"},
            },
        )
        # The existing automatic cut switch uses the authored count expression.
        threshold = "if(row_count, row_count, row_count + max(abs(row_count), 1))"
        rules = [
            {
                "id": f"zero_{operator}",
                "name": f"zero_{operator}",
                "enabled": True,
                "condition": {
                    "type": "parameter",
                    "parameter": "row_count",
                    "operator": operator,
                    "expression": threshold,
                },
                "effect": {
                    "type": "drive_suppression",
                    "feature": feature,
                    "value": suppressed,
                },
            }
            for operator, suppressed in (("lt", True), ("ge", False))
        ]
        query(backend, "config.rule", {"rules": rules})
        active = query(backend, "config.activate", {"row": "Default"})
        assert active["errors"] == [] and active["matches"]
        verify(backend, initial)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        verify(backend, initial)
        for key, value, expected in (
            ("row_count", 0, ()),
            ("distance_mm", 15, ()),
            ("row_count", 4, expanded),
            ("row_count", 1, (0,)),
            ("row_count", 0, ()),
            ("distance_mm", 10, ()),
            ("row_count", 3, initial),
        ):
            result = query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert result["errors"] == [], result
            verify(backend, expected)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            verify(backend, expected)


@pytest.mark.parametrize("kind", ["body", "sketch"])
@pytest.mark.parametrize("boundary", ["empty_list", "unused_zero", "span", "half_span"])
def test_nonuniform_invalid_distance_boundary(
    kind, boundary, native_case, native_session, native_query
):
    """Given: A valid seed and an invalid nonuniform distance definition.
    When: Send the same authored quantities to either native pattern command.
    Then: Observe rejection without altering the seed or creating a copy.
    """
    output, command = native_case(f"invalid_{kind}_{boundary}")
    query = native_query
    options = {
        "empty_list": {"distance1": "count_list", "spacing_list1": []},
        "unused_zero": {"distance1": "count_list", "spacing_list1": ["10 mm", "0 mm"]},
        "span": {"distance1": "spacing_extent", "extent1": 10},
        "half_span": {
            "distance1": "spacing_extent",
            "extent1": 30,
            "alignment": "center",
        },
    }[boundary]
    with native_session(output, command, role="build") as backend:
        if kind == "body":
            backend.execute(ModelIR((ShapeIR(BoxIR(2, 2, 2), name="Seed"),)))
            cmd = "solid.pattern.rectangular"
            args = {"bodies": ["Seed"], "dir1": [1, 0, 0]}
            count_key, spacing_key = "count1", "spacing1"
        else:
            (sketch,) = backend.execute(
                ModelIR((SketchIR("SeedSketch", Plane.XY, (Circle2DIR(2),)),))
            ).created_sketches
            (curve,) = query(backend, "sketch.inspect", {"sketch": sketch})["curves"]
            seed = curve["id"]
            query(backend, "sketch.edit", {"sketch": sketch})
            cmd = "sketch.pattern.rectangular"
            args = {"entities": [seed], "dir": [1, 0]}
            count_key, spacing_key = "count", "spacing"
        if boundary in ("empty_list", "unused_zero"):
            args[count_key] = 1
        else:
            args[spacing_key] = 20
        with pytest.raises(ForgeError) as failure:
            query(backend, cmd, {**args, **options})
        assert failure.value.code == "BACKEND_COMMAND_FAILED"
        message = str(failure.value).lower()
        assert "spacing" in message or "extent" in message
        if kind == "body":
            (body,) = backend.measure()
            assert body.name == "Seed" and body.closed
            assert body.volume_mm3 == pytest.approx(8)
            assert body.minimum == pytest.approx((-1, -1, -1))
            assert body.maximum == pytest.approx((1, 1, 1))
        else:
            state = query(backend, "sketch.inspect", {"sketch": sketch})
            (circle,) = state["curves"]
            assert circle["id"] == seed and circle["type"] == "circle"
            assert circle["radius"] == pytest.approx(1)
            assert circle["center_at"] == pytest.approx((0, 0))
            assert not state["failing"]
            query(backend, "sketch.finish", {})
            assert backend.measure() == ()
