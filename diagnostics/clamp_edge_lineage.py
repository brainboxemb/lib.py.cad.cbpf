"""Diagnostic only: observe face and edge identities through the clamp history."""
import json
from pathlib import Path
from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend

source = Path("diagnostics/clamp_source.py").read_text().replace("@component\n", "")
stages = [
    ("base", "        base = self._build_block()", "base"),
    ("pad", "        body = base + self._build_top_pad()", "body"),
    ("ribs", "        body = body + self._build_side_ribs()", "body"),
    ("holes", "        body = body - front_holes", "body"),
    ("mirror_holes", "        body = body.mirror(Plane.XZ, source=front_holes)", "body"),
    ("side_groove", "        body = body - self._build_side_groove()", "body"),
    ("wrap", "        body = body - wrap_groove", "body"),
    ("mirror_wrap", "        body = body.mirror(Plane.XZ, source=wrap_groove)", "body"),
]
root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)
def query(backend, command, params):
    return backend._payload(backend._require_session().call("execute", {"command": command, "params": params}))

previous = set()
for label, end, var in stages:
    output = root / label
    output.mkdir(exist_ok=True)
    start = source.index(end) + len(end)
    stop = source.index("    def _build_block")
    model_source = source[:start] + f"\n        return {var}\n\n" + source[stop:] + "\nmodel = SplitClampBlock().build()\n"
    command = ("docker", "run", "--rm", "-i", "--network", "none", "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu", "-v", f"{root}:{root}", "--entrypoint", "solidcraft-cli", "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(forge.load_model(model_source, filename="clamp_probe.py"))
        (body,) = result.created_bodies
        faces = query(backend, "model.faces", {"body": body})["faces"]
        edges = query(backend, "model.edges", {"body": body})["edges"]
        timeline = query(backend, "document.inspect", {"bodies": "names", "timeline": "summary"})
        data = {"faces": faces, "edges": edges, "timeline": timeline, "commands": [c.to_dict() for c in backend.last_commands]}
        (output / "topology.json").write_text(json.dumps(data, indent=2))
        current = {face["name"] for face in faces}
        print("STAGE", label, "VOLUME", forge.measure()[0].volume_mm3, "ADDED", sorted(current-previous), "REMOVED", sorted(previous-current), flush=True)
        for face in faces:
            if face["name"] not in previous or label == "mirror_wrap":
                print("FACE", json.dumps({k:face.get(k) for k in ("name","exact","plane_normal","centroid","cylinder")}), flush=True)
        if label == "mirror_wrap":
            for edge in edges:
                print("EDGE", json.dumps({k:edge.get(k) for k in ("name","index","length")}), flush=True)
        previous = current
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
