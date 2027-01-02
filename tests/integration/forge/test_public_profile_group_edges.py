"""Verify original profile rim geometry and saved dimensions."""

from math import pi

import pytest


@pytest.mark.verifies("VER-PROFILE-GROUP-GEOMETRY", id="TEST-PROFILE-GROUP-GEOMETRY")
@pytest.mark.parametrize(
    ("case", "extent", "sides", "centers"),
    [
        ("positive_both", "10", "both", (1, 9)),
        ("positive_bottom", "10", "bottom", (1,)),
        ("negative_both", "-10", "both", (-9, -1)),
        ("negative_top", "-10", "top", (-1,)),
        ("symmetric_both", "10, dir=Direction.BOTH", "both", (-4, 4)),
        ("asymmetric_top", "(-3, 7)", "top", (6,)),
        ("asymmetric_bottom", "(-3, 7)", "bottom", (-2,)),
    ],
)
def test_original_profile_rims(
    native_case, forge_session, native_query, case, extent, sides, centers
):
    """Given: A rounded rectangle and circular bore in one sketch.
    When: Round selected bore rims and edit the diameter after reopening.
    Then: Preserve the outer profile and verify the rim locations and volume.
    """
    output, command = native_case(f"original_profile_rims_{case}")
    source = f"""
from cbpf import Circle2D, Direction, Edges, RoundedRectangle2D, Sketch

diameter_mm = 20
with Sketch("Profiles") as profile:
    outer = RoundedRectangle2D(80, 60, radius=5)
    bore = Circle2D(d=diameter_mm)
body = profile.extrude({extent}, profiles=[(30, 0)], name="Plate")
model = body.fillet(1, edges=Edges.from_profile(bore.profile, sides="{sides}"))
"""
    design = output / "model.sc"

    def check(forge, backend, diameter):
        r = diameter / 2
        area = 1 - pi / 4
        moment = 5 / 6 - pi / 4
        loss = len(centers) * 2 * pi * (r * area + moment)
        expected = 10 * (80 * 60 - (4 - pi) * 25 - pi * r**2) - loss
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
        observed = sorted(
            face["torus"]["center"][2]
            for face in faces
            if face["surface_type"] == "torus"
        )
        assert observed == pytest.approx(centers, abs=1e-6, rel=0)

    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename="profiles.py"))
        commands = [item.to_dict() for item in backend.last_commands]
        fillet = [item for item in commands if item["command"] == "solid.fillet"]
        assert len(fillet) == 1
        assert len(fillet[0]["params"]["edges"]) == len(centers)
        check(forge, backend, 20)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        check(forge, backend, 20)
        edit = native_query(
            backend, "parameters.change", {"name": "diameter_mm", "expression": 24}
        )
        assert edit["errors"] == []
        check(forge, backend, 24)


@pytest.mark.verifies(
    "VER-PROFILE-GROUP-GEOMETRY", id="TEST-PROFILE-GROUP-INTERSECTION"
)
@pytest.mark.parametrize("named_segment", [False, True])
def test_original_profile_intersection(native_case, forge_session, named_segment):
    """Given: A rectangular profile with a slit opening through one side.
    When: Round its two outer intersections or one named side intersection.
    Then: Remove only the independent quarter-round volume at those edges.
    """
    output, command = native_case(f"original_intersection_{named_segment}")
    source = """
from cbpf import Close, Edges, LineTo, Path2D, Rectangle2D, Sketch, Start

with Sketch("Open profile") as profile:
    outer = Rectangle2D(80, 60)
    slit = Path2D([
        Start(-5, -40), LineTo(5, -40, name="bottom"),
        LineTo(5, -20, name="right"), LineTo(-5, -20, name="top"),
        Close(name="left"),
    ])
body = profile.extrude(10, profiles=[(30, 0)], name="Plate")
"""
    source += (
        'model = body.fillet(1, edges=Edges.between(outer.profile, slit.segments["right"]))'
        if named_segment
        else "model = body.fillet(1, edges=Edges.between(outer.profile, slit.profile))"
    )
    count = 1 if named_segment else 2
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename="intersections.py"))
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(
            (80 * 60 - 10 * 10) * 10 - count * 10 * (1 - pi / 4),
            abs=1e-4,
            rel=0,
        )
        commands = [item.to_dict() for item in backend.last_commands]
        (fillet,) = [item for item in commands if item["command"] == "solid.fillet"]
        assert len(fillet["params"]["edges"]) == count


@pytest.mark.verifies("VER-PROFILE-GROUP-GEOMETRY", id="TEST-PROFILE-GROUP-CHAMFER")
@pytest.mark.parametrize(
    ("case", "selection", "outer_count", "bore_count"),
    [
        ("outer", 'Edges.from_profile(outer.profile, sides="top")', 1, 0),
        (
            "both_profiles",
            "Edges.from_profile(outer.profile, bore.profile)",
            2,
            2,
        ),
        (
            "combined",
            'Edges.from_profile(outer.profile, sides="top")'
            ' + Edges.from_profile(bore.profile, sides="bottom")',
            1,
            1,
        ),
    ],
)
def test_original_profile_chamfers(
    native_case, forge_session, native_query, case, selection, outer_count, bore_count
):
    """Given: Two concentric circles defining one annular plate.
    When: Chamfer the outer rim, both profiles or a combined selection.
    Then: Measure only the selected chamfers before and after a saved edit.
    """
    output, command = native_case(f"profile_chamfer_{case}")
    source = f"""
from cbpf import Circle2D, Edges, Sketch

diameter_mm = 20
with Sketch("Ring profile") as profile:
    outer = Circle2D(d=80)
    bore = Circle2D(d=diameter_mm)
body = profile.extrude(10, profiles=[(30, 0)], name="Ring")
model = body.chamfer(1, edges={selection})
"""
    design = output / "model.sc"

    def check(forge, diameter):
        r = diameter / 2
        expected = 10 * pi * (40**2 - r**2)
        expected -= pi * (outer_count * (40 - 1 / 3) + bore_count * (r + 1 / 3))
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)

    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename="chamfer_profiles.py"))
        commands = [item.to_dict() for item in backend.last_commands]
        (chamfer,) = [item for item in commands if item["command"] == "solid.chamfer"]
        assert len(chamfer["params"]["edges"]) == outer_count + bore_count
        check(forge, 20)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        check(forge, 20)
        edit = native_query(
            backend, "parameters.change", {"name": "diameter_mm", "expression": 24}
        )
        assert edit["errors"] == []
        check(forge, 24)
