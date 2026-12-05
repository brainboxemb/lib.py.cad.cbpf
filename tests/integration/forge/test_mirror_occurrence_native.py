"""Mirror owned geometry without reflecting linked occurrence placements."""

import pytest


@pytest.mark.verifies(
    "VER-BMIRROR-OCCURRENCE-PLACEMENT", id="TEST-BMIRROR-OCCURRENCE-PLACEMENT"
)
def test_mirror_inside_independently_placed_occurrences(
    native_case, forge_session, native_query
):
    """Given: One locally reflected offset body and two linked occurrence poses.
    When: Execute the public assembly and inspect native occurrence matrices.
    Then: Both world bounds reflect only local geometry, not placement.
    """
    source = """
from forge import Box, Component, Plane
with Component("Part") as part:
    Box(10, 6, 4, name="Plate").move(x=8).mirror(Plane.YZ)
part.at(x=50, y=20, z=10, rotation=(0, 0, 90))
part.copy().at(x=-50, y=30, z=10, rotation=(0, 0, 0))
"""
    output, command = native_case("mirror_occurrence_placement")
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(
            forge.load_model(source, filename="mirror_occurrence.py")
        )
        (part,) = result.created_components
        (linked,) = result.created_occurrences
        assert linked.component == part.component
        tree = native_query(backend, "component.list", {})
        definition = next(
            item for item in tree["components"] if item["id"] == part.component
        )
        assert definition["bodies"] == ["Plate"]
        occurrences = {
            item["id"]: item["transform"] for item in definition["occurrences"]
        }
        assert set(occurrences) == {part.occurrence, linked.occurrence}
        for identity, matrix in (
            (
                part.occurrence,
                [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [50, 20, 10, 1]],
            ),
            (
                linked.occurrence,
                [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [-50, 30, 10, 1]],
            ),
        ):
            for actual, expected in zip(occurrences[identity], matrix, strict=True):
                assert actual == pytest.approx(expected, abs=1e-9)
        left, right = sorted(forge.measure(), key=lambda body: body.minimum[0])
        assert all(
            body.closed and body.volume_mm3 == pytest.approx(240)
            for body in (left, right)
        )
        assert left.minimum == pytest.approx((-63, 27, 8))
        assert left.maximum == pytest.approx((-53, 33, 12))
        assert right.minimum == pytest.approx((47, 7, 8))
        assert right.maximum == pytest.approx((53, 17, 12))
        forge.save(output / "model.sc")


@pytest.mark.verifies(
    "VER-BMIRROR-DEPENDENT-NATIVE", id="TEST-BMIRROR-DEPENDENT-NATIVE"
)
def test_dependent_mirror_removal_with_appearance(
    native_case, forge_session, native_query
):
    """Given: A nested component with two live bodies and an offset mirrored body.
    When: Apply appearance, remove the source, then reopen and edit thickness.
    Then: The exact mirror and independent body survive with correct geometry.
    """
    source = """
from forge import Box, Component, Parameter, Plane
height = Parameter("height_mm", 4)
with Component("Assembly"):
    with Component("Part"):
        Box(3, 3, 2, name="Other").move(x=20)
        Box(10, 6, height, name="Plate").move(x=8).mirror(
            Plane.YZ
        ).with_appearance("#B80D0A")
"""
    output, command = native_case("dependent_mirror_removal")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="mirror.py"))
        assert set(result.created_bodies) == {"Other", "Plate"}
        commands = [item.to_dict()["command"] for item in backend.last_commands]
        assert commands.index("solid.mirror") < commands.index("solid.remove")
        _verify_dependent_mirror(forge, 4)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_dependent_mirror(fresh, 4)
        edit = native_query(
            backend, "parameters.change", {"name": "height_mm", "expression": 6}
        )
        assert edit["errors"] == []
        _verify_dependent_mirror(fresh, 6)


def _verify_dependent_mirror(forge, height):
    bodies = sorted(forge.measure(), key=lambda body: body.minimum[0])
    mirror, other = bodies
    assert mirror.closed and other.closed
    assert mirror.volume_mm3 == pytest.approx(60 * height)
    assert mirror.minimum == pytest.approx((-13, -3, -height / 2))
    assert mirror.maximum == pytest.approx((-3, 3, height / 2))
    assert other.volume_mm3 == pytest.approx(18)
    assert other.minimum == pytest.approx((18.5, -1.5, -1))
    assert other.maximum == pytest.approx((21.5, 1.5, 1))


@pytest.mark.verifies(
    "VER-OCCURRENCE-EDITABLE-NATIVE", id="TEST-OCCURRENCE-EDITABLE-NATIVE"
)
def test_first_editable_occurrence_placement(native_case, forge_session, native_query):
    """Given: A component and a linked copy at independent identity poses.
    When: Place one using a parameter, save, reopen and edit it.
    Then: Only the editable occurrence moves while both share the definition.
    """
    source = """
from forge import Box, Component, Parameter
spacing = Parameter("spacing_mm", 30)
with Component("Part") as part:
    Box(10, 6, 4)
linked = part.copy()
linked.at(x=spacing, rotation=(0, 0, 90))
"""
    output, command = native_case("editable_occurrence_placement")
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="placement.py"))
        (part,) = result.created_components
        (linked,) = result.created_occurrences
        assert linked.component == part.component
        placement = next(
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "occurrence.move"
        )
        assert placement["matrix"][0][3] == "spacing_mm"
        assert "to_matrix" not in placement
        _verify_editable_occurrence(forge, 30)
        forge.save(output / "model.sc")
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        for value in (45, 30):
            response = native_query(
                backend,
                "parameters.change",
                {"name": "spacing_mm", "expression": value},
            )
            assert response["errors"] == []
            _verify_editable_occurrence(fresh, value)


def _verify_editable_occurrence(forge, spacing):
    left, right = sorted(forge.measure(), key=lambda body: body.minimum[0])
    assert left.minimum == pytest.approx((-5, -3, -2))
    assert left.maximum == pytest.approx((5, 3, 2))
    assert right.minimum == pytest.approx((spacing - 3, -5, -2))
    assert right.maximum == pytest.approx((spacing + 3, 5, 2))
    assert all(
        body.closed and body.volume_mm3 == pytest.approx(240) for body in (left, right)
    )
