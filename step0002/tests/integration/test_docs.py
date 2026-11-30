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
        "forge.Model",
        "forge.ForgeError",
        "forge.ir.BoxIR",
        "forge.ir.ModelIR",
        "forge.forge.Forge",
    }
    engine = symbols["forge.forge.Forge"]
    assert any(
        "load_model(path: Path) -> ModelIR" == m["signature"] for m in engine["members"]
    )
    box = symbols["forge.Box"]
    assert box["concept"] == "primitives.box"
    assert box["backend_execution"] in {"not verified", "observed"}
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
