"""Diagnostic: compare named join and cut rims against the original clamp."""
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
named = named.replace(
    "        body = base + self._build_top_pad()\n",
    '        pad_tool = self._build_top_pad()\n        with feature("TopPad"):\n            body = base + pad_tool\n',
).replace(
    "        body = body + self._build_side_ribs()\n",
    '        rib_tool = self._build_side_ribs()\n        with feature("SideRibs"):\n            body = body + rib_tool\n',
)
named = named.replace(
    "            edges=[(0, -8, 142)],\n            tangent_chain=True,",
    '            edges=Edges.from_operation("TopPad", faces=(Faces.TOP,)),',
)
start = named.index("            edges=[", named.index("self.rib_fillet_mm,"))
end = named.index("            ],", start) + len("            ],")
named = named[:start] + '            edges=Edges.from_operation("SideRibs", faces=(Faces.FRONT, Faces.BACK)),' + named[end:]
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
        picks = [fillets[i]["params"]["edges"] for i in (3, 4, 5)]
        signatures = sorted(
            (
                round(f["area"], 5),
                tuple(round(v, 5) for v in f["centroid"]),
            )
            for f in faces
        )
        data = {"volume": volume, "picks": picks, "signatures": signatures, "faces": faces, "edges": edges}
        (output / "topology.json").write_text(json.dumps(data, indent=2))
        observations[label] = data
        print(label, "VOLUME", volume, "PICKS", picks, "FACE_COUNT", len(faces), flush=True)
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
assert [len(group) for group in observations["semantic"]["picks"]] == [4, 6, 8]
assert all(isinstance(pick, dict) for group in observations["semantic"]["picks"] for pick in group)
assert abs(observations["reference"]["volume"] - observations["semantic"]["volume"]) < 1e-5
assert observations["reference"]["signatures"] == observations["semantic"]["signatures"]
print("PASS: same volume and face area/centroid signatures; no coordinates in pad, rib and hole rim modifiers")
