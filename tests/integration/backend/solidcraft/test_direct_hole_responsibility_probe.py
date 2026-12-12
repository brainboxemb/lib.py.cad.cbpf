"""Research only: compare direct SolidCraft drilling with CBPF entry semantics."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf.shared.diagnostics import ForgeError


def _write(output, filename, data):
    (output / filename).write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf-8"
    )


def _plate(backend, query, *, height=10):
    query(
        backend,
        "solid.box",
        {
            "length": 60,
            "width": 40,
            "height": height,
            "corner": [0, 0, 0],
            "body_name": "Plate",
            "operation": "new",
        },
    )


def _direct_hole(backend, query, entry, **options):
    return query(
        backend,
        "solid.hole",
        {"position": entry, "diameter": 6, "targets": ["Plate"], **options},
    )


def _volume(backend, expected):
    (plate,) = backend.measure()
    assert plate.name == "Plate" and plate.closed
    assert plate.volume_mm3 == pytest.approx(expected, rel=0, abs=1e-5)


@pytest.mark.parametrize(
    ("case", "entry", "length"),
    [
        ("top", [20, 10, 10], 10),
        ("bottom", [20, 10, 0], 10),
        ("side", [0, 20, 5], 60),
    ],
)
def test_direct_hole_valid_planar_entry(
    case, entry, length, native_case, native_session, native_query
):
    """Given: A 60 x 40 x 10 plate and one interior face entry.
    When: Send solid.hole directly, without direction, depth or a preflight.
    Then: The closed plate loses the analytic volume of a radius 3 bore.
    """
    output, command = native_case(f"direct_hole_{case}")
    with native_session(output, command) as backend:
        _plate(backend, native_query)
        reply = _direct_hole(backend, native_query, entry)
        _write(output, "direct-hole.json", reply)
        _volume(backend, 24000 - math.pi * 9 * length)


def test_direct_hole_target(native_case, native_session, native_query):
    """Given: Two touching plates, one named target beneath the other.
    When: Drill from the shared plane without direction.
    Then: Only the explicitly targeted plate loses a through-hole volume.
    """
    output, command = native_case("direct_hole_target")
    with native_session(output, command) as backend:
        _plate(backend, native_query)
        native_query(
            backend,
            "solid.box",
            {
                "length": 60,
                "width": 40,
                "height": 10,
                "corner": [0, 0, 10],
                "body_name": "Neighbor",
                "operation": "new",
            },
        )
        reply = _direct_hole(backend, native_query, [20, 10, 10])
        bodies = {body.name: body for body in backend.measure()}
        _write(
            output,
            "direct-hole.json",
            {"reply": reply, "bodies": [asdict(body) for body in bodies.values()]},
        )
        assert set(bodies) == {"Plate", "Neighbor"}
        assert all(body.closed for body in bodies.values())
        assert bodies["Plate"].volume_mm3 == pytest.approx(24000 - 90 * math.pi)
        assert bodies["Neighbor"].volume_mm3 == pytest.approx(24000)


@pytest.mark.parametrize(
    ("case", "entry"),
    [
        ("edge", [0, 20, 10]),
        ("corner", [0, 0, 10]),
        ("outside", [20, 10, 20]),
        ("inside", [20, 10, 5]),
        ("near_off_surface", [20, 10, 10.0001]),
        ("curved_face", [10, 0, 5]),
        ("bore_mouth", [20, 10, 10]),
        ("bore_rim", [24, 10, 10]),
    ],
)
def test_direct_hole_characterize_entry(
    case, entry, native_case, native_session, native_query
):
    """Given: A boundary, invalid planar entry or nonplanar entry.
    When: Send the unguarded SolidCraft command in an independent design.
    Then: Record the actual refusal or result, body inventory and volume.
          These observations do not replace the CBPF rejection contract.
    """
    output, command = native_case(f"direct_hole_{case}")
    with native_session(output, command) as backend:
        if case == "curved_face":
            native_query(
                backend,
                "solid.cylinder",
                {
                    "radius": 10,
                    "height": 10,
                    "base": [0, 0, 0],
                    "axis": "Z",
                    "body_name": "Plate",
                    "operation": "new",
                },
            )
        else:
            _plate(backend, native_query)
        if case in {"bore_mouth", "bore_rim"}:
            _direct_hole(
                backend,
                native_query,
                [20, 10, 10],
                diameter=8,
                direction=[0, 0, -1],
            )
        before = [asdict(body) for body in backend.measure()]
        observation = {
            "case": case,
            "entry": entry,
            "cbpf_expected": "reject",
            "before": before,
        }
        try:
            observation["reply"] = _direct_hole(
                backend,
                native_query,
                entry,
                **({"diameter": 10} if case == "bore_mouth" else {}),
            )
            observation["accepted"] = True
        except ForgeError as error:
            observation["accepted"] = False
            observation["error"] = {
                "code": error.code,
                "message": str(error),
                "details": error.details,
            }
            assert error.code == "BACKEND_COMMAND_FAILED", error
        observation["after"] = [asdict(body) for body in backend.measure()]
        observation["timeline"] = native_query(backend, "document.inspect", {})
        _write(output, "direct-hole.json", observation)
        print("DIRECT_HOLE_OBSERVATION", json.dumps(observation))


def test_direct_hole_symbolic_edit(native_case, native_session, native_query):
    """Given: A plate with symbolic height, entry X and hole diameter.
    When: Directly drill, save, reopen and edit all three parameters.
    Then: The hole follows the edited center, height and analytic volume.
    """
    output, command = native_case("direct_hole_symbolic")
    design = output / "model.sc"
    with native_session(output, command) as backend:
        for name, value in (("height_mm", 10), ("entry_x_mm", 20), ("hole_d_mm", 6)):
            native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": "mm"},
            )
        _plate(backend, native_query, height="height_mm")
        reply = _direct_hole(
            backend,
            native_query,
            ["entry_x_mm", 10, "height_mm"],
            diameter="hole_d_mm",
        )
        _write(output, "direct-hole.json", reply)
        _volume(backend, (2400 - 9 * math.pi) * 10)
        backend.save(design)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design.resolve())})
        _volume(backend, (2400 - 9 * math.pi) * 10)
        for name, value in (("height_mm", 12), ("entry_x_mm", 25), ("hole_d_mm", 8)):
            reply = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert reply["errors"] == []
        _volume(backend, (2400 - 16 * math.pi) * 12)
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        bores = {
            tuple(round(value, 6) for value in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(4)
        }
        assert bores == {(25, 10)}
        _write(output, "edited-faces.json", faces)
