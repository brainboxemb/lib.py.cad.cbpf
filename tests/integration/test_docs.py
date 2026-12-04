import json
import os
from pathlib import Path


def test_generated_public_inventory() -> None:
    root = Path(os.environ["FORGE_EVIDENCE"])
    docs = root / "docs"
    inventory = json.loads((docs / "api.json").read_text(encoding="utf-8"))
    symbols = {item["symbol"]: item for item in inventory["symbols"]}
    assert set(symbols) == {
        "forge.Box",
        "forge.ForgeError",
        "forge.ir.BoxIR",
        "forge.ir.ModelIR",
        "forge.forge.Forge",
        "forge.backend.stub.StubBackend",
        "forge.frontend.shapes.shape.Shape",
        "forge.frontend.shapes.shape.BooleanShape",
        "forge.ir.BooleanIR",
        "forge.ir.TranslationIR",
        "forge.frontend.shapes.shape.TranslationShape",
    }
    engine = symbols["forge.forge.Forge"]
    assert any(
        "load_model(path: Path) -> ModelIR" == m["signature"] for m in engine["members"]
    )
    box = symbols["forge.Box"]
    assert box["concept"] == "primitives.box"
    verification = docs / box["verification_evidence"]
    execution = docs / box["execution_evidence"]
    expected = "not verified"
    if verification.is_file() and execution.is_file():
        checked = json.loads(verification.read_text(encoding="utf-8"))
        executed = json.loads(execution.read_text(encoding="utf-8"))
        if (
            checked["result"] == "passed"
            and executed["status"] == "passed"
            and checked["execution_id"] == executed["execution_id"]
        ):
            expected = "observed"
    assert box["backend_execution"] == expected
    assert box["execution_evidence"].endswith("execution.json")
    assert {
        "configure_backend",
        "open",
        "close",
        "execute",
        "measure",
        "save",
        "screenshot",
    } <= {m["name"] for m in engine["members"]}
    assert any(
        m["signature"] == "configure_backend(backend: Backend) -> None"
        for m in engine["members"]
    )
    assert any("to_ir() -> BoxIR" in item["signature"] for item in box["members"])
    assert "length: float" in (docs / "reference.md").read_text(encoding="utf-8")
    assert "Box(60, 40, 10)" in (docs / "concepts.md").read_text(encoding="utf-8")
    if (root / "examples").exists():
        assert (docs / box["ir_evidence"]).is_file()

    stub = symbols["forge.backend.stub.StubBackend"]
    expected_stub = "not verified"
    if (docs / stub["stub_evidence"]).is_file():
        expected_stub = "simulated"
    assert stub["stub_execution"] == expected_stub
    assert box["stub_execution"] == expected_stub
    assert stub["backend_execution"] == "not present"
    assert "Stub execution:" in (docs / "concepts.md").read_text(encoding="utf-8")

    shape = symbols["forge.frontend.shapes.shape.Shape"]
    assert {"__add__", "__or__", "move"} <= {m["name"] for m in shape["members"]}
    assert shape["backend_execution"] == "not present"
    assert shape["example"] == "examples/join/model.py"
    if (root / "examples").exists():
        assert (docs / shape["ir_evidence"]).is_file()
