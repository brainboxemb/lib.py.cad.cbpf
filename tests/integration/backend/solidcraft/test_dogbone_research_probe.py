"""Research the pinned SolidCraft CNC corner-relief feature, not CBPF public API."""

import math

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, ShapeIR


@pytest.mark.parametrize(
    ("style", "selection", "side", "initial_width", "edited_width"),
    [
        ("normal", "edges", None, 20, 24),
        ("normal", "faces", None, 20, 24),
        ("minimal", "faces", None, 20, 24),
        ("t_bone", "faces", "longer", 20, 24),
        ("t_bone", "faces", "shorter", 20, 24),
        ("t_bone", "faces", "longer", 10, 12),
        ("t_bone", "faces", "shorter", 10, 12),
        ("t_bone", "faces", "longer", 20, 12),
        ("t_bone", "faces", "shorter", 20, 12),
        ("t_bone", "faces", "longer", 10, 18),
        ("t_bone", "faces", "shorter", 10, 18),
        ("t_bone", "faces", "longer", 14, 18),
        ("t_bone", "faces", "shorter", 14, 18),
        ("t_bone", "faces", "longer", 20, 14),
        ("t_bone", "faces", "shorter", 20, 14),
    ],
)
def test_dogbone_blind_pocket_saved_edits(
    style,
    selection,
    side,
    initial_width,
    edited_width,
    native_case,
    native_session,
    native_query,
):
    """Given: A blind rectangular pocket in a plate and an independent cube.
    When: Apply reliefs and edit bit diameter and pocket width.
    Then: The same feature retains exact closed geometry and ownership.
    """
    output, command = native_case(
        f"dogbone_pocket_{style}_{selection}_{side}_{initial_width}_{edited_width}"
    )
    design = output / "model.sc"
    plate = ShapeIR(
        BoxIR(40, 30, 10), position=(20, 15, 0), anchor="bottom", name="Plate"
    )
    witness = ShapeIR(
        BoxIR(2, 2, 2), position=(60, 0, 0), anchor="bottom", name="Sentinel"
    )
    model = ModelIR((plate, witness))
    feature = None

    def expected_volume(width, diameter):
        radius = diameter / 2
        if style == "normal":
            area = (math.pi / 2 - 1) * radius**2
        elif style == "t_bone":
            area = math.pi * radius**2 / 2
        else:
            distance = (radius + 0.2) / math.sqrt(2)
            area = 2 * (
                radius**2 * math.acos(distance / radius)
                - distance * math.sqrt(radius**2 - distance**2)
            )
        return 40 * 30 * 10 - width * 14 * 6 - 4 * area * 6

    def verify(backend, width, diameter):
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Plate", "Sentinel"}
        body = measured["Plate"]
        assert body.closed
        assert body.minimum == pytest.approx((0, 0, 0))
        assert body.maximum == pytest.approx((40, 30, 10))
        assert body.volume_mm3 == pytest.approx(
            expected_volume(width, diameter), rel=1e-7
        )
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((59, -1, 0))
        assert sentinel.maximum == pytest.approx((61, 1, 2))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Reliefs"
        )
        if style == "t_bone":
            radius = diameter / 2
            # Probe both walls independently, away from tangency. The
            # For equal walls, the longer choice follows the counter-clockwise
            # void wedge about +Z; the shorter choice takes its complement.
            points = [(10 + width / 2, 15, 4), (2, 2, 10)]
            for x, y, sx, sy in (
                (10, 8, 1, 1),
                (10 + width, 8, -1, 1),
                (10 + width, 22, -1, -1),
                (10, 22, 1, -1),
            ):
                x_wall_longer = sx * sy > 0 if width == 14 else width > 14
                x_wall_selected = x_wall_longer == (side == "longer")
                points.extend(
                    (
                        (
                            x + sx * radius,
                            y - sy * radius / 3,
                            4 if x_wall_selected else 10,
                        ),
                        (
                            x - sx * radius / 3,
                            y + sy * radius,
                            10 if x_wall_selected else 4,
                        ),
                    )
                )
            picks = native_query(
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
            assert picks["frame"] == "rays" and not picks.get("warnings")
            assert len(picks["hits"]) == len(points)
            for hit, point in zip(picks["hits"], points, strict=True):
                assert hit["point"] == pytest.approx(point, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        for name, value in (("pocket_width", initial_width), ("bit_diameter", 3)):
            native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": "mm"},
            )
        native_query(
            backend,
            "solid.box",
            {
                "length": "pocket_width",
                "width": 14,
                "height": 7,
                "corner": [10, 8, 4],
                "operation": "cut",
                "targets": ["Plate"],
            },
        )
        measured = {body.name: body for body in backend.measure()}
        assert measured["Plate"].volume_mm3 == pytest.approx(
            40 * 30 * 10 - initial_width * 14 * 6
        )
        args = {
            "body": "Plate",
            "diameter": "bit_diameter",
            "style": style,
            "name": "Reliefs",
        }
        if selection == "edges":
            args["edges"] = [[10, 8, 7], [30, 8, 7], [30, 22, 7], [10, 22, 7]]
        else:
            args["faces"] = [[10 + initial_width / 2, 15, 4]]
        if style == "minimal":
            args["gap"] = 0.2
        elif style == "t_bone":
            args["side"] = side
        reply = native_query(backend, "solid.dogbone", args)
        feature = reply["feature"]
        assert type(feature) is int
        assert reply["relieved"] == 4 and reply["skipped"] == [], reply
        assert reply["changed_bodies"] == ["Plate"]
        assert len(reply["relieved_edges"]) == 4
        verify(backend, initial_width, 3)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_width, 3)
        for name, value, width, diameter in (
            ("bit_diameter", 4.5, initial_width, 4.5),
            ("pocket_width", edited_width, edited_width, 4.5),
            ("pocket_width", initial_width, initial_width, 4.5),
            ("bit_diameter", 3, initial_width, 3),
        ):
            reply = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert reply["errors"] == [], reply
            verify(backend, width, diameter)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, width, diameter)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_width, 3)
        # Independently intersect the relieved plate with the entire floor slab.
        # This is destructive verification in the reopened session only.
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
        assert floor.minimum == pytest.approx((0, 0, 0))
        assert floor.maximum == pytest.approx((40, 30, 4))
        assert floor.volume_mm3 == pytest.approx(40 * 30 * 4)


@pytest.mark.parametrize("opening", ["through", "open_groove"])
def test_dogbone_openings_follow_cut_edges(
    opening, native_case, native_session, native_query
):
    """Given: A through-slot or open-ended blind groove and a separate witness.
    When: Apply reliefs and edit bit diameter and cut length.
    Then: Preserve the correct corner count, depth, volume and saved feature.
    """
    output, command = native_case(f"dogbone_{opening}")
    design = output / "model.sc"
    plate = ShapeIR(
        BoxIR(40, 30, 10), position=(20, 15, 0), anchor="bottom", name="Plate"
    )
    witness = ShapeIR(
        BoxIR(2, 2, 2), position=(60, 0, 0), anchor="bottom", name="Sentinel"
    )
    model = ModelIR((plate, witness))
    through = opening == "through"
    initial_length = 20 if through else 21
    depth = 10 if through else 6
    width = 6 if through else 14
    corners = 4 if through else 2
    feature = None

    def verify(backend, length, diameter):
        cut_length = length if through else length - 1
        radius = diameter / 2
        expected = 12000 - cut_length * width * depth
        expected -= corners * (math.pi / 2 - 1) * radius**2 * depth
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
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Reliefs"
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        for key, value in (("cut_length", initial_length), ("bit_diameter", 3)):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": "mm"},
            )
        native_query(
            backend,
            "solid.box",
            {
                "length": "cut_length",
                "width": width,
                "height": 12 if through else 7,
                "corner": [10, 12, -1] if through else [-1, 8, 4],
                "operation": "cut",
                "targets": ["Plate"],
            },
        )
        args = {
            "body": "Plate",
            "diameter": "bit_diameter",
            "style": "normal",
            "name": "Reliefs",
        }
        if through:
            args["faces"] = [[2, 2, 10]]
        else:
            args["edges"] = [[20, 8, 7], [20, 22, 7]]
        reply = native_query(backend, "solid.dogbone", args)
        feature = reply["feature"]
        assert type(feature) is int
        assert reply["relieved"] == corners, reply
        assert reply["changed_bodies"] == ["Plate"]
        assert len(reply["relieved_edges"]) == corners
        if through:
            assert len(reply["skipped"]) == 4
            assert all(item["reason"] == "convex" for item in reply["skipped"])
        else:
            assert reply["skipped"] == []
        verify(backend, initial_length, 3)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_length, 3)
        for key, value, length, diameter in (
            ("bit_diameter", 2, initial_length, 2),
            ("cut_length", initial_length + 4, initial_length + 4, 2),
            ("bit_diameter", 3, initial_length + 4, 3),
            ("cut_length", initial_length, initial_length, 3),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            verify(backend, length, diameter)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, length, diameter)
        if not through:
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


@pytest.mark.parametrize("side", ["longer", "shorter"])
def test_t_bone_shared_definition_and_rotated_occurrences(
    side, native_case, native_session, native_query
):
    """Given: A plate definition and a separate witness.
    When: Author corner reliefs before placing two linked occurrences.
    Then: Shared geometry and local wall selection survive saved edits and poses.
    """
    output, command = native_case(f"t_bone_linked_{side}")
    design = output / "model.sc"
    plate = ShapeIR(
        BoxIR(40, 30, 10), position=(20, 15, 0), anchor="bottom", name="Plate"
    )
    part = ComponentIR("Part", (plate,))
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((witness, part))
    values = {"pocket_width": 20, "bit_diameter": 3}
    component = first = second = feature = body_name = None

    def station(x, y, positive):
        return (100 - y, 10 + x) if positive else (200 + y, 20 - x)

    def verify(backend):
        width, diameter = (values[key] for key in ("pocket_width", "bit_diameter"))
        radius = diameter / 2
        volume = 12000 - width * 14 * 6 - 4 * (math.pi * radius**2 / 2) * 6
        expected = [
            ((49, -1, 0), (51, 1, 2), 8),
            ((70, 10, 0), (100, 50, 10), volume),
            ((200, -20, 0), (230, 20, 10), volume),
        ]
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, vol) in zip(measured, expected, strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(vol, rel=1e-7)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, component}
        assert nodes[0]["bodies"] == ["Sentinel"]
        definition = nodes[component]
        assert definition["parent"] == 0 and definition["bodies"] == [body_name]
        occurrences = {item["id"]: item for item in definition["occurrences"]}
        assert set(occurrences) == {first, second}
        assert {item["id"] for item in nodes[0]["children"]} == set(occurrences)
        for identity, sign, translation in (
            (first, 1, (100, 10, 0)),
            (second, -1, (200, 20, 0)),
        ):
            transform = occurrences[identity]["transform"]
            assert transform[0][:3] == pytest.approx((0, sign, 0), abs=1e-6)
            assert transform[1][:3] == pytest.approx((-sign, 0, 0), abs=1e-6)
            assert transform[2][:3] == pytest.approx((0, 0, 1), abs=1e-6)
            assert transform[3][:3] == pytest.approx(translation, abs=1e-6)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Reliefs"
        )
        x_wall = (width > 14) == (side == "longer")
        local = [(10 + width / 2, 15, 4), (2, 2, 10)]
        for x, y, sx, sy in (
            (10, 8, 1, 1),
            (10 + width, 8, -1, 1),
            (10 + width, 22, -1, -1),
            (10, 22, 1, -1),
        ):
            local.extend(
                (
                    (x + sx * radius, y - sy * radius / 3, 4 if x_wall else 10),
                    (x - sx * radius / 3, y + sy * radius, 10 if x_wall else 4),
                )
            )
        points = [
            (*station(x, y, positive), z)
            for positive in (True, False)
            for x, y, z in local
        ]
        picks = native_query(
            backend,
            "view.pick",
            {
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 20], "dir": [0, 0, -1]} for x, y, _ in points
                ],
            },
        )
        assert picks["frame"] == "rays" and not picks.get("warnings")
        assert len(picks["hits"]) == len(points)
        for hit, point in zip(picks["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(point, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        component, first = definition.component, definition.occurrence
        (body_name,) = definition.bodies
        native_query(backend, "component.activate", {"component": component})
        for key, value in values.items():
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": "mm"},
            )
        native_query(
            backend,
            "solid.box",
            {
                "length": "pocket_width",
                "width": 14,
                "height": 7,
                "corner": [10, 8, 4],
                "operation": "cut",
                "targets": [body_name],
            },
        )
        reply = native_query(
            backend,
            "solid.dogbone",
            {
                "body": body_name,
                "faces": [[20, 15, 4]],
                "diameter": "bit_diameter",
                "style": "t_bone",
                "side": side,
                "name": "Reliefs",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        assert reply["relieved"] == 4 and reply["skipped"] == []
        assert reply["changed_bodies"] == [body_name]
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        native_query(backend, "component.activate", {"component": 0})
        copy = native_query(backend, "occurrence.copy", {"occurrence": first})
        second = copy["occurrence"]
        assert copy["component"] == component and second != first
        for identity, matrix in (
            (first, [[0, -1, 0, 100], [1, 0, 0, 10], [0, 0, 1, 0], [0, 0, 0, 1]]),
            (second, [[0, 1, 0, 200], [-1, 0, 0, 20], [0, 0, 1, 0], [0, 0, 0, 1]]),
        ):
            native_query(
                backend,
                "occurrence.move",
                {
                    "occurrence": identity,
                    "capture": True,
                    "move_grounded": True,
                    "to_matrix": matrix,
                },
            )
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("bit_diameter", 4.5),
            ("pocket_width", 12),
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


@pytest.mark.parametrize("mixed", [False, True])
def test_dogbone_selected_corner_subset(
    mixed, native_case, native_session, native_query
):
    """Given: A blind pocket and a selection of two of its four corners.
    When: Apply reliefs, optionally mixing in ineligible edges, and edit.
    Then: Relieve only the selected corners, report skips and retain the floor.
    """
    output, command = native_case(f"dogbone_subset_{mixed}")
    design = output / "model.sc"
    plate = ShapeIR(
        BoxIR(40, 30, 10), position=(20, 15, 0), anchor="bottom", name="Plate"
    )
    witness = ShapeIR(
        BoxIR(2, 2, 2), position=(60, 0, 0), anchor="bottom", name="Sentinel"
    )
    values = {"pocket_width": 20, "bit_diameter": 3}

    def verify(backend):
        width, diameter = (values[key] for key in ("pocket_width", "bit_diameter"))
        radius = diameter / 2
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Plate", "Sentinel"}
        body = bodies["Plate"]
        assert body.closed
        assert body.minimum == pytest.approx((0, 0, 0))
        assert body.maximum == pytest.approx((40, 30, 10))
        removed = width * 14 * 6 + 2 * (math.pi / 2 - 1) * radius**2 * 6
        assert body.volume_mm3 == pytest.approx(12000 - removed, rel=1e-7)
        sentinel = bodies["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((59, -1, 0))
        assert sentinel.maximum == pytest.approx((61, 1, 2))
        points = []
        for x, y, sx, sy, relieved in (
            (10, 8, 1, 1, False),
            (10 + width, 8, -1, 1, True),
            (10 + width, 22, -1, -1, True),
            (10, 22, 1, -1, False),
        ):
            points.append(
                (
                    x + sx * radius / math.sqrt(2),
                    y - sy * radius / 10,
                    4 if relieved else 10,
                )
            )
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
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "SelectedReliefs"
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((plate, witness)))
        for key, value in values.items():
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": "mm"},
            )
        native_query(
            backend,
            "solid.box",
            {
                "length": "pocket_width",
                "width": 14,
                "height": 7,
                "corner": [10, 8, 4],
                "operation": "cut",
                "targets": ["Plate"],
            },
        )
        edges = [[30, 8, 7], [30, 22, 7]]
        if mixed:
            edges += [[0, 0, 5], [20, 8, 4]]
        reply = native_query(
            backend,
            "solid.dogbone",
            {
                "body": "Plate",
                "edges": edges,
                "diameter": "bit_diameter",
                "along": "Z",
                "name": "SelectedReliefs",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        assert reply["relieved"] == 2, reply
        assert len(reply["relieved_edges"]) == 2
        assert {item["reason"] for item in reply["skipped"]} == (
            {"convex", "not_along_axis"} if mixed else set()
        ), reply
        assert len(reply["skipped"]) == (2 if mixed else 0)
        assert reply["changed_bodies"] == ["Plate"]
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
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
