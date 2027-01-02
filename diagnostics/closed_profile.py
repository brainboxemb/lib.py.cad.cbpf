"""Inspect the closed circular profile whose lower rim is not selected."""
import json
from pathlib import Path
from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend

root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)
command = ("docker", "run", "--rm", "-i", "--network", "none", "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu", "-v", f"{root}:{root}", "--entrypoint", "solidcraft-cli", "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1")
source = """
from cbpf import Circle2D, Edges, RoundedRectangle2D, Sketch
diameter_mm = 20
with Sketch("Profiles") as profile:
    outer = RoundedRectangle2D(80, 60, radius=5)
    bore = Circle2D(d=diameter_mm)
body = profile.extrude(10, profiles=[(30, 0)], name="Plate")
"""
for tail in ("model = body", "model = body.fillet(1, edges=Edges.from_profile(bore.profile))"):
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=root)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(forge.load_model(source + tail + "\n", filename="profiles.py"))
        (body,) = result.created_bodies
        for query in ("model.faces", "model.edges"):
            records = backend._payload(backend._require_session().call("execute", {"command":query, "params":{"body":body}}))
            print(tail, query, json.dumps(records), flush=True)
        print("PICKS", [cmd.to_dict() for cmd in backend.last_commands if cmd.to_dict()["command"]=="solid.fillet"], "VOLUME", forge.measure()[0].volume_mm3, flush=True)
    (root / ("fillet.json" if "fillet" in tail else "base.json")).write_text(json.dumps(backend.trace, indent=2))
