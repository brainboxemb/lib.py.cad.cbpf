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
        text = Path(f"diagnostics/clamp_{label}.py").read_text()
        result = forge.execute(forge.load_model(text+"\nmodel = SplitClampBlock()\n", filename="clamp.py"))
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
        saved = output / "model.sc"
        forge.save(saved)
        edits = {}
        for parameter, value in (
            ("pad_height_mm", 3), ("rib_diameter_mm", 6), ("split_width_mm", 10),
            ("front_hole_diameter_mm", 14), ("front_hole_depth_mm", 4),
            ("rib_pitch_mm", 12), ("front_hole_pitch_mm", 96),
            ("groove_span_mm", 60), ("groove_depth_mm", 4),
        ):
            try:
                def query(name, params):
                    return backend._payload(backend._require_session().call("execute", {"command": name, "params": params}))
                query("doc.open", {"path": str(saved)})
                response = query("parameters.change", {"name": parameter, "expression": value})
                assert response["errors"] == [], response
                (edited,) = forge.measure()
                edited_faces = query("model.faces", {"body":edited.name})["faces"]
                assert edited.closed
                edits[parameter] = {"volume":edited.volume_mm3, "minimum":edited.minimum, "maximum":edited.maximum,
                                    "signatures":sorted((round(f["area"],5),tuple(round(v,5) for v in f["centroid"])) for f in edited_faces)}
                print(label, "EDIT", parameter, value, edited.volume_mm3, "FACES", len(edited_faces), flush=True)
            except Exception as exc:
                edits[parameter] = {"error": str(exc)}
                print(label, "EDIT_ERROR", parameter, str(exc), flush=True)
        results[label]["edits"] = edits
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
(root / "comparison.json").write_text(json.dumps(results,indent=2))
assert abs(results["reference"]["volume"]-results["candidate"]["volume"]) < 1e-5
assert results["reference"]["signatures"] == results["candidate"]["signatures"]
for parameter, expected in results["reference"]["edits"].items():
    observed = results["candidate"]["edits"][parameter]
    assert "error" not in observed, (parameter, observed)
    assert "error" not in expected, (parameter, expected)
    assert abs(expected["volume"] - observed["volume"]) < 1e-5, parameter
    assert expected["minimum"] == observed["minimum"] and expected["maximum"] == observed["maximum"], parameter
    assert expected["signatures"] == observed["signatures"], parameter
print("PASS: public component and all nine saved edits reproduce all seven fillet groups")
# This differential test does not qualify the independent catalog volume.

