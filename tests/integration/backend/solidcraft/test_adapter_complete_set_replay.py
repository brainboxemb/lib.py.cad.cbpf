"""Execute the first complete-set operand through the neutral adapter."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR


@pytest.mark.parametrize("initial", [(2, 2), (1, 1)])
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-EDIT", id="TEST-SOLPAT-COMPLETE-SET-EDIT"
)
def test_adapter_complete_set_count_replay(
    initial, native_case, native_session, native_query
):
    """Given: A rectangular body set and an unrelated sentinel.
    When: Repeat the entire rectangular feature by 180 degrees and edit both counts.
    Then: Every current member is copied at its exact station through saved reopening.
    """
    output, command = native_case(
        f"adapter_complete_set_replay_{initial[0]}_{initial[1]}"
    )
    design = output / "model.sc"
    side = ParameterIR("side_mm", LiteralIR(6), "mm")
    seed = Shape3DIR(BoxIR(side, side, side), position=(20, 5, 3), name="Seed")
    sentinel = Shape3DIR(BoxIR(4, 4, 4), position=(0, 100, 2), name="Sentinel")
    initial_values = {
        "nx_count": initial[0],
        "ny_count": initial[1],
        "pitch_x_mm": 10,
        "pitch_y_mm": 10,
        "side_mm": 6,
    }
    values = initial_values.copy()
    feature_ids = {}

    def verify(backend):
        nx, ny = values["nx_count"], values["ny_count"]
        dx, dy = values["pitch_x_mm"], values["pitch_y_mm"]
        size = values["side_mm"]
        original_centers = [
            (20 + i * dx, 5 + j * dy, 3) for i in range(nx) for j in range(ny)
        ]
        expected = sorted(
            original_centers + [(-x, -y, z) for x, y, z in original_centers]
        )
        bodies = backend.measure()
        assert len(bodies) == 1 + 2 * nx * ny
        by_name = {body.name: body for body in bodies}
        assert len(by_name) == len(bodies)
        fixed = by_name.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(64, abs=1e-5)
        assert fixed.minimum == pytest.approx((-2, 98, 0), abs=1e-5)
        assert fixed.maximum == pytest.approx((2, 102, 4), abs=1e-5)
        original = by_name["Seed"]
        assert original.minimum == pytest.approx(
            (20 - size / 2, 5 - size / 2, 3 - size / 2), abs=1e-5
        )
        actual = []
        for body in by_name.values():
            assert body.closed and body.volume_mm3 == pytest.approx(size**3, abs=1e-5)
            center = tuple(
                (lo + hi) / 2 for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            for lo, hi, c in zip(body.minimum, body.maximum, center, strict=True):
                assert lo == pytest.approx(c - size / 2, abs=1e-5)
                assert hi == pytest.approx(c + size / 2, abs=1e-5)
            actual.append(center)
        assert len(set(tuple(round(x, 6) for x in c) for c in actual)) == len(expected)
        for actual_center, expected_center in zip(
            sorted(actual, key=lambda p: tuple(round(x, 6) for x in p)),
            expected,
            strict=True,
        ):
            assert actual_center == pytest.approx(expected_center, abs=1e-5)
        assert sum(body.volume_mm3 for body in bodies) == pytest.approx(
            64 + 2 * nx * ny * size**3, abs=1e-4
        )
        # Generated member names are not persistent selectors; #1026 retains
        # the separate failing name-stability witness. Check the producer instead.
        for name, identity in feature_ids.items():
            assert (
                native_query(backend, "timeline.inspect", {"feature": identity})["name"]
                == name
            )

    with native_session(output, command, role="build") as backend:
        nx = ParameterIR("nx_count", LiteralIR(initial[0]), "")
        ny = ParameterIR("ny_count", LiteralIR(initial[1]), "")
        dx = ParameterIR("pitch_x_mm", LiteralIR(10), "mm")
        dy = ParameterIR("pitch_y_mm", LiteralIR(10), "mm")
        first = Shape3DIR(
            BodyPatternIR(
                seed,
                "rectangular",
                (nx, ny),
                (dx, dy),
                (1, 0, 0),
                direction2=(0, 1, 0),
                alignment=("start", "start"),
                reversed=(False, False),
            )
        )
        root = Shape3DIR(BodyPatternIR(first, "circular", (2,), (), (0, 0, 1)))
        model = ModelIR((sentinel, root))
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {body.name for body in backend.measure()}
        first_id, second_id = result.created_features[-2:]
        assert first_id != second_id
        for identity in (first_id, second_id):
            name = native_query(backend, "timeline.inspect", {"feature": identity})[
                "name"
            ]
            assert isinstance(name, str) and name
            feature_ids[name] = identity
        assert len(feature_ids) == 2
        commands = [item.to_dict() for item in backend.last_commands]
        (rectangular,) = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        (circular,) = [
            row for row in commands if row["command"] == "solid.pattern.circular"
        ]
        assert rectangular["params"]["bodies"] == ["Seed"]
        assert circular["params"]["features"] == [next(iter(feature_ids))]
        assert "bodies" not in circular["params"]
        assert not any(row["command"] == "solid.combine" for row in commands)
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("nx_count", 3),
            ("ny_count", 2),
            ("nx_count", 1),
            ("ny_count", 1),
            ("nx_count", 2),
            ("ny_count", 2),
            ("pitch_x_mm", 12),
            ("pitch_y_mm", 14),
            ("side_mm", 7),
            ("nx_count", 3),
            ("ny_count", 3),
            ("nx_count", initial[0]),
            ("ny_count", initial[1]),
            ("pitch_x_mm", 10),
            ("pitch_y_mm", 10),
            ("side_mm", 6),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-EDIT", id="TEST-SOLPAT-COMPLETE-SET-INDEPENDENT-EDIT"
)
def test_independent_complete_set_replays(native_case, native_session, native_query):
    """Given: Two independent body sets with equal seed dimensions.
    When: Repeat both producers and edit only one source count at a time.
    Then: Preserve the other set and bind each exact observed producer.
    """
    output, command = native_case("independent_complete_set_replays")
    design = output / "model.sc"

    def root(name, z, count):
        seed = Shape3DIR(BoxIR(6, 6, 6), position=(20, 5, z), name=name)
        grid = Shape3DIR(
            BodyPatternIR(
                seed,
                "rectangular",
                (count, 2),
                (10, 10),
                (1, 0, 0),
                direction2=(0, 1, 0),
                alignment=("start", "start"),
                reversed=(False, False),
            )
        )
        return Shape3DIR(BodyPatternIR(grid, "circular", (2,), (), (0, 0, 1)))

    counts = {"a_count": 2, "b_count": 1}
    model = ModelIR(
        (
            root("SeedA", 3, ParameterIR("a_count", LiteralIR(2), "")),
            root("SeedB", 30, ParameterIR("b_count", LiteralIR(1), "")),
        )
    )
    producer_names = ()

    def verify(backend):
        expected = set()
        for key, z in (("a_count", 3), ("b_count", 30)):
            original = {
                (20 + 10 * i, 5 + 10 * j, z)
                for i in range(counts[key])
                for j in range(2)
            }
            expected.update(original | {(-x, -y, z) for x, y, z in original})
        bodies = backend.measure()
        assert len(bodies) == len(expected)
        actual = set()
        for body in bodies:
            assert body.closed and body.volume_mm3 == pytest.approx(216, abs=1e-5)
            center = tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            for lo, hi, c in zip(body.minimum, body.maximum, center, strict=True):
                assert lo == pytest.approx(c - 3, abs=1e-5)
                assert hi == pytest.approx(c + 3, abs=1e-5)
            actual.add(center)
        assert actual == expected
        for name in producer_names:
            assert (
                native_query(backend, "timeline.inspect", {"feature": name})["name"]
                == name
            )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {body.name for body in backend.measure()}
        commands = [item.to_dict() for item in backend.last_commands]
        repeats = [
            row["params"]
            for row in commands
            if row["command"] == "solid.pattern.circular"
        ]
        assert len(repeats) == 2
        assert all(len(row["features"]) == 1 and "bodies" not in row for row in repeats)
        producer_names = tuple(row["features"][0] for row in repeats)
        assert len(set(producer_names)) == 2
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("a_count", 3),
            ("b_count", 4),
            ("a_count", 1),
            ("b_count", 1),
            ("a_count", 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            counts[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("vertical", [False, True])
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-EDIT", id="TEST-SOLPAT-COMPLETE-SET-ORIENTATION"
)
def test_complete_set_replays_asymmetric_cut_seed(
    vertical, native_case, native_session, native_query
):
    """Given: A body with an off-center through hole, patterned as separate bodies.
    When: Repeat the entire grid by a half turn and edit the saved count and pitch.
    Then: Every copy retains the measured rotated hole offset and exact volume.
    """
    output, command = native_case(f"complete_set_asymmetric_cut_seed_{vertical}")
    design = output / "model.sc"
    count = ParameterIR("nx_count", LiteralIR(1), "")
    pitch = ParameterIR("pitch_x_mm", LiteralIR(16), "mm")
    diameter = ParameterIR("hole_mm", LiteralIR(2), "mm")
    origin = (60, 15, 30) if vertical else (20, 5, 3)
    plate = Shape3DIR(BoxIR(10, 6, 4), position=origin, name="Seed")
    tool = Shape3DIR(
        CylinderIR(diameter, 12), position=(origin[0] + 3, origin[1] + 1, origin[2])
    )
    seed = Shape3DIR(BooleanIR(plate, tool, "cut"))
    grid = Shape3DIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (count, 2),
            (pitch, 12),
            (1, 0, 0),
            direction2=(0, 0, 1) if vertical else (0, 1, 0),
            alignment=("start", "end") if vertical else ("start", "start"),
            reversed=(True, False) if vertical else (False, False),
        )
    )
    root = Shape3DIR(BodyPatternIR(grid, "circular", (2,), (), (0, 0, 1)))
    model = ModelIR((root,))
    values = {"nx_count": 1, "pitch_x_mm": 16, "hole_mm": 2}

    def verify(backend):
        expected = {}
        for i in range(values["nx_count"]):
            for j in range(2):
                if vertical:
                    x, y, z = 60 - i * values["pitch_x_mm"], 15, 30 - j * 12
                else:
                    x, y, z = 20 + i * values["pitch_x_mm"], 5 + j * 12, 3
                expected[(x, y, z)] = (x + 3, y + 1)
                expected[(-x, -y, z)] = (-x - 3, -y - 1)
        radius = values["hole_mm"] / 2
        bodies = backend.measure()
        assert len(bodies) == len(expected)
        observed = set()
        for body in bodies:
            assert body.closed
            assert body.volume_mm3 == pytest.approx(
                240 - 4 * math.pi * radius**2, abs=1e-5
            )
            center = tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            assert center in expected and center not in observed
            observed.add(center)
            x, y, z = center
            assert body.minimum == pytest.approx((x - 5, y - 3, z - 2))
            assert body.maximum == pytest.approx((x + 5, y + 3, z + 2))
            faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
            bores = {
                tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
                for face in faces
                if face.get("cylinder")
                and face["cylinder"]["radius"] == pytest.approx(radius)
            }
            assert bores == {expected[center]}
        assert observed == expected.keys()

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        feature = result.created_features[-2]
        name = native_query(backend, "timeline.inspect", {"feature": feature})["name"]
        commands = [item.to_dict() for item in backend.last_commands]
        (repeat,) = [
            row["params"]
            for row in commands
            if row["command"] == "solid.pattern.circular"
        ]
        assert repeat["features"] == [name] and "bodies" not in repeat
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("nx_count", 3),
            ("pitch_x_mm", 18),
            ("hole_mm", 3),
            ("nx_count", 1),
            ("pitch_x_mm", 16),
            ("hole_mm", 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == name
            )


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-EDIT", id="TEST-SOLPAT-COMPLETE-SET-GROUPS"
)
def test_root_complete_set_preserves_completed_groups(
    native_case, native_session, native_query
):
    """Given: A root set between separate root and component execution groups.
    When: Repeat the set and edit the saved count across those group boundaries.
    Then: The complete inventory and component membership remain exact.
    """
    output, command = native_case("complete_set_completed_groups")
    design = output / "model.sc"
    count = ParameterIR("nx_count", LiteralIR(1), "")
    seed = Shape3DIR(BoxIR(6, 6, 6), position=(20, 5, 3), name="Seed")
    grid = Shape3DIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (count, 2),
            (10, 10),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    root = Shape3DIR(BodyPatternIR(grid, "circular", (2,), (), (0, 0, 1)))
    before = Shape3DIR(BoxIR(4, 4, 4), position=(0, 80, 2), name="RootBefore")
    after = Shape3DIR(BoxIR(4, 4, 4), position=(0, -80, 2), name="RootAfter")
    first = ComponentIR(
        "First",
        (Shape3DIR(BoxIR(4, 4, 4), position=(0, 100, 2), name="LocalBefore"),),
    )
    second = ComponentIR(
        "Second",
        (Shape3DIR(BoxIR(4, 4, 4), position=(0, -100, 2), name="LocalAfter"),),
    )
    model = ModelIR((before, first, root, second, after))
    component_members = {}
    producer = None

    def verify(backend, nx):
        measured = {body.name: body for body in backend.measure()}
        for name, y in (
            ("RootBefore", 80),
            ("RootAfter", -80),
            ("LocalBefore", 100),
            ("LocalAfter", -100),
        ):
            body = measured.pop(name)
            assert body.closed and body.volume_mm3 == pytest.approx(64)
            assert body.minimum == pytest.approx((-2, y - 2, 0))
            assert body.maximum == pytest.approx((2, y + 2, 4))
        originals = {(20 + 10 * i, 5 + 10 * j, 3) for i in range(nx) for j in range(2)}
        expected = originals | {(-x, -y, z) for x, y, z in originals}
        actual = set()
        for body in measured.values():
            assert body.closed and body.volume_mm3 == pytest.approx(216)
            center = tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            assert center not in actual
            actual.add(center)
            assert body.minimum == pytest.approx(tuple(v - 3 for v in center))
            assert body.maximum == pytest.approx(tuple(v + 3 for v in center))
        assert actual == expected
        tree = native_query(backend, "component.list", {})
        by_id = {entry["id"]: entry for entry in tree["components"]}
        for identity, names in component_members.items():
            assert set(by_id[identity]["bodies"]) == names
        assert set(by_id[0]["bodies"]) == {*measured, "RootBefore", "RootAfter"}
        assert (
            native_query(backend, "timeline.inspect", {"feature": producer})["name"]
            == producer
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {body.name for body in backend.measure()}
        component_members = {
            item.component: set(item.bodies) for item in result.created_components
        }
        assert len(component_members) == 2
        (repeat,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.pattern.circular"
        ]
        (producer,) = repeat["features"]
        assert "bodies" not in repeat
        verify(backend, 1)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 1)
        for nx in (3, 1, 2):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "nx_count", "expression": nx},
            )
            assert edit["errors"] == [], edit
            verify(backend, nx)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, nx)


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-EDIT", id="TEST-SOLPAT-COMPLETE-SET-OUTER-EDIT"
)
def test_complete_set_replays_symbolic_outer_quantities(
    native_case, native_session, native_query
):
    """Given: A two-axis set and symbolic outer count and signed angle.
    When: Edit all quantities and reopen after each change.
    Then: Every current member follows its independently calculated station.
    """
    output, command = native_case("complete_set_symbolic_outer")
    design = output / "model.sc"
    values = {
        "nx_count": 2,
        "ny_count": 2,
        "pitch_x_mm": 14,
        "pitch_y_mm": 16,
        "side_mm": 6,
        "outer_count": 3,
        "sweep_deg": 360,
    }
    parameters = {
        key: ParameterIR(
            key,
            LiteralIR(value),
            "" if key.endswith("_count") else "deg" if key.endswith("_deg") else "mm",
        )
        for key, value in values.items()
    }
    side = parameters["side_mm"]
    seed = Shape3DIR(BoxIR(side, side, side), position=(120, 5, 3), name="Seed")
    sentinel = Shape3DIR(BoxIR(4, 4, 4), position=(0, 250, 2), name="Sentinel")
    grid = Shape3DIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (parameters["nx_count"], parameters["ny_count"]),
            (parameters["pitch_x_mm"], parameters["pitch_y_mm"]),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    root = Shape3DIR(
        BodyPatternIR(
            grid,
            "circular",
            (parameters["outer_count"],),
            (),
            (0, 0, 1),
            angle=parameters["sweep_deg"],
        )
    )
    model = ModelIR((sentinel, root))
    feature_ids = {}

    def verify(backend):
        nx, ny = values["nx_count"], values["ny_count"]
        dx, dy, size = (values[key] for key in ("pitch_x_mm", "pitch_y_mm", "side_mm"))
        count, angle = values["outer_count"], values["sweep_deg"]
        delta = math.radians(angle / (count if abs(angle) == 360 else count - 1))
        expected = {}
        for step in range(count):
            theta = step * delta
            cos, sin = math.cos(theta), math.sin(theta)
            half = size / 2 * (abs(cos) + abs(sin))
            for i in range(nx):
                for j in range(ny):
                    x, y = 120 + i * dx, 5 + j * dy
                    center = (x * cos - y * sin, x * sin + y * cos, 3)
                    station = tuple(round(v, 5) for v in center)
                    assert station not in expected
                    expected[station] = (center, (half, half, size / 2))
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured) == nx * ny * count + 1
        fixed = bodies.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(64)
        assert fixed.minimum == pytest.approx((-2, 248, 0))
        assert fixed.maximum == pytest.approx((2, 252, 4))
        assert bodies["Seed"].minimum == pytest.approx(
            (120 - size / 2, 5 - size / 2, 3 - size / 2)
        )
        for body in bodies.values():
            assert body.closed and body.volume_mm3 == pytest.approx(size**3)
            center = tuple(
                (lo + hi) / 2 for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            station = tuple(round(v, 5) for v in center)
            assert station in expected, (station, values)
            target, half = expected.pop(station)
            assert center == pytest.approx(target, abs=1e-5)
            assert body.minimum == pytest.approx(
                tuple(c - h for c, h in zip(target, half, strict=True)), abs=1e-5
            )
            assert body.maximum == pytest.approx(
                tuple(c + h for c, h in zip(target, half, strict=True)), abs=1e-5
            )
        assert not expected
        for name, identity in feature_ids.items():
            assert (
                native_query(backend, "timeline.inspect", {"feature": identity})["name"]
                == name
            )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {body.name for body in backend.measure()}
        first_id, second_id = result.created_features[-2:]
        assert first_id != second_id
        for identity in (first_id, second_id):
            name = native_query(backend, "timeline.inspect", {"feature": identity})[
                "name"
            ]
            feature_ids[name] = identity
        assert len(feature_ids) == 2
        (repeat,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.pattern.circular"
        ]
        assert repeat["features"] == [next(iter(feature_ids))]
        assert "bodies" not in repeat
        assert repeat["count"] == "outer_count" and repeat["angle"] == "sweep_deg"
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("outer_count", 4),
            ("sweep_deg", 180),
            ("nx_count", 3),
            ("ny_count", 3),
            ("sweep_deg", 90),
            ("outer_count", 2),
            ("nx_count", 1),
            ("ny_count", 1),
            ("pitch_x_mm", 18),
            ("pitch_y_mm", 20),
            ("side_mm", 7),
            ("nx_count", 2),
            ("ny_count", 2),
            ("outer_count", 3),
            ("sweep_deg", 360),
            ("sweep_deg", -180),
            ("sweep_deg", -360),
            ("sweep_deg", 360),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
