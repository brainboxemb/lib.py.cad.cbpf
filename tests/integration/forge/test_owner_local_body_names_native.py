"""Owner-local authored body labels use actual SolidCraft body identities."""

import math

import pytest


@pytest.mark.parametrize("kind", ["extrude", "copy", "mirror", "rename"])
def test_owner_local_body_names(native_case, forge_session, native_query, kind):
    """Given: Two distinct component definitions reuse authored body labels.
    When: Create, copy, mirror or rename bodies, modify and reopen the model.
    Then: Actual native identities preserve owners, geometry and editable height.
    """
    operation = {
        "extrude": 'profile.extrude(height, name="Corner")',
        "copy": 'profile.extrude(height, name="Stock").copy(name="Corner").move(y=20)',
        "mirror": 'profile.extrude(height, name="Corner").mirror(Plane.YZ)',
        "rename": 'profile.extrude(height).rename("Corner")',
    }[kind]
    # A body copy retains the source. Keep the two independent bodies apart.
    source = f"""
from forge import Component, Parameter, Rectangle2D, Sketch, Plane, Edges
height = Parameter("height_mm", 5)
with Component("First") as first:
    with Sketch("Profile") as profile:
        Rectangle2D(10, 10)
    profile.extrude(height, name="Corner")
with Component("Second") as second:
    with Sketch("Profile") as profile:
        Rectangle2D(12, 8)
    body = {operation}
    body.fillet(1, edges=Edges.VERTICAL)
second.at(x=30)
first.copy().at(x=60)
"""
    output, command = native_case(f"owner_local_body_names_{kind}")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="owner_body_names.py")
        result = forge.execute(model)
        first = next(c for c in result.created_components if c.name == "First")
        second = next(c for c in result.created_components if c.name == "Second")
        assert first.bodies == ("Corner",)
        assert not set(first.bodies).intersection(second.bodies)
        (linked,) = result.created_occurrences
        assert linked.component == first.component
        _verify_owners(backend, native_query, first, second)
        before = sorted(body.volume_mm3 for body in forge.measure())
        assert len(before) == (4 if kind == "copy" else 3)
        expected = [500, 500, (96 - 4 + math.pi) * 5]
        if kind == "copy":
            expected.append(480)
        assert before == pytest.approx(sorted(expected))
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_owners(backend, native_query, first, second)
        assert sorted(body.volume_mm3 for body in fresh.measure()) == pytest.approx(
            before
        )
        edit = native_query(
            backend, "parameters.change", {"name": "height_mm", "expression": 7}
        )
        assert edit["errors"] == []
        assert sorted(body.volume_mm3 for body in fresh.measure()) == pytest.approx(
            [volume * 7 / 5 for volume in before]
        )


def _verify_owners(backend, native_query, first, second):
    tree = native_query(backend, "component.list", {})
    by_id = {entry["id"]: entry for entry in tree["components"]}
    for component in (first, second):
        assert set(by_id[component.component]["bodies"]) == set(component.bodies)
