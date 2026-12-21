"""Backend-only exact floor lineage proof for point-selected plastic support."""

import pytest

from cbpf.backend.solidcraft.faces import select_face, shell_descendants
from cbpf.backend.solidcraft.hole_entry import validate_entry
from cbpf.backend.solidcraft.translators.plastic import translate_plastic
from cbpf.ir import BoxIR, Shape3DIR, ShellIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d.plastic import BossIR, LipIR, PlasticIR, RestIR, SnapFitIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Face
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces


@pytest.mark.verifies(
    "VER-SC-PLASTIC-POINT-LINEAGE", id="TEST-SC-PLASTIC-POINT-LINEAGE"
)
def test_plastic_point_selects_exact_coplanar_descendant():
    """Given: Two exact floor descendants and an unrelated coplanar face.
    When: Bind a point using an actual ray face identity.
    Then: Retain the selected descendant without weakening plain Face ambiguity
    or accepting a viewport observation.
    """
    owner = Shape3DIR(ShellIR(Shape3DIR(BoxIR(80, 50, 30)), 2, (Faces.TOP,)))
    face = Face(owner, Faces.INNER_BOTTOM)
    topology = {
        "body": "Tray",
        "faces": [
            _face(1, "F2:floor#[F3:a]"),
            _face(2, "F2:floor#[F3:b]"),
            _face(3, "F4:unrelated"),
        ],
    }
    candidates = shell_descendants(face, "Tray", topology, "F2:floor")
    assert tuple(item.index for item in candidates) == (1, 2)
    with pytest.raises(ForgeError) as caught:
        select_face(face, "Tray", topology, exact_name="F2:floor")
    assert caught.value.code == "AMBIGUOUS_FACE"
    picked = {
        "frame": "rays",
        "hits": [{"body": "Tray", "point": [10, 5, -13], "face": 2}],
    }
    assert validate_entry("Tray", (10, 5, -13), picked, topology) == 2
    with pytest.raises(ForgeError) as caught:
        validate_entry("Tray", (10, 5, -13), {**picked, "frame": "window"}, topology)
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"


@pytest.mark.parametrize(
    "duplicate",
    [False, True],
)
@pytest.mark.verifies(
    "VER-SC-PLASTIC-INVALID-LINEAGE", id="TEST-SC-PLASTIC-INVALID-LINEAGE"
)
def test_invalid_plastic_support(duplicate):
    """Given: Missing or duplicated exact floor identities.
    When: Request the native support candidates.
    Then: Fail explicitly instead of guessing which plane to use.
    """
    owner = Shape3DIR(ShellIR(Shape3DIR(BoxIR(80, 50, 30)), 2, (Faces.TOP,)))
    face = Face(owner, Faces.INNER_BOTTOM)
    entries = [_face(3, "F4:unrelated")]
    if duplicate:
        entries.extend([_face(1, "F2:floor"), _face(1, "F2:floor")])
    with pytest.raises(ForgeError) as caught:
        shell_descendants(face, "Tray", {"body": "Tray", "faces": entries}, "F2:floor")
    expected = "BACKEND_INVALID_RESPONSE" if duplicate else "FACE_NOT_FOUND"
    assert caught.value.code == expected


def _face(index, name):
    return {
        "index": index,
        "name": name,
        "plane_normal": [0, 0, 1],
        "point": [0, 0, -13],
        "exact": True,
    }


@pytest.mark.parametrize(
    ("spec", "kind", "wire_kind", "dimensions", "vectors"),
    [
        (BossIR(6, 4), "boss", "boss", {"diameter": 6, "height": 4}, {}),
        (LipIR(1, 2), "lip", "lip", {"width": 1, "height": 2}, {}),
        (
            RestIR(8, 3, 10, (2, 0, 0)),
            "rest",
            "rest",
            {"width": 8, "height": 3, "length": 10},
            {"along": [1, 0, 0]},
        ),
        (
            SnapFitIR(15, 1.5, 6, 1, 3, (2, 0, 0), (0, 0, 2)),
            "snapfit",
            "snap_fit",
            {
                "length": 15,
                "thickness": 1.5,
                "width": 6,
                "catch_depth": 1,
                "catch_length": 3,
            },
            {"hook": [1, 0, 0], "direction": [0, 0, 1]},
        ),
    ],
)
def test_plastic_spec_and_native_command_keep_exact_fields(
    spec, kind, wire_kind, dimensions, vectors
):
    """Given: A typed plastic specification with known optional fields.
    When: Serialize its intent and bind the translated native command.
    Then: Preserve exact values, field order, omissions and wire kind.
    """
    geometry = PlasticIR(Shape3DIR(BoxIR(50, 40, 8)), spec, (0, 0, 4))
    serialized = geometry.to_dict()
    assert serialized["kind"] == kind
    assert serialized["feature"] == {**dimensions, **vectors}
    command = translate_plastic(geometry, geometry.position).bind("Plate", None)
    assert command.dimensions == tuple(dimensions.items())
    assert command.vectors == tuple((name, tuple(v)) for name, v in vectors.items())
    position_key = "face" if kind == "lip" else "position"
    assert command.to_dict() == {
        "command": f"plastic.{wire_kind}",
        "params": {"body": "Plate", position_key: [0, 0, 4], **dimensions, **vectors},
    }


def test_plastic_translation_retains_symbolic_dimension_and_rejects_unknown():
    """Given: A symbolic boss height and an explicitly corrupted spec.
    When: Translate each specification without native execution.
    Then: Preserve the parameter reference and reject the unknown spec.
    """
    height = ParameterIR("boss_height_mm", LiteralIR(4), "mm")
    geometry = PlasticIR(Shape3DIR(BoxIR(50, 40, 8)), BossIR(6, height), (0, 0, 4))
    assert geometry.feature.height is height
    assert translate_plastic(geometry, geometry.position).dimensions == (
        ("diameter", 6),
        ("height", "boss_height_mm"),
    )
    object.__setattr__(geometry, "feature", object())
    with pytest.raises(ForgeError, match="qualified plastic") as error:
        translate_plastic(geometry, geometry.position)
    assert error.value.code == "BACKEND_UNSUPPORTED_OPERATION"
