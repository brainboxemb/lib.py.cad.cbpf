"""Use ordinary public pattern composition with the complete-set candidate."""

import math

import pytest

from cbpf.ir.shape import BodyPatternIR, Shape3DIR


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-PUBLIC", id="TEST-SOLPAT-COMPLETE-SET-PUBLIC"
)
def test_public_complete_set_pattern(native_case, forge_session, native_query):
    """Given: A public body pattern with both counts initially one.
    When: Repeat the whole set around Z and edit saved counts.
    Then: All physical centers and the exact producer feature are preserved.
    """
    output, command = native_case("public_complete_set_pattern")
    design = output / "model.sc"
    source = """
from cbpf import Box, Parameter

side_mm = 6
nx = Parameter("nx_count", 1)
ny = Parameter("ny_count", 1)
seed = Box(side_mm, side_mm, side_mm, name="Seed").move(x=20, y=5, z=3)
group = seed.rectangular_pattern(count=(nx, ny), spacing=(10, 10))
model = group.circular_pattern(count=2, angle=360)
"""
    values = {"nx_count": 1, "ny_count": 1, "side_mm": 6}

    def verify(backend):
        nx, ny, size = (values[key] for key in ("nx_count", "ny_count", "side_mm"))
        bodies = backend.measure()
        assert len(bodies) == 2 * nx * ny
        assert all(body.closed for body in bodies)
        assert all(
            body.volume_mm3 == pytest.approx(size**3, abs=1e-5) for body in bodies
        )
        centers = {
            tuple(
                round((lo + hi) / 2, 5)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            for body in bodies
        }
        original = {(20 + 10 * i, 5 + 10 * j, 3) for i in range(nx) for j in range(ny)}
        assert centers == original | {(-x, -y, z) for x, y, z in original}

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="complete_set.py")
        (root,) = model.objects
        assert isinstance(root, Shape3DIR)
        assert isinstance(root.geometry, BodyPatternIR)
        assert isinstance(root.geometry.source.geometry, BodyPatternIR)
        assert not root.geometry.has_feature_source
        authored = model.to_dict()
        result = forge.execute(model)
        assert model.to_dict() == authored
        assert len(result.created_bodies) == 2
        first_id = result.created_features[-2]
        first_name = native_query(backend, "timeline.inspect", {"feature": first_id})[
            "name"
        ]
        commands = [item.to_dict() for item in backend.last_commands]
        (repeat,) = [
            row for row in commands if row["command"] == "solid.pattern.circular"
        ]
        assert repeat["params"]["features"] == [first_name]
        assert "bodies" not in repeat["params"]
        verify(backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("nx_count", 3),
            ("ny_count", 2),
            ("side_mm", 7),
            ("nx_count", 1),
            ("ny_count", 1),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            forge.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-PUBLIC", id="TEST-SOLPAT-COMPLETE-SET-PUBLIC-OUTER"
)
def test_public_complete_set_symbolic_outer(native_case, forge_session, native_query):
    """Given: Ordinary public composition with both outer quantities symbolic.
    When: Change the saved source count, outer count and signed angle.
    Then: All physical centers and the exact producer remain correct.
    """
    output, command = native_case("public_complete_set_symbolic_outer")
    design = output / "model.sc"
    source = """
from cbpf import Box, Parameter

nx = Parameter("nx_count", 1)
copies = Parameter("outer_count", 3)
sweep = Parameter("sweep_deg", 180)
seed = Box(6, 6, 6, name="Seed").move(x=60, y=5, z=3)
grid = seed.rectangular_pattern(count=(nx, 2), spacing=(14, 16))
model = grid.circular_pattern(count=copies, angle=sweep)
"""
    values = {"nx_count": 1, "outer_count": 3, "sweep_deg": 180}

    def verify(backend):
        nx, count, angle = (
            values[key] for key in ("nx_count", "outer_count", "sweep_deg")
        )
        delta = math.radians(angle / (count if abs(angle) == 360 else count - 1))
        expected = set()
        for step in range(count):
            cos, sin = math.cos(step * delta), math.sin(step * delta)
            for i in range(nx):
                for j in range(2):
                    x, y = 60 + 14 * i, 5 + 16 * j
                    expected.add(
                        (round(x * cos - y * sin, 5), round(x * sin + y * cos, 5), 3)
                    )
        measured = backend.measure()
        assert len(measured) == 2 * nx * count
        assert all(
            body.closed and body.volume_mm3 == pytest.approx(216) for body in measured
        )
        actual = {
            tuple(
                round((lo + hi) / 2, 5)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            for body in measured
        }
        assert actual == expected

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="complete_set_outer.py")
        (root,) = model.objects
        assert isinstance(root, Shape3DIR)
        assert isinstance(root.geometry, BodyPatternIR)
        assert not root.geometry.has_feature_source
        authored = model.to_dict()
        result = forge.execute(model)
        assert model.to_dict() == authored
        first_id = result.created_features[-2]
        first_name = native_query(backend, "timeline.inspect", {"feature": first_id})[
            "name"
        ]
        (repeat,) = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.pattern.circular"
        ]
        assert repeat["features"] == [first_name]
        assert "bodies" not in repeat
        assert repeat["count"] == "outer_count" and repeat["angle"] == "sweep_deg"
        verify(backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("outer_count", 4),
            ("sweep_deg", 360),
            ("nx_count", 2),
            ("sweep_deg", -180),
            ("outer_count", 2),
            ("nx_count", 1),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            forge.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
