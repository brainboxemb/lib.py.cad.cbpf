"""Production plastic feature parity on actual saved SolidCraft documents."""

import json
import math

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge

_CASES = {
    "boss": (
        "Box(50, 40, 8, anchor=BOTTOM, name='Plate')",
        "Boss(d=10, h=size_mm, hole_d=3).at(0, 0, 8)",
        8,
        10,
        8,
    ),
    "lip": (
        "Box(50, 40, 20, anchor=BOTTOM, name='Plate').shell(3, open=Faces.TOP)",
        "Lip(width=2, height=size_mm).at(0, -18.5, 20)",
        3,
        4,
        20,
    ),
    "rest": (
        "Box(60, 60, 3, anchor=BOTTOM, name='Plate')",
        "Rest(width=10, height=size_mm, length=20, along=(1, 0, 0)).at(0, 0, 3)",
        4,
        5,
        3,
    ),
    "snap_fit": (
        "Box(40, 40, 4, anchor=BOTTOM, name='Plate')",
        "SnapFit(length=size_mm, thickness=1.5, width=6, catch_depth=1, "
        "catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)",
        15,
        18,
        4,
    ),
}


def _volume(kind, size):
    if kind == "boss":
        return 16000 + math.pi * (25 - 2.25) * size
    if kind == "lip":
        return 14568 + 328 * size
    if kind == "rest":
        return 10800 + 200 * size
    return 6400 + 9 * size + 9


def _verify(backend, kind, size, base):
    (body,) = backend.measure()
    assert body.name == "Plate" and body.closed
    assert body.maximum[2] == pytest.approx(base + size)
    assert body.volume_mm3 == pytest.approx(_volume(kind, size), abs=1e-4, rel=0)


@pytest.mark.parametrize("kind", list(_CASES))
@pytest.mark.verifies("VER-SC-PLASTIC-SAVED-EDIT", id="TEST-SC-PLASTIC-SAVED-EDIT")
def test_native_plastic_saved_edit(kind, native_case, native_session, native_query):
    """Given: A production plastic feature on a receiving body.
    When: Apply it natively, save, reopen and edit its dimension.
    Then: The receiver remains closed and matches the expected solid geometry.
    """
    receiver, feature, initial, edited, base = _CASES[kind]
    source = (
        "from cbpf import BOTTOM, Box, Boss, Faces, Lip, Rest, SnapFit\n"
        f"size_mm = {initial}\n"
        f"model = {receiver} + {feature}\n"
    )
    output, command = native_case(f"plastic_{kind}")
    forge = Forge()
    model = forge.load_model(source, filename=f"plastic_{kind}.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert result.created_bodies == ("Plate",)
            (operation,) = [
                c.to_dict()
                for c in backend.last_commands
                if c.to_dict()["command"] == f"plastic.{kind}"
            ]
            assert operation["params"]["body"] == "Plate"
            _verify(backend, kind, initial, base)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify(backend, kind, initial, base)
        edit = native_query(
            backend, "parameters.change", {"name": "size_mm", "expression": edited}
        )
        assert edit["errors"] == [], edit
        _verify(backend, kind, edited, base)
        backend.save(output / "edited.sc")


@pytest.mark.parametrize("face_relative", [False, True])
@pytest.mark.verifies(
    "VER-SC-PLASTIC-SHELL-SUPPORT", id="TEST-SC-PLASTIC-SHELL-SUPPORT"
)
def test_boss_shell_support_saved_edit(
    face_relative, native_case, native_session, native_query
):
    """Given: Four production-sized bosses on the exact initial tray floor.
    When: Save, reopen and change the native shell thickness and boss height.
    Then: Each annulus follows the support, with a blind bore at the floor.
    """
    case = "plastic_boss_shell_face" if face_relative else "plastic_boss_shell_support"
    output, command = native_case(case)
    source = """
from cbpf import BOTTOM, Boss, Box, Edges, Faces

wall_mm = 2
boss_height_mm = 4
body = Box(95, 66, 24, anchor=BOTTOM, name="Tray")
body = body.fillet(5, edges=Edges.VERTICAL)
body = body.shell(wall_mm, open=Faces.TOP)
for x, y in ((-39, -24.5), (19, -24.5), (-39, 24.5), (19, 24.5)):
    body = body + Boss(d=6, h=boss_height_mm, hole_d=2.5).at(x, y, 2)
"""
    if face_relative:
        source = source.replace(
            ".at(x, y, 2)", ".on(body.face(Faces.INNER_BOTTOM), x=x, y=y)"
        )
    forge = Forge()
    model = forge.load_model(source, filename=f"{case}.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert result.created_bodies == ("Tray",)
            commands = [
                c.to_dict()["params"]
                for c in backend.last_commands
                if c.to_dict()["command"] == "plastic.boss"
            ]
            assert len(commands) == 4
            assert all(c["body"] == "Tray" for c in commands)
            assert [tuple(c["position"]) for c in commands] == [
                (-39, -24.5, 2),
                (19, -24.5, 2),
                (-39, 24.5, 2),
                (19, 24.5, 2),
            ]
            _verify_boss_support(backend, native_query, 2, 4)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_boss_support(backend, native_query, 2, 4)
        for name, value, wall, height in (
            ("wall_mm", 3, 3, 4),
            ("boss_height_mm", 5, 3, 5),
            ("wall_mm", 2, 2, 5),
            ("boss_height_mm", 4, 2, 4),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            _verify_boss_support(backend, native_query, wall, height)
        backend.save(output / "restored.sc")


def _verify_boss_support(backend, query, wall, height):
    (body,) = backend.measure()
    assert body.closed and body.name == "Tray"
    assert body.minimum == pytest.approx((-47.5, -33, 0))
    assert body.maximum == pytest.approx((47.5, 33, 24))
    outer = 95 * 66 - (4 - math.pi) * 25
    inner = (95 - 2 * wall) * (66 - 2 * wall) - (4 - math.pi) * (5 - wall) ** 2
    expected = outer * 24 - inner * (24 - wall)
    expected += 4 * math.pi * (9 - 1.25**2) * height
    points = [
        (x + offset, y)
        for x, y in ((-39, -24.5), (19, -24.5), (-39, 24.5), (19, 24.5))
        for offset in (0, 2)
    ]
    hits = query(
        backend,
        "view.pick",
        {
            "bodies": ["Tray"],
            "clouds": False,
            "rays": [{"origin": [x, y, 34], "dir": [0, 0, -1]} for x, y in points],
        },
    )["hits"]
    assert len(hits) == 8
    assert [hit["point"][2] for hit in hits] == pytest.approx([wall, wall + height] * 4)
    assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
