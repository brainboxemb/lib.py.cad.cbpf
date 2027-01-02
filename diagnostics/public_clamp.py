"""Compare the public semantic model with the previous coordinate reference."""
import json
from pathlib import Path
from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend

root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)
results = {}
for label in ("reference", "candidate"):
    output = root / label
    output.mkdir(exist_ok=True)
    command = ("docker", "run", "--rm", "-i", "--network", "none", "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu", "-v", f"{root}:{root}", "--entrypoint", "solidcraft-cli", "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        text = Path(f"diagnostics/clamp_{label}.py").read_text().replace("@component\n", "")
        result = forge.execute(forge.load_model(text+"\nmodel = SplitClampBlock().build()\n", filename="clamp.py"))
        (body,) = result.created_bodies
        faces = backend._payload(backend._require_session().call("execute", {"command":"model.faces", "params":{"body":body}}))["faces"]
        volume = forge.measure()[0].volume_mm3
        signatures = sorted((round(f["area"], 5), tuple(round(v, 5) for v in f["centroid"])) for f in faces)
        picks = [cmd.to_dict()["params"]["edges"] for cmd in backend.last_commands if cmd.to_dict()["command"]=="solid.fillet"]
        print(label, "VOLUME", volume, "FACE_COUNT", len(faces), "FILLET_PICKS", picks, flush=True)
        if label == "candidate":
            assert [len(p) for p in picks] == [17, 2, 2, 4, 6, 8, 2]
            assert all(isinstance(item, dict) for group in picks for item in group)
        results[label] = {"volume":volume,"signatures":signatures}
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
(root / "comparison.json").write_text(json.dumps(results,indent=2))
assert abs(results["reference"]["volume"]-results["candidate"]["volume"]) < 1e-5
assert results["reference"]["signatures"] == results["candidate"]["signatures"]
print("PASS: public semantic selectors reproduce all seven fillet groups")
