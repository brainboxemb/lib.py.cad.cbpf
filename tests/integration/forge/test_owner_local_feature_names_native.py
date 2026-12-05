"""Independent component-local sketch and operation labels (#435)."""

import math

import pytest


@pytest.mark.verifies("VER-EXTRUDE-OWNER-LABEL", id="TEST-EXTRUDE-OWNER-LABEL")
def test_owner_local_feature_names(native_case, forge_session, native_query):
    """Given: Two component definitions reuse local labels and one is copied.
    When: Build, reopen and edit their shared height parameter.
    Then: Native names are unique but geometry and linked ownership survive.
    """
    source = """
from forge import Component, Parameter, Rectangle2D, Sketch
height = Parameter("height_mm", 5)
with Component("First") as first:
    with Sketch("Profile") as profile:
        Rectangle2D(10, 10)
    profile.extrude(height, name="A").fillet(1, name="Round")
with Component("Second") as second:
    with Sketch("Profile") as profile:
        Rectangle2D(10, 10)
    profile.extrude(height, name="B").fillet(1, name="Round")
second.at(x=20)
first.copy().at(x=40)
"""
    output, command = native_case("owner_local_feature_names")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="owner_names.py")
        result = forge.execute(model)
        assert len(result.created_components) == 2
        (linked,) = result.created_occurrences
        first = next(c for c in result.created_components if c.name == "First")
        assert linked.component == first.component
        assert len(set(result.created_sketches)) == 2
        commands = [item.to_dict() for item in backend.last_commands]
        for kind, original in (("sketch.create", "Profile"), ("solid.fillet", "Round")):
            labels = [
                item["params"]["name"]
                for item in commands
                if item["command"] == kind
            ]
            assert labels == [original, f"{original} (2)"]
        _verify_owner_geometry(forge, 5)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_owner_geometry(fresh, 5)
        edit = native_query(
            backend, "parameters.change", {"name": "height_mm", "expression": 7}
        )
        assert edit["errors"] == []
        _verify_owner_geometry(fresh, 7)


def _verify_owner_geometry(forge, height):
    bodies = sorted(forge.measure(), key=lambda body: body.minimum[0])
    assert len(bodies) == 3
    for body, x in zip(bodies, (0, 20, 40), strict=True):
        assert body.closed
        assert body.minimum == pytest.approx((x - 5, -5, 0))
        assert body.maximum == pytest.approx((x + 5, 5, height))
        assert body.volume_mm3 == pytest.approx((96 + math.pi) * height)
