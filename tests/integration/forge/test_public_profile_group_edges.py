"""Verify original profile rim geometry and saved dimensions."""

from math import pi

import pytest


@pytest.mark.verifies("VER-PROFILE-GROUP-GEOMETRY", id="TEST-PROFILE-GROUP-GEOMETRY")
def test_original_profile_rims(native_case, forge_session, native_query):
    """Given: A rounded rectangle and circular bore in one sketch.
    When: Round both bore rims and edit its diameter after reopening.
    Then: Preserve the outer profile and the independent rim volume.
    """
    output, command = native_case("original_profile_rims")
    source = """
from cbpf import Circle2D, Edges, RoundedRectangle2D, Sketch

diameter_mm = 20
with Sketch("Profiles") as profile:
    outer = RoundedRectangle2D(80, 60, radius=5)
    bore = Circle2D(d=diameter_mm)
body = profile.extrude(10, profiles=[(30, 0)], name="Plate")
model = body.fillet(1, edges=Edges.from_profile(bore.profile))
"""
    design = output / "model.sc"

    def check(forge, diameter):
        r = diameter / 2
        area = 1 - pi / 4
        moment = 5 / 6 - pi / 4
        loss = 4 * pi * (r * area + moment)
        expected = 10 * (80 * 60 - (4 - pi) * 25 - pi * r**2) - loss
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)

    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename="profiles.py"))
        commands = [item.to_dict() for item in backend.last_commands]
        fillet = [item for item in commands if item["command"] == "solid.fillet"]
        assert len(fillet) == 1
        assert len(fillet[0]["params"]["edges"]) == 2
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
