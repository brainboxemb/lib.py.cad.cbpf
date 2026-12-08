"""Public S127 opt-in, with no explicit suppression statement."""

import math

import pytest

from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-SKPAT-AUTO-SAVED", id="TEST-SKPAT-AUTO-SAVED")
def test_automatic_pattern_saved_native_edits(
    native_case, forge_session, native_session, native_query
):
    """Given: A length-driven plate and separate mandatory and optional cuts.
    When: Author one opted-in linear row, save, reopen and edit length.
    Then: The exact cut switches and the independent closed volume is correct.
    """
    output, command = native_case("automatic_pattern_cut")
    source = """
from cbpf import Axis, Box, Circle2D, Faces, Parameter, Sketch, cadmath

length_mm = Parameter("length_mm", 250)
plate = Box(80, length_mm, 4)
with Sketch("Required", plane=plate.face(Faces.TOP)) as required:
    Circle2D(d=4).move(x=-20)
plate = plate - required.extrude(through_all=True)
with Sketch("Optional", plane=plate.face(Faces.TOP)) as optional:
    seed = Circle2D(d=4).move(x=20)
    count = cadmath.max(0, cadmath.floor((length_mm - 91.7) / 100) + 1)
    optional.linear_pattern(
        seed, count=count, spacing=100, direction=Axis.Y,
        alignment="center", auto_suppress=True,
    )
model = plate - optional.extrude(through_all=True)
"""
    design = output / "model.sc"
    query = native_query
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="automatic_pattern.py")
        assert [p.name for p in model.parameters] == ["length_mm"]
        execution = forge.execute(model)
        _, sketch = execution.created_sketches
        table = query(backend, "config.table", {})
        targets = [
            t["target"]["suppress"]
            for t in table["targets"]
            if "suppress" in t["target"]
        ]
        (cut,) = targets
        assert cut in execution.created_features
        _verify(backend, query, sketch, cut, 250, 2)
        forge.save(design)
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(design)})
        _verify(backend, query, sketch, cut, 250, 2)
        for length, count in (
            (50, 0),
            (150, 1),
            (350, 3),
            (91.6, 0),
            (91.7, 1),
            (91.8, 1),
        ):
            edit = query(
                backend,
                "parameters.change",
                {"name": "length_mm", "expression": f"{length} mm"},
            )
            assert edit["errors"] == []
            _verify(backend, query, sketch, cut, length, count)
        backend.save(output / "edited.sc")


def _verify(backend, query, sketch, cut, length, count):
    feature = query(backend, "timeline.inspect", {"feature": cut})
    assert feature["id"] == cut
    assert feature["suppressed"] is (count == 0)
    assert feature["error"] is None
    (body,) = backend.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-40, -length / 2, -2))
    assert body.maximum == pytest.approx((40, length / 2, 2))
    assert body.volume_mm3 == pytest.approx(
        (80 * length - (1 + count) * 4 * math.pi) * 4
    )
    params = query(backend, "parameters.list", {"filter": "user"})
    assert [row["name"] for row in params["parameters"]] == ["length_mm"]
    inspected = query(backend, "sketch.inspect", {"sketch": sketch})
    assert len(inspected["profiles"]) == max(1, count)


@pytest.mark.parametrize("derived", [False, True])
@pytest.mark.verifies("VER-SKPAT-AUTO-EDIT-DOMAIN", id="TEST-SKPAT-AUTO-EDIT-DOMAIN")
def test_automatic_pattern_count_domain(
    derived, native_case, forge_session, native_session, native_query
):
    """Given: A direct or two-input count with a valid nominal value.
    When: Edit only one dependency through zero and invalid nonzero counts.
    Then: Zero switches the cut; negative and fractional edits are rejected.
    """
    output, command = native_case(f"automatic_pattern_domain_{derived}")
    source = """
from cbpf import Box, Circle2D, Faces, Parameter, Sketch

input_count = Parameter("input_count", 2)
"""
    if derived:
        source += """
offset_count = Parameter("offset_count", 1)
count = input_count + offset_count
"""
    else:
        source += "count = input_count\n"
    source += """
plate = Box(80, 80, 4)
with Sketch("Optional", plane=plate.face(Faces.TOP)) as optional:
    seed = Circle2D(d=4)
    optional.linear_pattern(seed, count=count, spacing=10, auto_suppress=True)
model = plate - optional.extrude(through_all=True)
"""
    query = native_query
    driver = "offset_count" if derived else "input_count"
    zero = -2 if derived else 0
    names = {"input_count", "offset_count"} if derived else {"input_count"}
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="automatic_count.py")
        assert {p.name for p in model.parameters} == names
        result = forge.execute(model)
        (cut,) = [
            t["target"]["suppress"]
            for t in query(backend, "config.table", {})["targets"]
            if "suppress" in t["target"]
        ]
        assert cut in result.created_features
        _domain_state(backend, query, cut, 3 if derived else 2, names)
        forge.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        changed = query(
            backend, "parameters.change", {"name": driver, "expression": zero}
        )
        assert changed["errors"] == []
        _domain_state(backend, query, cut, 0, names)
        for invalid in (zero - 1, zero + 0.5, zero + 501):
            with pytest.raises(ForgeError, match="positive integer"):
                query(
                    backend,
                    "parameters.change",
                    {"name": driver, "expression": invalid},
                )
            _domain_state(backend, query, cut, 0, names)
            observed = query(backend, "parameters.list", {"filter": "user"})
            assert next(
                row["value"] for row in observed["parameters"] if row["name"] == driver
            ) == zero
        changed = query(
            backend, "parameters.change", {"name": driver, "expression": zero + 2}
        )
        assert changed["errors"] == []
        _domain_state(backend, query, cut, 2, names)


def _domain_state(backend, query, cut, count, names):
    feature = query(backend, "timeline.inspect", {"feature": cut})
    assert feature["id"] == cut and feature["error"] is None
    assert feature["suppressed"] is (count == 0)
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx((6400 - count * 4 * math.pi) * 4)
    assert {
        row["name"]
        for row in query(backend, "parameters.list", {"filter": "user"})["parameters"]
    } == names


@pytest.mark.verifies("VER-SKPAT-AUTO-SHEET", id="TEST-SKPAT-AUTO-SHEET")
def test_automatic_pattern_independent_sheet_definitions(
    native_case, forge_session, native_session, native_query
):
    """Given: Two editable folded sheet definitions, a linked and a fixed one.
    When: Opt in to the row and edit each driver separately after save/reopen.
    Then: Exact cut identities, mandatory cuts and flat pattern geometry persist.
    """
    output, command = native_case("automatic_pattern_sheet")
    source = """
from cbpf import Axis, Circle2D, Component, Parameter, Rectangle2D, Sketch, cadmath

length_a_mm = Parameter("length_a_mm", 250)
length_b_mm = Parameter("length_b_mm", 150)

def rail(length):
    with Sketch("Blank") as blank:
        Rectangle2D(80, length)
    sheet = blank.sheet_metal(thickness=2, bend_radius=2)
    with Sketch("Required", offset=2) as required:
        Circle2D(d=4).move(x=-25)
    sheet = sheet - required.extrude(-4)
    with Sketch("Optional", offset=2) as optional:
        seed = Circle2D(d=4).move(x=-10)
        count = cadmath.max(0, cadmath.floor((length - 91.7) / 100) + 1)
        optional.linear_pattern(
            seed, count=count, spacing=100, direction=Axis.Y,
            alignment="center", auto_suppress=True,
        )
    sheet = sheet - optional.extrude(-4)
    with Sketch("Fold line") as sketch:
        line = sketch.line(start=(20, -length / 2), end=(20, length / 2))
    return sheet.fold(line=line, angle=90, fixed=(-30, 0, 0))

with Component("Assembly") as model:
    with Component("RailA", occurrence_name="A") as a:
        rail(length_a_mm)
    a.copy(name="Linked").at(x=120)
    with Component("RailB", occurrence_name="B") as b:
        rail(length_b_mm)
    b.at(x=240)
    with Component("FixedRail", occurrence_name="Fixed") as fixed:
        rail(150)
    fixed.at(x=360)
"""
    query = native_query
    path = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="automatic_sheet.py")
        assert {p.name for p in model.parameters} == {"length_a_mm", "length_b_mm"}
        assert model.configuration is not None
        assert len(model.configuration.switches) == 2
        execution = forge.execute(model)
        owners = {
            part.occurrence_name: part
            for part in execution.created_components
            if part.bodies
        }
        assert set(owners) == {"A", "B", "Fixed"}
        (linked,) = execution.created_occurrences
        assert linked.component == owners["A"].component
        rules = query(backend, "config.table", {})["rules"]
        targets = {
            rule["condition"]["parameter"]: rule["effect"]["feature"] for rule in rules
        }
        assert len(rules) == 4 and len(set(targets.values())) == 2
        assert set(targets) == {"length_a_mm", "length_b_mm"}
        _sheet_states(backend, query, owners, linked, targets, 250, 150)
        forge.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(path)})
        _sheet_states(backend, query, owners, linked, targets, 250, 150)
        for driver, value, a, b in (
            ("length_a_mm", 50, 50, 150),
            ("length_b_mm", 50, 50, 50),
            ("length_a_mm", 350, 350, 50),
            ("length_b_mm", 150, 350, 150),
        ):
            edit = query(
                backend,
                "parameters.change",
                {"name": driver, "expression": f"{value} mm"},
            )
            assert edit["errors"] == []
            _sheet_states(backend, query, owners, linked, targets, a, b)
        backend.save(output / "edited.sc")


def _sheet_states(backend, query, owners, linked, targets, a, b):
    counts = {50: 0, 150: 1, 250: 2, 350: 3}
    for key, depth in (("length_a_mm", a), ("length_b_mm", b)):
        cut = targets[key]
        feature = query(backend, "timeline.inspect", {"feature": cut})
        assert feature["id"] == cut and feature["error"] is None
        assert feature["suppressed"] is (counts[depth] == 0)
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    for key, depth in (("A", a), ("B", b), ("Fixed", 150)):
        owner = owners[key]
        node = nodes[owner.component]
        expected = (
            {owner.occurrence, linked.occurrence} if key == "A" else {owner.occurrence}
        )
        assert {item["id"] for item in node["occurrences"]} == expected
        flat = query(backend, "sheet.flat_pattern", {"body": owner.bodies[0]})
        assert sorted(flat["flat_size_mm"][:2]) == pytest.approx(sorted([80, depth]))
        (bend,) = flat["bends"]
        assert bend["length"] == pytest.approx(depth)
        circles = [shape["circle"] for shape in flat["cutout_shapes"]]
        expected_centers = {(-25, 0)} | {
            (-10, y) for y in (0, 100, -100)[: counts[depth]]
        }
        assert len(circles) == len(expected_centers)
        assert {
            tuple(round(v, 6) for v in c["center"]) for c in circles
        } == expected_centers
        assert all(c["radius"] == pytest.approx(2) for c in circles)
    measured = sorted(backend.measure(), key=lambda body: body.minimum)
    assert len(measured) == 4 and all(body.closed for body in measured)
    limit = 24 - 1.5 * math.pi / 2
    for body, x, depth in zip(
        measured, (0, 120, 240, 360), (a, a, b, 150), strict=True
    ):
        assert body.minimum == pytest.approx((x - 40, -depth / 2, 0), abs=1e-4)
        assert body.maximum == pytest.approx((x + limit, depth / 2, limit), abs=1e-4)
        assert body.volume_mm3 == pytest.approx(
            2 * (80 * depth - (1 + counts[depth]) * 4 * math.pi)
        )
