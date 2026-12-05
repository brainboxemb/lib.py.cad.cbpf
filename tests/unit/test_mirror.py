import json
from pathlib import Path

import pytest

from forge import Box, Component, ForgeError, Plane
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge
from forge.frontend.authoring import collect_roots
from forge.ir import BodyMirrorIR, BodyMoveIR, ShapeIR


@pytest.mark.parametrize(
    ("plane", "expected"),
    [(Plane.XY, (2, 3, -4)), (Plane.XZ, (2, -3, 4)), (Plane.YZ, (-2, 3, 4))],
)
@pytest.mark.verifies("VER-BMIRROR-INTENT", id="TEST-BMIRROR-INTENT")
def test_mirror_origin_and_immutable_source(plane, expected) -> None:
    source = Box(10, 20, 30).move(2, 3, 4)
    mirrored = source.mirror(plane)
    assert mirrored.to_ir() == ShapeIR(BodyMirrorIR(source.to_ir(), plane))
    assert mirrored.to_ir().origin_position() == expected
    assert source.to_ir().origin_position() == (2, 3, 4)
    assert mirrored.move(x=1).to_ir() == ShapeIR(
        BodyMoveIR(mirrored.to_ir(), (1, 0, 0))
    )


@pytest.mark.verifies("VER-BMIRROR-ROOT", id="TEST-BMIRROR-ROOT")
def test_mirror_replaces_root() -> None:
    with collect_roots() as roots:
        source = Box(10, 20, 30)
        reflected = source.mirror(Plane.YZ)
        assert tuple(roots.values()) == (reflected,)


@pytest.mark.verifies("VER-BMIRROR-INVALID-PLANE", id="TEST-BMIRROR-INVALID-PLANE")
def test_invalid_mirror_plane() -> None:
    with pytest.raises(ForgeError, match="named Plane"):
        Box(10, 20, 30).mirror("XY")


@pytest.mark.verifies("VER-BMIRROR-FOREIGN-OWNER", id="TEST-BMIRROR-FOREIGN-OWNER")
def test_cross_component_mirror() -> None:
    with collect_roots():
        with Component("First"):
            source = Box(10, 20, 30)
        with Component("Second"):
            Box(1, 1, 1)
            with pytest.raises(ForgeError, match="same component"):
                source.mirror(Plane.YZ)


@pytest.mark.parametrize(
    ("index", "changes"),
    [
        (4, {"created_bodies": ["FixtureBody"]}),
        (4, {"removed_bodies": ["FixtureBody"]}),
        (5, {"removed_bodies": []}),
        (5, {"created_bodies": ["Unexpected"]}),
    ],
)
@pytest.mark.verifies(
    "VER-SC-BMIRROR-INVALID-RESULT", id="TEST-SC-BMIRROR-INVALID-RESULT"
)
def test_invalid_mirror_results(index, changes) -> None:
    folder = Path(__file__).resolve().parents[2] / "examples/mirror_shape"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    content = fixture[index]["response"]["result"]["content"][0]
    content["text"] = json.dumps({**json.loads(content["text"]), **changes})
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    ir = forge.load_file_model(folder / "model.py")
    with pytest.raises(ForgeError), forge:
        forge.execute(ir)
