"""Measure complete occurrence-result repetition independently of body sets."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("initial_count", [1, 2])
def test_complete_occurrence_set_follows_producer_across_saved_edits(
    initial_count, native_case, native_session, native_query
):
    """Given: A rectangular pattern of two independent component definitions.
    When: Circularly repeat the complete occurrence feature and edit its source.
    Then: Retain every current placement, shared geometry and exact definition.
    """
    output, command = native_case(f"complete_occurrence_set_replay_{initial_count}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    a = ComponentIR(
        "First",
        (ShapeIR(BoxIR(6, 4, height), position=(20, 5, 0), anchor="bottom", name="A"),),
    )
    b = ComponentIR(
        "Second",
        (
            ShapeIR(
                BoxIR(4, 2, height), position=(100, 5, 0), anchor="bottom", name="B"
            ),
        ),
    )
    sentinel = ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 1), name="Sentinel")
    model = ModelIR((sentinel, a, b))
    values = {
        "nx_count": initial_count,
        "ny_count": initial_count,
        "pitch_x_mm": 12,
        "pitch_y_mm": 10,
        "height_mm": 4,
    }
    definitions = {}
    seeds = set()
    features = {}

    def verify(backend):
        nx, ny = values["nx_count"], values["ny_count"]
        dx, dy, h = (values[key] for key in ("pitch_x_mm", "pitch_y_mm", "height_mm"))
        expected = [((-1, 99, 0), (1, 101, 2), 8)]
        for x0, width, length in ((20, 6, 4), (100, 4, 2)):
            for ix in range(nx):
                for iy in range(ny):
                    x, y = x0 + ix * dx, 5 + iy * dy
                    for sign in (-1, 1):
                        cx, cy = sign * x, sign * y
                        expected.append(
                            (
                                (cx - width / 2, cy - length / 2, 0),
                                (cx + width / 2, cy + length / 2, h),
                                width * length * h,
                            )
                        )
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, *definitions}
        assert nodes[0]["bodies"] == ["Sentinel"]
        current = set()
        for identity, name in definitions.items():
            node = nodes[identity]
            assert node["parent"] == 0 and node["bodies"] == [name]
            occurrences = node["occurrences"]
            ids = {item["id"] for item in occurrences}
            assert len(occurrences) == len(ids) == 2 * nx * ny
            assert not current & ids
            current.update(ids)
        assert seeds <= current
        assert {item["id"] for item in nodes[0]["children"]} == current
        for name, identity in features.items():
            assert (
                native_query(backend, "timeline.inspect", {"feature": identity})["name"]
                == name
            )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        definitions = {
            item.component: item.bodies[0] for item in result.created_components
        }
        seeds = {item.occurrence for item in result.created_components}
        assert len(definitions) == len(seeds) == 2
        for key in ("nx_count", "ny_count", "pitch_x_mm", "pitch_y_mm"):
            native_query(
                backend,
                "parameters.add",
                {
                    "name": key,
                    "expression": values[key],
                    "unit": "" if key.endswith("_count") else "mm",
                },
            )
        rect = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "components": ["First", "Second"],
                "dir1": [1, 0, 0],
                "count1": "nx_count",
                "spacing1": "pitch_x_mm",
                "dir2": [0, 1, 0],
                "count2": "ny_count",
                "spacing2": "pitch_y_mm",
                "name": "RectComp",
            },
        )
        assert len(rect["occurrences"]) == 2 * (initial_count**2 - 1)
        assert type(rect.get("feature")) is int, rect
        circ = native_query(
            backend,
            "solid.pattern.circular",
            {
                "features": ["RectComp"],
                "axis": "Z",
                "count": 2,
                "angle": 360,
                "name": "CircComp",
            },
        )
        assert len(circ["occurrences"]) == 2 * initial_count**2
        assert type(circ.get("feature")) is int, circ
        assert rect["feature"] != circ["feature"]
        features = {"RectComp": rect["feature"], "CircComp": circ["feature"]}
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("ny_count", 3),
            ("nx_count", 1),
            ("pitch_x_mm", 18),
            ("pitch_y_mm", 16),
            ("height_mm", 6),
            ("ny_count", 1),
            ("nx_count", 3),
            ("ny_count", 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
