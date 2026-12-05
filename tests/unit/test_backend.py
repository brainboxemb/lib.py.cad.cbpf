import json
from pathlib import Path

import pytest

from forge import Box, ForgeError
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge
from forge.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[2]


def test_composite_binds_observed_target() -> None:
    exchanges = _fixture("moved_join")
    model = Box(30, 30, 5) + (Box(20, 20, 8).move(z=6.5) + Box(10, 10, 5).move(z=13))
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    forge = Forge()
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.move(x=2).to_ir(),)))
    assert result.simulated and result.backend == "solidcraft"
    assert result.created_bodies == ("FixtureBody",)
    params = [command.to_dict()["params"] for command in backend.last_commands]
    assert [p["operation"] for p in params[:3]] == ["new", "join", "join"]
    assert params[1]["targets"] == params[2]["targets"] == ["FixtureBody"]
    assert [p["length"] for p in params[:3]] == [20, 10, 30]
    assert params[-1] == {"bodies": ["FixtureBody"], "translate": [2, 0, 0]}


def test_invalid_join_result() -> None:
    exchanges = _fixture("join")
    exchanges[-1]["response"]["result"]["content"][0]["text"] = json.dumps(
        {"created_bodies": ["Other"]}
    )
    model = Box(10, 10, 5) + Box(20, 20, 8).move(z=6.5)
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    with forge, pytest.raises(ForgeError, match="Missing body identity lists"):
        forge.execute(ModelIR((model.to_ir(),)))


def test_lifecycle_and_reopen() -> None:
    exchanges = _fixture("single_box")
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    model = ModelIR((Box(60, 40, 10).to_ir(),))
    forge = Forge()
    with pytest.raises(ForgeError) as caught:
        forge.execute(model)
    assert caught.value.code == "BACKEND_NOT_CONFIGURED"
    forge.configure_backend(backend)
    with pytest.raises(ForgeError) as caught:
        forge.execute(model)
    assert caught.value.code == "BACKEND_NOT_OPEN"
    for _ in range(2):
        with forge:
            forge.open()
            with pytest.raises(ForgeError) as caught:
                forge.configure_backend(backend)
            assert caught.value.code == "BACKEND_ALREADY_OPEN"
            assert forge.execute(model).created_bodies == ("FixtureBody",)
        forge.close()


def test_unsupported_geometry_does_not_send_commands() -> None:
    backend = SolidCraftBackend(connector=StubConnector(_fixture("single_box")[:2]))
    forge = Forge()
    forge.configure_backend(backend)
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR(()))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert len(backend.trace) == 3


def test_missing_runtime(tmp_path: Path) -> None:
    backend = SolidCraftBackend((str(tmp_path / "not-installed"),), workspace=tmp_path)
    forge = Forge()
    forge.configure_backend(backend)
    with pytest.raises(ForgeError) as caught:
        with forge:
            pytest.fail("Missing runtime must not open")
    assert caught.value.code == "BACKEND_UNAVAILABLE"


@pytest.mark.parametrize(
    ("response", "code"),
    [
        ("not JSON", "BACKEND_INVALID_RESPONSE"),
        ({"jsonrpc": "2.0", "id": 99, "result": {}}, "BACKEND_INVALID_RESPONSE"),
        (
            {"jsonrpc": "2.0", "id": 2, "result": {"isError": True}},
            "BACKEND_COMMAND_FAILED",
        ),
    ],
)
def test_real_session_validates_scripted_responses(response, code) -> None:
    exchanges = _fixture("single_box")
    exchanges[-1]["response"] = response
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR((Box(60, 40, 10).to_ir(),)))
    assert caught.value.code == code


def test_connector_rejects_unexpected_and_unused_messages() -> None:
    connector = StubConnector(_fixture("single_box"))
    connector.open()
    with pytest.raises(ForgeError, match="Request differs"):
        connector.send("{}")
    with pytest.raises(ForgeError, match="Unused fixture"):
        connector.close()


def test_original_error_survives_unused_fixture() -> None:
    exchanges = _fixture("join")
    exchanges[2]["response"]["result"] = {"isError": True}
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    model = Box(10, 10, 5) + Box(20, 20, 8).move(z=6.5)
    with pytest.raises(ForgeError) as caught, forge:
        forge.execute(ModelIR((model.to_ir(),)))
    assert caught.value.code == "BACKEND_COMMAND_FAILED"


def test_invalid_fixture() -> None:
    with pytest.raises(ForgeError) as caught:
        StubConnector({"request": {}})
    assert caught.value.code == "CONNECTOR_FIXTURE_INVALID"


def _fixture(case: str) -> list:
    folder = STEP / "examples"
    if case != "single_box":
        folder /= case
    return json.loads((folder / "connector-fixture.json").read_text(encoding="utf-8"))


def test_split_boolean_body_changes() -> None:
    exchanges = _fixture("cut")
    exchanges[-1]["response"]["result"]["content"][0]["text"] = json.dumps(
        {
            "created_bodies": ["Split"],
            "changed_bodies": ["FixtureBody"],
            "removed_bodies": [],
            "bodies": ["FixtureBody", "Split"],
        }
    )
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    model = Box(60, 40, 10) - Box(20, 10, 20)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
    assert result.created_bodies == ("FixtureBody", "Split")


def test_composite_tool_consumes_only_observed_tool() -> None:
    exchanges = _fixture("composite_intersect")
    exchanges[-1]["response"]["result"]["content"][0]["text"] = json.dumps(
        {
            "created_bodies": [],
            "changed_bodies": ["FixtureBody"],
            "removed_bodies": [],
            "bodies": ["FixtureBody", "FixtureTool"],
        }
    )
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    ir = forge.load_file_model(STEP / "examples/composite_intersect/model.py")
    with forge, pytest.raises(ForgeError, match="consume only its tool"):
        forge.execute(ir)


@pytest.mark.verifies(
    "VER-BMIRROR-DEPENDENT-RESULT", id="TEST-BMIRROR-DEPENDENT-RESULT"
)
def test_exact_dependent_mirror_remove_observation():
    """Given: One source, its mirror and a separate live body.
    When: Validate removal that reports the surviving mirror changed.
    Then: Accept exactly that dependent and reject unrelated mutations.
    """
    live = {"Source", "Mirror", "Other"}
    response = {
        "created_bodies": [],
        "changed_bodies": ["Mirror"],
        "removed_bodies": ["Source"],
        "bodies": ["Mirror", "Other"],
    }
    assert (
        SolidCraftBackend._result_bodies(
            response, "Source", None, live, False, dependent="Mirror"
        )
        == ()
    )
    with pytest.raises(ForgeError):
        SolidCraftBackend._result_bodies(response, "Source", None, live, False)
    for changes in (
        {"changed_bodies": ["Mirror", "Other"]},
        {"removed_bodies": ["Source", "Other"], "bodies": ["Mirror"]},
        {"created_bodies": ["New"], "bodies": ["Mirror", "Other", "New"]},
    ):
        with pytest.raises(ForgeError):
            SolidCraftBackend._result_bodies(
                {**response, **changes},
                "Source",
                None,
                live,
                False,
                dependent="Mirror",
            )
    with pytest.raises(ForgeError):
        SolidCraftBackend._result_bodies(
            response, "Source", None, live, False, dependent="Unknown"
        )
