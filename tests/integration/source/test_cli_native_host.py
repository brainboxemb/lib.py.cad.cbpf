"""SolidCraft CLI composition policy without launching a CAD process."""

import json
import os
import sys
from pathlib import Path

from cbpf import __main__ as cli
from cbpf.backend import solidcraft
from cbpf.forge import Forge

STEP = Path(__file__).resolve().parents[3]


def test_cli_captures_host_paths_before_model_execution(tmp_path, monkeypatch, capsys):
    """Given: Trusted environment roots and model code that changes the environment.
    When: The CLI executes with a recorded connector instead of a CAD process.
    Then: Only the original trusted roots are passed to SolidCraft connector startup.
    """
    key = "CBPF_SOLIDCRAFT_ALLOWED_PATHS"
    roots = (str(tmp_path / "fonts"), str(tmp_path / "more fonts"))
    monkeypatch.setenv(key, os.pathsep.join(roots))
    model = tmp_path / "model.py"
    model.write_text("from cbpf import Box\nmodel = Box(60,40,10)\n")
    exchanges = json.loads((STEP / "examples/connector-fixture.json").read_text())
    observed = []
    original = Forge.load_file_model

    def load(forge, path):
        monkeypatch.setenv(key, str(tmp_path / "untrusted"))
        return original(forge, path)

    def connector(command, workspace, *, allowed_paths):
        observed.append((command, workspace, allowed_paths))
        return solidcraft.StubConnector(exchanges)

    monkeypatch.setattr(Forge, "load_file_model", load)
    monkeypatch.setattr(solidcraft, "SolidCraftConnector", connector)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "cbpf",
            str(model),
            "--backend",
            "solidcraft",
            "--workspace",
            str(tmp_path),
            "--error-format",
            "json",
        ],
    )
    cli.main()
    assert observed == [(("solidcraft-cli",), tmp_path.resolve(), roots)]
    assert json.loads(capsys.readouterr().out)["created_bodies"] == ["FixtureBody"]
