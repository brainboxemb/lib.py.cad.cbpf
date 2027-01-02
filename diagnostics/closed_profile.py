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
for label,extent in (("positive","10"), ("negative","-10"), ("symmetric","10, dir=Direction.BOTH"), ("asymmetric","(-3, 7)")):
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=root)
    forge.configure_backend(backend)
    with forge:
        model = source.replace("Circle2D, Edges", "Circle2D, Direction, Edges").replace("extrude(10,", f"extrude({extent},")
        result = forge.execute(forge.load_model(model + "model = body\n", filename="profiles.py"))
        (body,) = result.created_bodies
        records = backend._payload(backend._require_session().call("execute", {"command":"model.faces", "params":{"body":body}}))
        print(label, "CAPS", json.dumps([{"name":f["name"],"normal":f["plane_normal"],"centroid":f["centroid"]} for f in records["faces"] if f["name"].split(":")[-1] in ("start","top","bottom")]), flush=True)
    (root / f"{label}.json").write_text(json.dumps(backend.trace, indent=2))
