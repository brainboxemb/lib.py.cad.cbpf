"""Research the pinned SolidCraft CNC corner-relief feature, not CBPF public API."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize(
    ("style", "selection"),
    [
        ("normal", "edges"),
        ("normal", "faces"),
        ("minimal", "faces"),
        ("t_bone", "faces"),
    ],
)
def test_dogbone_blind_pocket_saved_edits(
    style, selection, native_case, native_session, native_query
):
    """Given: A blind rectangular pocket in a plate and an independent cube.
    When: Apply reliefs and edit bit diameter and pocket width.
    Then: The same feature retains exact closed geometry and ownership.
    """
    output, command = native_case(f"dogbone_pocket_{style}_{selection}")
    design = output / "model.sc"
    plate = ShapeIR(
        BoxIR(40, 30, 10), position=(20, 15, 0), anchor="bottom", name="Plate"
    )
    witness = ShapeIR(
        BoxIR(2, 2, 2), position=(60, 0, 0), anchor="bottom", name="Sentinel"
    )
    model = ModelIR((plate, witness))
    feature = None

    def expected_volume(width, diameter):
        radius = diameter / 2
        if style == "normal":
            area = (math.pi / 2 - 1) * radius**2
        elif style == "t_bone":
            area = math.pi * radius**2 / 2
        else:
            distance = (radius + 0.2) / math.sqrt(2)
            area = 2 * (
                radius**2 * math.acos(distance / radius)
                - distance * math.sqrt(radius**2 - distance**2)
            )
        return 40 * 30 * 10 - width * 14 * 6 - 4 * area * 6

    def verify(backend, width, diameter):
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Plate", "Sentinel"}
        body = measured["Plate"]
        assert body.closed
        assert body.minimum == pytest.approx((0, 0, 0))
        assert body.maximum == pytest.approx((40, 30, 10))
        assert body.volume_mm3 == pytest.approx(
            expected_volume(width, diameter), rel=1e-7
        )
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((59, -1, 0))
        assert sentinel.maximum == pytest.approx((61, 1, 2))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Reliefs"
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        for name, value in (("pocket_width", 20), ("bit_diameter", 3)):
            native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": "mm"},
            )
        native_query(
            backend,
            "solid.box",
            {
                "length": "pocket_width",
                "width": 14,
                "height": 7,
                "corner": [10, 8, 4],
                "operation": "cut",
                "targets": ["Plate"],
            },
        )
        measured = {body.name: body for body in backend.measure()}
        assert measured["Plate"].volume_mm3 == pytest.approx(40 * 30 * 10 - 20 * 14 * 6)
        args = {
            "body": "Plate",
            "diameter": "bit_diameter",
            "style": style,
            "name": "Reliefs",
        }
        if selection == "edges":
            args["edges"] = [[10, 8, 7], [30, 8, 7], [30, 22, 7], [10, 22, 7]]
        else:
            args["faces"] = [[20, 15, 4]]
        if style == "minimal":
            args["gap"] = 0.2
        elif style == "t_bone":
            args["side"] = "longer"
        reply = native_query(backend, "solid.dogbone", args)
        feature = reply["feature"]
        assert type(feature) is int
        assert reply["relieved"] == 4 and reply["skipped"] == [], reply
        assert reply["changed_bodies"] == ["Plate"]
        assert len(reply["relieved_edges"]) == 4
        verify(backend, 20, 3)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 20, 3)
        for name, value, width, diameter in (
            ("bit_diameter", 4.5, 20, 4.5),
            ("pocket_width", 24, 24, 4.5),
            ("pocket_width", 20, 20, 4.5),
            ("bit_diameter", 3, 20, 3),
        ):
            reply = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert reply["errors"] == [], reply
            verify(backend, width, diameter)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 20, 3)
