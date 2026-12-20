"""Measured rectangular distance modes through existing adapter paths."""

import math

import pytest

from cbpf.ir import BoxIR, Circle2DIR, ModelIR, Shape3DIR, SketchIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.profile_selection import PatternProfileSelectionIR
from cbpf.ir.scalar import LiteralIR, scale_scalar
from cbpf.ir.shape import BodyPatternIR, BooleanIR, Face
from cbpf.ir.sketch_pattern import LocalSourceIR, RectangularPatternIR
from cbpf.shared.geometry import Faces, Plane


@pytest.mark.parametrize("kind", ["body", "cut", "sketch", "select", "suppress"])
@pytest.mark.parametrize("list_first", [True, False])
@pytest.mark.verifies(
    "VER-PAT-RECTANGULAR-DISTANCES-REPLAY",
    id="TEST-PAT-RECTANGULAR-DISTANCES-REPLAY",
)
def test_adapter_independent_rectangular_replay(
    kind, list_first, native_case, native_session, native_query
):
    """Given: A mixed independent two-direction pattern.
    When: Change each authored parameter and reopen at persistence checkpoints.
    Then: Preserve the literal stations, exact source and surviving identities.
    """
    output, command = native_case(f"rectangular_distances_{kind}_{list_first}")
    path = output / "model.sc"
    query = native_query
    is_sketch = kind in ("sketch", "select", "suppress")
    is_plate = kind in ("cut", "select", "suppress")
    count = ParameterIR("row_count", LiteralIR(4), "")
    gap = ParameterIR("gap_mm", LiteralIR(12), "mm")
    span = ParameterIR("span_mm", LiteralIR(55), "mm")
    gaps = (gap, scale_scalar(gap, 1.5))

    def xy(a, b):
        return (a, b) if list_first else (b, a)

    counts = xy(count, None)
    pitches = xy(None, 20)
    extents = xy(None, span)
    lists = xy(gaps, None)
    ends = xy(False, True)
    alignment = xy("center", "end")
    reverse = xy(True, False)
    original = xy(2, 3)
    omission = ((1, 1),)
    options = dict(
        extent=extents[0],
        extent2=extents[1],
        spacing_list=lists[0],
        spacing_list2=lists[1],
        copy_at_end=ends[0],
        copy_at_end2=ends[1],
    )
    states = (
        (None, None, (0, -12, 12, -30), (0, -20, -40, -55)),
        ("gap_mm", 16, (0, -16, 16, -40), (0, -20, -40, -55)),
        ("row_count", 5, (0, -16, 16, -40, 40), (0, -20, -40, -55)),
        ("span_mm", 60, (0, -16, 16, -40, 40), (0, -20, -40, -60)),
        ("span_mm", 75, (0, -16, 16, -40, 40), (0, -20, -40, -60, -75)),
        ("row_count", 3, (0, -16, 16), (0, -20, -40, -60, -75)),
        ("row_count", 1, (0,), (0, -20, -40, -60, -75)),
        ("span_mm", 55, (0,), (0, -20, -40, -55)),
        ("row_count", 4, (0, -16, 16, -40), (0, -20, -40, -55)),
    )
    stock = Shape3DIR(BoxIR(240, 240, 8), name="Plate")
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(0, 200, 0), name="Witness")
    if is_sketch:
        row = RectangularPatternIR(
            LocalSourceIR("entity", 0),
            counts[0],
            pitches[0],
            counts[1],
            pitches[1],
            (1, 0),
            (0, 1),
            alignment[0],
            alignment[1],
            reverse[0],
            reverse[1],
            suppress=omission if kind == "suppress" else (),
            **options,
        )
        sketch = SketchIR(
            "Mixed grid",
            Face(stock, Faces.TOP) if is_plate else Plane.XY,
            (Circle2DIR(2),),
            patterns=(row,),
        )
        if is_plate:
            profiles = (
                PatternProfileSelectionIR(0, (original, omission[0]))
                if kind == "select"
                else None
            )
            tool = Shape3DIR(
                ExtrudeIR(sketch, None, through_all=True, profiles=profiles)
            )
            model = ModelIR((witness, Shape3DIR(BooleanIR(stock, tool, "cut"))))
        else:
            model = ModelIR((sketch,))
    else:
        source = Shape3DIR(BoxIR(2, 2, 2), name="Seed")
        if kind == "cut":
            source = Shape3DIR(BooleanIR(stock, Shape3DIR(CylinderIR(2, 20)), "cut"))
        pattern = BodyPatternIR(
            source,
            "rectangular",
            counts,
            pitches,
            (1, 0, 0),
            (0, 1, 0),
            alignment=alignment,
            reversed=reverse,
            operation_refs=(0,) if kind == "cut" else None,
            suppress=omission if kind == "cut" else (),
            **options,
        )
        model = ModelIR((witness, Shape3DIR(pattern)))

    def verify(backend, index):
        _, _, list_stations, extent_stations = states[index]
        slots = {
            (i, j): xy(a, b)
            for i, a in enumerate(list_stations)
            for j, b in enumerate(extent_stations)
        }
        expected = set(slots.values())
        indexed = {}
        if is_sketch:
            inspected = query(backend, "sketch.inspect", {"sketch": sketch_id})
            circles = [c for c in inspected["curves"] if c["type"] == "circle"]
            assert len(circles) == len(expected)
            assert all(c["radius"] == pytest.approx(1) for c in circles)
            assert not inspected["failing"]
            observed = {
                tuple(round(v, 6) for v in c["center_at"]): c["id"] for c in circles
            }
            assert set(observed) == expected
            assert observed[0, 0] == seed_id
            indexed = {slot: observed[point] for slot, point in slots.items()}
            construction = {c["id"] for c in circles if c.get("construction")}
            if kind == "select":
                assert indexed[1, 2] == selected_id
                assert not construction
                expected = {slots[0, 0], slots[1, 2]}
            elif kind == "suppress":
                if index < 6:
                    assert indexed[1, 2] == selected_id
                    assert construction == {selected_id}
                    expected.remove(slots[1, 2])
                else:
                    assert not construction
                    if (1, 2) in indexed:
                        assert indexed[1, 2] != selected_id
            else:
                assert not construction and backend.measure() == ()
                return indexed
        elif kind == "cut":
            if (1, 2) in slots:
                expected.remove(slots[1, 2])
        bodies = {body.name: body for body in backend.measure()}
        sentinel = bodies.pop("Witness")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((-1, 199, -1))
        assert sentinel.maximum == pytest.approx((1, 201, 1))
        if is_plate:
            assert set(bodies) == {"Plate"}
            plate = bodies["Plate"]
            assert plate.closed
            assert plate.minimum == pytest.approx((-120, -120, -4))
            assert plate.maximum == pytest.approx((120, 120, 4))
            assert plate.volume_mm3 == pytest.approx(
                240 * 240 * 8 - len(expected) * 8 * math.pi
            )
            faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
            centers = {
                tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
                for face in faces
                if face.get("cylinder")
                and face["cylinder"]["radius"] == pytest.approx(1)
            }
            assert centers == expected
        else:
            assert len(bodies) == len(expected)
            assert all(
                body.closed and body.volume_mm3 == pytest.approx(8)
                for body in bodies.values()
            )
            positions = {
                name: tuple(
                    round((lo + hi) / 2, 6)
                    for lo, hi in zip(body.minimum, body.maximum)
                )
                for name, body in bodies.items()
            }
            assert positions["Seed"] == (0, 0, 0)
            assert set(positions.values()) == {(x, y, 0) for x, y in expected}
        record = query(backend, "timeline.inspect", {"feature": feature})
        assert record["id"] == feature and record["name"] == feature_name
        return indexed

    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        pattern_command = (
            "sketch.pattern.rectangular" if is_sketch else "solid.pattern.rectangular"
        )
        (params,) = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == pattern_command
        ]
        list_axis, extent_axis = (1, 2) if list_first else (2, 1)
        list_key = "count" if is_sketch and list_axis == 1 else f"count{list_axis}"
        extent_count_key = (
            "count" if is_sketch and extent_axis == 1 else f"count{extent_axis}"
        )
        assert params[f"distance{list_axis}"] == "count_list"
        assert params[f"spacing_list{list_axis}"][0] == "gap_mm"
        assert params[list_key] == "row_count"
        assert params[f"distance{extent_axis}"] == "spacing_extent"
        assert params[f"extent{extent_axis}"] == "span_mm"
        assert params[f"copy_at_end{extent_axis}"]
        assert extent_count_key not in params
        if kind == "cut":
            assert params["skip"] == [7 if list_first else 10]
        if is_sketch:
            (sketch_id,) = executed.created_sketches
            curves = query(backend, "sketch.inspect", {"sketch": sketch_id})["curves"]
            (seed_id,) = (c["id"] for c in curves if c["center_at"] == [0, 0])
            (selected_id,) = (
                c["id"] for c in curves if tuple(c["center_at"]) == xy(-12, -40)
            )
        if kind != "sketch":
            feature = executed.created_features[-1]
            feature_name = query(backend, "timeline.inspect", {"feature": feature})[
                "name"
            ]
        if kind == "select":
            (extrude,) = [
                c.to_dict()["params"]
                for c in backend.last_commands
                if c.to_dict()["command"] == "solid.extrude"
            ]
            assert {p["curves"][0] for p in extrude["profiles"]} == {
                seed_id,
                selected_id,
            }
        previous = verify(backend, 0)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert verify(backend, 0) == previous
        # The fixed selected curve is not promised to rebind after retirement.
        final = 6 if kind == "select" else len(states)
        for index in range(1, final):
            parameter, value, _, _ = states[index]
            edited = query(
                backend, "parameters.change", {"name": parameter, "expression": value}
            )
            assert edited["errors"] == [], edited
            current = verify(backend, index)
            assert all(
                current[slot] == previous[slot]
                for slot in current.keys() & previous.keys()
            )
            # Persist the changed gap with growth, and the changed span with regrowth.
            if index not in (1, 7):
                backend.save(path)
                query(backend, "doc.open", {"path": str(path)})
                assert verify(backend, index) == current
            previous = current
