"""Diagnostic: compare the semantic hole selector against the point reference."""
import json
from pathlib import Path
from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.backend.solidcraft.edges import adjacent_faces

source = Path("diagnostics/clamp_source.py").read_text().replace("@component\n", "")
named = source.replace("        body = body - front_holes\n", '        with feature("FrontOpenings"):\n            body = body - front_holes\n')
start = named.index("            edges=[", named.index("self.hole_fillet_mm,"))
end = named.index("            ],", start) + len("            ],")
named = named[:start] + '            edges=Edges.from_operation("FrontOpenings", faces=(Faces.FRONT, Faces.BACK), include_repeated=True),' + named[end:]
root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)
def query(backend, command, params):
    return backend._payload(backend._require_session().call("execute", {"command": command, "params": params}))

observations = {}
for label, text in (("reference", source), ("semantic", named)):
    output = root / label
    output.mkdir(exist_ok=True)
    command = ("docker", "run", "--rm", "-i", "--network", "none", "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu", "-v", f"{root}:{root}", "--entrypoint", "solidcraft-cli", "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(forge.load_model(text+"\nmodel = SplitClampBlock().build()\n", filename="clamp_rim_probe.py"))
        (body,) = result.created_bodies
        faces = query(backend, "model.faces", {"body": body})["faces"]
        edges = query(backend, "model.edges", {"body": body})["edges"]
        cmds = [c.to_dict() for c in backend.last_commands]
        fillets = [c for c in cmds if c["command"] == "solid.fillet"]
        assert len(fillets) == 7
        volume = forge.measure()[0].volume_mm3
        # The sixth fillet is the hole entrance operation. Its generated
        # faces identify actual underlying face pairs independently of picks.
        blends = sorted(f["name"] for f in faces if f["name"].startswith("F21:blend("))
        assert len(blends) == 8
        data = {"volume": volume, "hole_blends": blends, "hole_picks": fillets[5]["params"]["edges"], "faces": faces, "edges": edges}
        (output / "topology.json").write_text(json.dumps(data, indent=2))
        observations[label] = data
        print(label, "VOLUME", volume, "HOLE_BLENDS", blends, "HOLE_PICKS", data["hole_picks"], flush=True)
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
assert len(observations["semantic"]["hole_picks"]) == 8
assert all(isinstance(pick, dict) for pick in observations["semantic"]["hole_picks"])
assert observations["reference"]["hole_blends"] == observations["semantic"]["hole_blends"]
assert abs(observations["reference"]["volume"] - observations["semantic"]["volume"]) < 1e-5
print("PASS: exact eight entrance blends and identical volume; no coordinate picks in hole modifier")
