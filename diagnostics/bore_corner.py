"""Reproduce the corner treatment with only the base and three fillets."""
import json
from pathlib import Path
from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend

source = Path("diagnostics/clamp_source.py").read_text().replace("@component\n", "")
begin = source.index("        base = self._build_block()")
end = source.index("    def _build_block")
base_source = source[:begin] + "        return self._build_block()\n\n" + source[end:]
root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)
command = ("docker", "run", "--rm", "-i", "--network", "none", "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu", "-v", f"{root}:{root}", "-v", f"{Path('runtime080').resolve()}:/opt/solidcraft:ro", "-e", "SOLIDCRAFT_VERSION=0.80.0", "--entrypoint", "solidcraft-cli", "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1")
def query(backend, command, params):
    return backend._payload(backend._require_session().call("execute", {"command": command, "params": params}))

forge = Forge()
backend = SolidCraftBackend(command, workspace=root)
forge.configure_backend(backend)
rows = []
with forge:
    result = forge.execute(forge.load_model(base_source + "\nmodel = SplitClampBlock().build()\n", filename="bore_corner.py"))
    (body,) = result.created_bodies
    for label, radius, points in (
        ("base", None, None),
        ("outer", 8, [(0, -50, 140), (0, 50, 140)]),
        ("split", 2, [(-4, 0, 0), (4, 0, 0)]),
        ("bore", 2, [(45, -50, 70), (45, 50, 70)]),
    ):
        if points:
            query(backend, "solid.fillet", {"body": body, "edges": points, "radius": radius, "fit": "exact", "tangent_chain": True})
        faces = query(backend, "model.faces", {"body": body})["faces"]
        row = {"stage": label, "volume": forge.measure()[0].volume_mm3, "faces": len(faces)}
        rows.append(row)
        print("SOLIDCRAFT", json.dumps(row), flush=True)
        query(backend, "file.export", {"path": str(root / f"{label}.step"), "format": "step"})
    forge.save(root / "model.sc")
(root / "solidcraft.json").write_text(json.dumps(rows, indent=2))
(root / "session.json").write_text(json.dumps(backend.trace, indent=2))
