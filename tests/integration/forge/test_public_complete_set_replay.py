"""Use ordinary public pattern composition with the complete-set candidate."""

import pytest

from cbpf.ir.shape import BodyPatternIR, ShapeIR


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
        assert isinstance(root, ShapeIR)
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
