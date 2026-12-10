"""Verify Forge collaboration with the SolidCraft adapter and recorded exchanges."""

import json
from pathlib import Path

import pytest

from cbpf import Box, ForgeError
from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[3]


def test_composite_binds_observed_target() -> None:
    """Given: A moved composite of three boxes and a recorded join response.
    When: Execute through Forge with the recorded connector.
    Then: All joins target FixtureBody and the final translation is two mm in X.
    """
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
    """Given: A recorded join reply missing the required body identity lists.
    When: Execute the joined boxes through Forge.
    Then: Reject the reply with the expected missing-identity diagnostic.
    """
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
    """Given: A Forge instance, box model and recorded connector.
    When: Execute before configuration and opening, then open and close twice.
    Then: Reject invalid lifecycle operations and return FixtureBody in both sessions.
    """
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
    """Given: An empty model and a connector containing only session initialization.
    When: Execute the model through Forge.
    Then: Report BACKEND_UNSUPPORTED_OPERATION; the trace has three entries.
    """
    backend = SolidCraftBackend(connector=StubConnector(_fixture("single_box")[:2]))
    forge = Forge()
    forge.configure_backend(backend)
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR(()))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert len(backend.trace) == 3


def test_missing_runtime(tmp_path: Path) -> None:
    """Given: A configured adapter whose executable does not exist.
    When: Open the Forge session.
    Then: Report BACKEND_UNAVAILABLE instead of opening a session.
    """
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
    """Given: Three malformed or rejected recorded box responses.
    When: Execute the box through Forge for each response.
    Then: Report the corresponding invalid-response or command-failure code.
    """
    exchanges = _fixture("single_box")
    exchanges[-1]["response"] = response
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR((Box(60, 40, 10).to_ir(),)))
    assert caught.value.code == code


def test_original_error_survives_unused_fixture() -> None:
    """Given: A recorded join that fails before all fixture messages are consumed.
    When: Execute the joined boxes and close the failed session.
    Then: Preserve BACKEND_COMMAND_FAILED as the primary diagnostic.
    """
    exchanges = _fixture("join")
    exchanges[2]["response"]["result"] = {"isError": True}
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    model = Box(10, 10, 5) + Box(20, 20, 8).move(z=6.5)
    with pytest.raises(ForgeError) as caught, forge:
        forge.execute(ModelIR((model.to_ir(),)))
    assert caught.value.code == "BACKEND_COMMAND_FAILED"


def _fixture(case: str) -> list:
    folder = STEP / "examples"
    if case != "single_box":
        folder /= case
    return json.loads((folder / "connector-fixture.json").read_text(encoding="utf-8"))


def test_split_boolean_body_changes() -> None:
    """Given: A cut reply reporting a new Split body and a changed FixtureBody.
    When: Execute the box subtraction through Forge.
    Then: Return both observed body identities.
    """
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
    """Given: A composite intersection reply leaving FixtureTool in the body list.
    When: Load and execute the recorded model.
    Then: Reject the reply because the operation did not consume only its tool.
    """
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
