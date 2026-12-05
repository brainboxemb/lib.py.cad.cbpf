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


@pytest.mark.verifies(
    "VER-OCCURRENCE-DEFERRED-NATIVE", id="TEST-OCCURRENCE-DEFERRED-NATIVE"
)
def test_interleaved_nested_mirror_copy(native_case, forge_session, native_query):
    """Given: The nested #487 reproduction with an earlier sibling placement.
    When: Build mirrored linked geometry, save, reopen and edit its height.
    Then: Keep both definitions and all three occurrences with exact geometry.
    """
    source = """
from forge import Assembly, Component, Parameter, Plane, Rectangle2D, Sketch

height = Parameter("height_mm", 4)
with Assembly("Display"):
    with Assembly("Mechanical"):
        with Component("First") as first:
            with Sketch("Profile") as profile:
                Rectangle2D(10, 8)
            profile.extrude(3, name="Corner")
        first.at(x=-40)
        with Component("Second") as second:
            with Sketch("Profile") as profile:
                Rectangle2D(12, 6)
            profile.extrude(height, name="Corner").mirror(Plane.YZ)
        second.at(x=40)
        second.copy(name="Linked").at(x=80)
"""
    output, command = native_case("interleaved_nested_mirror_copy")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="interleaved.py"))
        commands = [item.to_dict()["command"] for item in backend.last_commands]
        first_move = commands.index("occurrence.move")
        assert commands.index("occurrence.copy") < first_move
        assert commands.index("solid.mirror") < first_move
        assert (
            max(
                index
                for index, name in enumerate(commands)
                if name == "component.create"
            )
            < first_move
        )
        parts = {item.name: item for item in result.created_components}
        assert set(parts) == {"Display", "Mechanical", "First", "Second"}
        (linked,) = result.created_occurrences
        assert linked.component == parts["Second"].component
        assert len(result.placements) == 3
        _verify_interleaved_owners(backend, native_query, parts, linked)
        _verify_interleaved_geometry(forge, 4)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_interleaved_owners(backend, native_query, parts, linked)
        _verify_interleaved_geometry(fresh, 4)
        for height in (6, 4):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "height_mm", "expression": height},
            )
            assert edit["errors"] == []
            _verify_interleaved_owners(backend, native_query, parts, linked)
            _verify_interleaved_geometry(fresh, height)


def _verify_interleaved_owners(backend, query, parts, linked):
    tree = query(backend, "component.list", {})
    nodes = {entry["id"]: entry for entry in tree["components"]}
    first, second = parts["First"], parts["Second"]
    mechanical = parts["Mechanical"]
    assert nodes[mechanical.component]["bodies"] == []
    assert nodes[parts["Display"].component]["bodies"] == []
    assert nodes[first.component]["bodies"] == list(first.bodies)
    assert nodes[second.component]["bodies"] == list(second.bodies)
    assert len(first.bodies) == len(second.bodies) == 1
    placements = {
        item["id"]: item["transform"][3]
        for item in nodes[mechanical.component]["children"]
    }
    assert set(placements) == {
        first.occurrence,
        second.occurrence,
        linked.occurrence,
    }
    for identity, x in (
        (first.occurrence, -40),
        (second.occurrence, 40),
        (linked.occurrence, 80),
    ):
        assert placements[identity] == pytest.approx((x, 0, 0, 1))


def _verify_interleaved_geometry(forge, height):
    bodies = sorted(forge.measure(), key=lambda item: item.minimum[0])
    assert len(bodies) == 3
    for body, minimum, maximum, volume in zip(
        bodies,
        [(-45, -4, 0), (34, -3, 0), (74, -3, 0)],
        [(-35, 4, 3), (46, 3, height), (86, 3, height)],
        [240, 72 * height, 72 * height],
        strict=True,
    ):
        assert body.closed
        assert body.minimum == pytest.approx(minimum)
        assert body.maximum == pytest.approx(maximum)
        assert body.volume_mm3 == pytest.approx(volume)


@pytest.mark.verifies(
    "VER-OCCURRENCE-COPY-INHERITED-NATIVE",
    id="TEST-OCCURRENCE-COPY-INHERITED-NATIVE",
)
def test_untouched_linked_copy_keeps_earlier_pose(
    native_case, forge_session, native_query
):
    """Given: A placed/rotated mirrored part and a linked copy of its copy.
    When: Move the two earlier occurrences after their respective copy points.
    Then: Materialize the untouched copy's inherited pose and preserve all others.
    """
    source = """
from forge import Box, Component, Plane

with Component("Part") as part:
    Box(10, 6, 4, name="Plate").move(x=8).mirror(Plane.YZ)
part.at(x=10, rotation=(0, 0, 90))
first = part.copy(name="First")
part.at(x=40)
second = first.copy(name="Second")
first.move(y=20)
"""
    output, command = native_case("untouched_linked_copy_pose")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="copy_pose.py"))
        (part,) = result.created_components
        first, second = result.created_occurrences
        assert first.component == second.component == part.component
        assert first.source == part.occurrence
        assert second.source == first.occurrence
        assert len(result.placements) == 3
        commands = [item.to_dict()["command"] for item in backend.last_commands]
        assert commands.count("occurrence.move") == 4
        assert commands.count("occurrence.copy") == 2
        first_move = commands.index("occurrence.move")
        assert "occurrence.copy" not in commands[first_move:]
        _verify_copy_pose(forge, backend, native_query, part, first, second)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_copy_pose(fresh, backend, native_query, part, first, second)


def _verify_copy_pose(forge, backend, query, part, first, second):
    tree = query(backend, "component.list", {})
    definition = next(
        item for item in tree["components"] if item["id"] == part.component
    )
    assert definition["bodies"] == list(part.bodies)
    actual = {item["id"]: item["transform"] for item in definition["occurrences"]}
    assert set(actual) == {part.occurrence, first.occurrence, second.occurrence}
    for identity, x, y in (
        (part.occurrence, 40, 0),
        (first.occurrence, 10, 20),
        (second.occurrence, 10, 0),
    ):
        expected = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [x, y, 0, 1]]
        for column, wanted in zip(actual[identity], expected, strict=True):
            assert column == pytest.approx(wanted)
    bodies = sorted(forge.measure(), key=lambda item: item.minimum)
    assert len(bodies) == 3
    for body, minimum, maximum in zip(
        bodies,
        [(7, -13, -2), (7, 7, -2), (37, -13, -2)],
        [(13, -3, 2), (13, 17, 2), (43, -3, 2)],
        strict=True,
    ):
        assert body.closed and body.volume_mm3 == pytest.approx(240)
        assert body.minimum == pytest.approx(minimum)
        assert body.maximum == pytest.approx(maximum)


@pytest.mark.verifies("VER-OCCURRENCE-COPY-ORDER", id="TEST-OCCURRENCE-COPY-ORDER")
@pytest.mark.parametrize("order", ["before-definition", "before-copy", "after-copy"])
def test_unrelated_copy_order_preserves_mirrored_definition(
    order, native_case, forge_session, native_query
):
    """Given: An unrelated linked copy before/after mirrored definition creation.
    When: Build both definitions and linked copies before native placement.
    Then: Keep exact owners and four independent physical occurrences.
    """
    source = f"""
from forge import Assembly, Box, Component, Plane

with Assembly("Display"):
    with Component("First") as first:
        Box(10, 6, 4, name="Plain")
    if {order!r} == "before-definition":
        earlier = first.copy(name="Earlier")
    with Component("Second") as second:
        Box(10, 6, 4, name="Mirror").move(x=8).mirror(Plane.YZ)
    if {order!r} == "before-copy":
        earlier = first.copy(name="Earlier")
    later = second.copy(name="Later")
    if {order!r} == "after-copy":
        earlier = first.copy(name="Earlier")
    first.at(x=-60)
    earlier.at(x=-30)
    second.at(x=40)
    later.at(x=80)
"""
    output, command = native_case(f"unrelated_copy_{order}")
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="copy_order.py"))
        parts = {item.name: item for item in result.created_components}
        assert len(result.created_occurrences) == 2
        commands = [item.to_dict()["command"] for item in backend.last_commands]
        first_copy = commands.index("occurrence.copy")
        first_move = commands.index("occurrence.move")
        assert "component.create" not in commands[first_copy:]
        assert "solid.mirror" not in commands[first_copy:]
        assert "occurrence.copy" not in commands[first_move:]
        tree = native_query(backend, "component.list", {})
        nodes = {item["id"]: item for item in tree["components"]}
        assert nodes[parts["Display"].component]["bodies"] == []
        for name in ("First", "Second"):
            part = parts[name]
            assert nodes[part.component]["bodies"] == list(part.bodies)
            assert len(nodes[part.component]["occurrences"]) == 2
        bodies = sorted(forge.measure(), key=lambda item: item.minimum)
        assert len(bodies) == 4
        for body, x in zip(bodies, (-65, -35, 27, 67), strict=True):
            assert body.closed and body.volume_mm3 == pytest.approx(240)
            assert body.minimum == pytest.approx((x, -3, -2))
            assert body.maximum == pytest.approx((x + 10, 3, 2))
