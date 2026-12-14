"""Research associative scale pivots separately from dynamic body selection."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("pivot_kind", ["centre", "vertex"])
def test_fixed_scale_follows_associative_pivot(
    pivot_kind, native_case, native_session, native_query
):
    """Given: Two stable bodies with unequal sizes and an independent witness.
    When: Scale about their bounding-box centre or an original top vertex.
    Then: Recompute the exact pivot and material bounds after saved edits.
    """
    output, command = native_case(f"scale_pivot_{pivot_kind}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    width = ParameterIR("width_mm", LiteralIR(4), "mm")
    a = ShapeIR(BoxIR(6, 4, height), position=(10, 5, 0), anchor="bottom", name="A")
    b = ShapeIR(
        BoxIR(width, 2, height), position=(30, -5, 0), anchor="bottom", name="B"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(100, 100, 1), name="Sentinel")
    model = ModelIR((a, b, witness))
    values = {"height_mm": 6, "width_mm": 4, "factor_n": 1.5}
    feature = None

    def verify(backend):
        h, w, factor = (values[key] for key in ("height_mm", "width_mm", "factor_n"))
        pivot = (
            ((7 + 30 + w / 2) / 2, 0.5, h / 2) if pivot_kind == "centre" else (13, 7, h)
        )

        def transform(point):
            return tuple(
                base + factor * (coord - base)
                for coord, base in zip(point, pivot, strict=True)
            )

        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"A", "B", "Sentinel"}
        for name, lo, hi, volume in (
            ("A", (7, 3, 0), (13, 7, h), 24 * h),
            ("B", (30 - w / 2, -6, 0), (30 + w / 2, -4, h), 2 * w * h),
        ):
            body = measured[name]
            assert body.closed
            assert body.minimum == pytest.approx(transform(lo), abs=1e-5)
            assert body.maximum == pytest.approx(transform(hi), abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume * factor**3)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((99, 99, 0))
        assert sentinel.maximum == pytest.approx((101, 101, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Resize"
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "factor_n", "expression": 1.5, "unit": ""},
        )
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": ["A", "B"],
                "factor": "factor_n",
                "about": "centre" if pivot_kind == "centre" else {"vertex": [13, 7, 6]},
                "name": "Resize",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        assert set(reply["changed_bodies"]) == {"A", "B"}
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("factor_n", 2),
            ("height_mm", 9),
            ("width_mm", 8),
            ("factor_n", 0.5),
            ("width_mm", 4),
            ("height_mm", 6),
            ("factor_n", 1.5),
        ):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": key, "expression": value},
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize(
    ("rotated_source", "world_point"), [(False, False), (True, False), (True, True)]
)
def test_component_definition_scale_preserves_linked_placements(
    rotated_source, world_point, native_case, native_session, native_query
):
    """Given: A body definition with two independent occurrence transforms.
    When: Scale about a world point expressed in the source placement frame.
    Then: The stored owner-local pivot and factors follow both linked placements.
    """
    output, command = native_case(
        f"scale_component_local_{rotated_source}_{world_point}"
    )
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    offset = ParameterIR("offset_mm", LiteralIR(100), "mm")
    part = ComponentIR(
        "Part",
        (ShapeIR(BoxIR(6, 4, height), position=(10, 5, 0), anchor="bottom", name="A"),),
    )
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    first = (
        (PlacementIR(part, "at", (offset, 10, 0), (0, 0, 90)),)
        if rotated_source
        else ()
    )
    model = ModelIR(
        (
            witness,
            part,
            *first,
            linked,
            PlacementIR(linked, "at", (200, 20, 0), (0, 0, -90)),
        )
    )
    values = {
        "height_mm": 6,
        "offset_mm": 100,
        "fx": 2,
        "fy": 0.5,
        "fz": 1.5,
    }
    # SolidCraft maps the supplied world point into the first body frame,
    # but leaves the anisotropic factors in that body's local axes.
    # The third case preserves the original failing request (1, 2, 0)
    # on the rotated source and independently predicts its actual pivot.
    origin = (-8, 99, 0) if world_point else (1, 2, 0)
    wire_origin = (98, 11, 0) if rotated_source and not world_point else (1, 2, 0)
    component = source_id = linked_id = feature = body_name = None

    def verify(backend):
        h, ox, fx, fy, fz = (
            values[key] for key in ("height_mm", "offset_mm", "fx", "fy", "fz")
        )
        x0, x1 = (origin[0] + fx * (x - origin[0]) for x in (7, 13))
        y0, y1 = (origin[1] + fy * (y - origin[1]) for y in (3, 7))
        z1 = fz * h
        volume = 24 * h * fx * fy * fz
        expected = [((49, -1, 0), (51, 1, 2), 8)]
        if rotated_source:
            expected.append(((ox - y1, 10 + x0, 0), (ox - y0, 10 + x1, z1), volume))
        else:
            expected.append(((x0, y0, 0), (x1, y1, z1), volume))
        expected.append(((200 + y0, 20 - x1, 0), (200 + y1, 20 - x0, z1), volume))
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, vol) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(vol)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, component}
        assert nodes[0]["bodies"] == ["Sentinel"]
        definition = nodes[component]
        assert definition["parent"] == 0
        assert definition["bodies"] == [body_name]
        occurrences = {item["id"]: item for item in definition["occurrences"]}
        assert set(occurrences) == {source_id, linked_id}
        assert {item["id"] for item in nodes[0]["children"]} == set(occurrences)
        expected_source = (ox, 10, 0) if rotated_source else (0, 0, 0)
        assert occurrences[source_id]["transform"][3][:3] == pytest.approx(
            expected_source
        )
        assert occurrences[linked_id]["transform"][3][:3] == pytest.approx((200, 20, 0))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "LocalScale"
        )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (copy,) = result.created_occurrences
        component, source_id = definition.component, definition.occurrence
        linked_id = copy.occurrence
        assert copy.component == component
        (body_name,) = definition.bodies
        native_query(backend, "component.activate", {"component": component})
        for key in ("fx", "fy", "fz"):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": ""},
            )
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": [body_name],
                "origin": list(wire_origin),
                "factors": ["fx", "fy", "fz"],
                "name": "LocalScale",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        assert reply["changed_bodies"] == [body_name]
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        native_query(backend, "component.activate", {"component": 0})
        verify(backend)
        backend.save(design)
    edits = [("fx", 0.75), ("height_mm", 9), ("fy", 1.25)]
    if rotated_source:
        edits.append(("offset_mm", 110))
    edits += [("fz", 0.5), ("fx", 2), ("height_mm", 6), ("fy", 0.5), ("fz", 1.5)]
    if rotated_source:
        edits.append(("offset_mm", 100))
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in edits:
            reply = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert reply["errors"] == [], reply
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("selection", ["all", "positive", "negative"])
def test_fixed_split_members_can_be_scaled(
    selection, native_case, native_session, native_query
):
    """Given: A convex stock split into two independently identified halves.
    When: Scale the selected fixed participants and edit the upstream split.
    Then: Preserve the selected material identities and exact transformed bounds.
    """
    output, command = native_case(f"scale_split_members_{selection}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(
        BoxIR(20, 8, height), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(100, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    values = {"height_mm": 6, "split_mm": 7, "fx": 1.5, "fy": 0.5, "fz": 2}
    split = scale = negative = None
    participants = ()

    def verify(backend):
        h, x, fx, fy, fz = (
            values[key] for key in ("height_mm", "split_mm", "fx", "fy", "fz")
        )
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", negative, "Sentinel"}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((99, -1, 0))
        assert sentinel.maximum == pytest.approx((101, 1, 2))
        for name, lo, hi in (("Stock", x, 20), (negative, 0, x)):
            sx, sy, sz = (fx, fy, fz) if name in participants else (1, 1, 1)
            body = measured[name]
            assert body.closed
            assert body.minimum == pytest.approx((lo * sx, -4 * sy, 0), abs=1e-5)
            assert body.maximum == pytest.approx((hi * sx, 4 * sy, h * sz), abs=1e-5)
            assert body.volume_mm3 == pytest.approx(8 * (hi - lo) * h * sx * sy * sz)
        for identity, name in ((split, "Partition"), (scale, "Resize")):
            observed = native_query(backend, "timeline.inspect", {"feature": identity})
            assert observed["id"] == identity and observed["name"] == name

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        for key in ("split_mm", "fx", "fy", "fz"):
            native_query(
                backend,
                "parameters.add",
                {
                    "name": key,
                    "expression": values[key],
                    "unit": "mm" if key == "split_mm" else "",
                },
            )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [1, 0, 0],
                    "origin": ["split_mm", 0, 0],
                },
                "name": "Partition",
            },
        )
        split = reply["feature"]
        (negative,) = reply["created_bodies"]
        assert negative not in {"Stock", "Sentinel"}
        assert not reply.get("removed_bodies")
        before = {body.name: body for body in backend.measure()}
        assert before["Stock"].minimum == pytest.approx((7, -4, 0))
        assert before[negative].maximum == pytest.approx((7, 4, 6))
        participants = {
            "all": ("Stock", negative),
            "positive": ("Stock",),
            "negative": (negative,),
        }[selection]
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": list(participants),
                "origin": [0, 0, 0],
                "factors": ["fx", "fy", "fz"],
                "name": "Resize",
            },
        )
        scale = reply["feature"]
        assert type(split) is int and type(scale) is int and split != scale
        assert set(reply["changed_bodies"]) == set(participants)
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("split_mm", 13),
            ("height_mm", 9),
            ("fx", 0.75),
            ("fy", 1.25),
            ("split_mm", 2),
            ("fz", 0.5),
            ("split_mm", 7),
            ("height_mm", 6),
            ("fx", 1.5),
            ("fy", 0.5),
            ("fz", 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("anisotropic", [False, True])
def test_scale_identity_retains_editable_feature(
    anisotropic, native_case, native_session, native_query
):
    """Given: A positive dimensionless factor initially equal to one.
    When: Author Scale, change the factor and return to identity.
    Then: Preserve the feature, body ownership and exact saved geometry.
    """
    output, command = native_case(f"scale_identity_{anisotropic}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    stock = ShapeIR(
        BoxIR(10, 4, height), position=(8, 3, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    values = {"height_mm": 6, "factor_n": 1}
    feature = None
    pivot = (1, -2, 0)

    def verify(backend):
        h, f = (values[key] for key in ("height_mm", "factor_n"))
        factors = (f, 1, f) if anisotropic else (f, f, f)

        def transform(point):
            return tuple(
                base + factor * (value - base)
                for base, factor, value in zip(pivot, factors, point, strict=True)
            )

        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(transform((3, 1, 0)), abs=1e-5)
        assert body.maximum == pytest.approx(transform((13, 5, h)), abs=1e-5)
        assert body.volume_mm3 == pytest.approx(
            40 * h * factors[0] * factors[1] * factors[2]
        )
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        observed = native_query(backend, "timeline.inspect", {"feature": feature})
        assert observed["id"] == feature and observed["name"] == "IdentityScale"

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "factor_n", "expression": 1, "unit": ""},
        )
        factors = (
            {"factors": ["factor_n", 1, "factor_n"]}
            if anisotropic
            else {"factor": "factor_n"}
        )
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": ["Stock"],
                "origin": list(pivot),
                "name": "IdentityScale",
                **factors,
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        assert set(reply["changed_bodies"]) <= {"Stock"}
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("factor_n", 2),
            ("height_mm", 9),
            ("factor_n", 1),
            ("factor_n", 0.5),
            ("height_mm", 6),
            ("factor_n", 1),
        ):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": key, "expression": value},
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


def test_scale_fixed_names_do_not_follow_new_split_members(
    native_case, native_session, native_query
):
    """Given: A concave stock split initially into two bodies.
    When: Scale those two names and move the split beyond the bridge.
    Then: The new third member is not included in the existing Scale feature.
    """
    output, command = native_case("scale_split_dynamic_boundary")
    design = output / "model.sc"
    stock = ShapeIR(
        BoxIR(20, 12, 6), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, witness))
    negative = split = scale = None

    def verify(backend, x):
        measured = {body.name: body for body in backend.measure()}
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        assert len(measured) == (2 if x < 5 else 3)
        assert set(measured) >= {"Stock", negative}
        for name, body in measured.items():
            sx = 0.5 if name in {"Stock", negative} else 1
            if name == negative:
                lo, hi = (0, -6, 0), (x, 6, 6)
                area = 12 * x if x < 5 else 8 * x + 20
            elif x < 5:
                lo, hi = (x, -6, 0), (20, 6, 6)
                area = 180 - 12 * x
            else:
                ymin, ymax = (-6, -2) if body.minimum[1] < 0 else (2, 6)
                lo, hi = (x, ymin, 0), (20, ymax, 6)
                area = 4 * (20 - x)
            assert body.closed
            assert body.minimum == pytest.approx((lo[0] * sx, *lo[1:]))
            assert body.maximum == pytest.approx((hi[0] * sx, *hi[1:]))
            assert body.volume_mm3 == pytest.approx(area * 6 * sx)
        # With three members, one arm escapes the fixed participant list.
        expected = 540 + (12 * (20 - x) if x > 5 else 0)
        assert sum(body.volume_mm3 for body in measured.values()) == pytest.approx(
            expected
        )
        for identity, name in ((split, "Partition"), (scale, "Resize")):
            observed = native_query(backend, "timeline.inspect", {"feature": identity})
            assert observed["id"] == identity and observed["name"] == name

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "solid.box",
            {
                "length": 16,
                "width": 4,
                "height": 12,
                "corner": [5, -2, -1],
                "operation": "cut",
                "targets": ["Stock"],
                "name": "Slot",
            },
        )
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 3, "unit": "mm"},
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {"normal": [1, 0, 0], "origin": ["split_mm", 0, 0]},
                "name": "Partition",
            },
        )
        split = reply["feature"]
        (negative,) = reply["created_bodies"]
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": ["Stock", negative],
                "origin": [0, 0, 0],
                "factors": [0.5, 1, 1],
                "name": "Resize",
            },
        )
        scale = reply["feature"]
        assert type(split) is int and type(scale) is int and split != scale
        assert set(reply["changed_bodies"]) == {"Stock", negative}
        verify(backend, 3)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 3)
        for x in (8, 12, 2, 8, 3):
            reply = native_query(
                backend,
                "parameters.change",
                {"name": "split_mm", "expression": x},
            )
            assert reply["errors"] == [], reply
            verify(backend, x)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, x)


@pytest.mark.parametrize("invalid", [0, -1, 1e-9, 1e6])
def test_scale_reports_invalid_factor_and_recovers(
    invalid, native_case, native_session, native_query
):
    """Given: A saved uniformly scaled box.
    When: An edit violates the pinned engine's factor domain.
    Then: Report the feature error and recover on a later valid edit.
    """
    output, command = native_case(f"scale_invalid_factor_{invalid}")
    design = output / "model.sc"
    stock = ShapeIR(
        BoxIR(10, 4, 6), position=(8, 3, 0), anchor="bottom", name="Stock"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    feature = None

    def verify(backend, factor):
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx((3 * factor, factor, 0))
        assert body.maximum == pytest.approx((13 * factor, 5 * factor, 6 * factor))
        assert body.volume_mm3 == pytest.approx(240 * factor**3)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        observed = native_query(backend, "timeline.inspect", {"feature": feature})
        assert observed["id"] == feature and observed["name"] == "Resize"

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock, witness)))
        native_query(
            backend,
            "parameters.add",
            {"name": "factor_n", "expression": 1.5, "unit": ""},
        )
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": ["Stock"],
                "origin": [0, 0, 0],
                "factor": "factor_n",
                "name": "Resize",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        assert reply["changed_bodies"] == ["Stock"]
        verify(backend, 1.5)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 1.5)
        failed = native_query(
            backend,
            "parameters.change",
            {"name": "factor_n", "expression": invalid},
        )
        assert any(
            error["feature"] == "Resize"
            and "scale factors must be positive" in error["error"]
            for error in failed["errors"]
        ), failed
        recovered = native_query(
            backend,
            "parameters.change",
            {"name": "factor_n", "expression": 0.75},
        )
        assert recovered["errors"] == [], recovered
        verify(backend, 0.75)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 0.75)
