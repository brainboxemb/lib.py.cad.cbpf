"""Diagnostic only: observe the exact topology before and after each tutorial fillet.

The original fixed-point candidate is used only as a reference to identify
the affected geometry, not as the proposed catalog implementation.
"""
import ast
import json
from pathlib import Path
from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.backend.solidcraft.edges import adjacent_faces

source = Path("diagnostics/clamp_source.py").read_text().replace("@component\n", "")
tree = ast.parse(source)
(cls,) = [node for node in tree.body if isinstance(node, ast.ClassDef)]
(finish,) = [node for node in cls.body if isinstance(node, ast.FunctionDef) and node.name == "_finish_edges"]
lines = source.splitlines(keepends=True)
statements = [node for node in finish.body if isinstance(node, (ast.Assign, ast.Return))]
labels = ("outer", "split", "bore", "pad", "ribs", "holes", "grooves")
assert len(statements) == len(labels)
root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)

def query(backend, command, params):
    return backend._payload(backend._require_session().call("execute", {"command": command, "params": params}))

previous = {}
for count, label in enumerate(("before", *labels)):
    output = root / label
    output.mkdir(exist_ok=True)
    prefix = "".join(lines[:finish.body[0].end_lineno])
    if count:
        for node in statements[:count]:
            prefix += "".join(lines[node.lineno-1:node.end_lineno])
    if count < len(labels):
        prefix += "        return body\n"
    model_source = prefix + "\nmodel = SplitClampBlock().build()\n"
    command = ("docker", "run", "--rm", "-i", "--network", "none", "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu", "-v", f"{root}:{root}", "--entrypoint", "solidcraft-cli", "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(forge.load_model(model_source, filename="clamp_fillet_probe.py"))
        (body,) = result.created_bodies
        faces = query(backend, "model.faces", {"body": body})["faces"]
        edges = query(backend, "model.edges", {"body": body})["edges"]
        timeline = query(backend, "document.inspect", {"bodies": "names", "timeline": "summary"})
        data = {"faces": faces, "edges": edges, "timeline": timeline, "commands": [c.to_dict() for c in backend.last_commands]}
        (output / "topology.json").write_text(json.dumps(data, indent=2))
        current = {face["name"]: face for face in faces}
        names = set(current)
        added = names - previous.keys()
        removed = previous.keys() - names
        print("STAGE", label, "VOLUME", forge.measure()[0].volume_mm3, "ADDED", sorted(added), "REMOVED", sorted(removed), flush=True)
        for face in faces:
            if face["name"] in added:
                print("FACE", json.dumps({k:face.get(k) for k in ("name","exact","plane_normal","centroid","cylinder","area")}), flush=True)
        for edge in edges:
            pair = adjacent_faces(edge["name"], names)
            if label == "before" or (pair and pair & added):
                print("EDGE", json.dumps({k:edge.get(k) for k in ("name","index","length")}), flush=True)
        if label == "before":
            requests = {}
            for row in backend.trace:
                request = row.get("request", {})
                args = request.get("params", {}).get("arguments", {})
                if args.get("command", "").startswith("sketch."):
                    requests[request["id"]] = args
                response = row.get("response", {})
                args = requests.get(response.get("id"))
                if args and "result" in response:
                    payload = backend._payload(response["result"])
                    if isinstance(payload.get("curves"), list) and all(isinstance(item, str) for item in payload["curves"]):
                        print("CURVE_GROUP", args["command"], json.dumps(payload["curves"]), flush=True)
            for identity in result.created_sketches[:3]:
                sketch = query(backend, "sketch.inspect", {"sketch": identity})
                print("SKETCH", identity, json.dumps([{"id": c["id"], "type": c["type"], "construction": c.get("construction", False)} for c in sketch["curves"]]), flush=True)
        if label in ("before", "holes", "grooves"):
            for edge in edges:
                pair = adjacent_faces(edge["name"], names)
                if pair and any(n.startswith("F14:") for n in pair):
                    print("WRAP_EDGE", label, json.dumps({k: edge.get(k) for k in ("name", "index", "length", "start", "end")}), flush=True)
        previous = current
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
