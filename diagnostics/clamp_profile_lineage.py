"""Diagnostic only: bind original sketch curve groups to current face pairs.

This exercises the engine's exact history before proposing a public selector.
The model is deliberately unchanged. No native face IDs or XYZ picks are
used in the candidate; the original point-pick model is only the reference.
"""
import json
from pathlib import Path
from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.backend.solidcraft.edges import adjacent_faces

source = Path("diagnostics/clamp_source.py").read_text().replace("@component\n", "")
candidate = source.replace("        body = self._finish_edges(body)\n", "")
root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)

def query(backend, command, params):
    return backend._payload(backend._require_session().call("execute", {"command": command, "params": params}))

def observed_sketches(backend):
    requests, sketches, features = {}, {}, {}
    named_commands = [cmd for cmd in backend.last_commands if getattr(cmd, "semantic_names", ())]
    active = None
    for row in backend.trace:
        request = row.get("request", {})
        args = request.get("params", {}).get("arguments", {})
        if args.get("command"):
            requests[request["id"]] = args
        response = row.get("response", {})
        args = requests.get(response.get("id"))
        if not args or "result" not in response:
            continue
        command, params = args["command"], args.get("params", {})
        payload = backend._payload(response["result"])
        if command == "sketch.create":
            active = payload["sketch"]
            sketches[active] = {"name": params["name"], "groups": [], "names": {}}
        elif command == "sketch.finish":
            active = None
        elif active is not None and command.startswith("sketch."):
            curves = payload.get("curves")
            if isinstance(curves, list) and curves and all(isinstance(item, str) for item in curves):
                sketches[active]["groups"].append(curves)
                matches = [cmd for cmd in named_commands if cmd.to_dict() == args]
                if len(matches) == 1:
                    names = matches[0].semantic_names
                    sketches[active]["names"].update(zip(names, curves, strict=True))
        elif command == "solid.extrude":
            features[params["sketch"]] = payload["feature"]
    result = {item["name"]: {"feature": features[key], "groups": item["groups"], "names": item["names"]} for key, item in sketches.items() if key in features}
    print("OBSERVED_SKETCH_GROUPS", json.dumps(result), flush=True)
    return result

def prefix(feature):
    return f"F{feature}:"

def face_root(name):
    return name.split("#", 1)[0]

def observe(backend, body):
    faces = query(backend, "model.faces", {"body": body})["faces"]
    edges = query(backend, "model.edges", {"body": body})["edges"]
    records = {face["name"]: face for face in faces}
    pairs = []
    for edge in edges:
        pair = adjacent_faces(edge["name"], set(records))
        assert pair is not None, edge
        if len(pair) == 2:
            pairs.append((edge["index"], pair))
    return records, edges, pairs

def select(records, pairs, first, second, *, tangent=False):
    indices = [
        index for index, pair in pairs
        if pair & first and pair & second
    ]
    selected_pairs = [pair for index, pair in pairs if index in indices]
    inexact = sorted({n for pair in selected_pairs for n in pair if not records[n]["exact"]})
    print("PAIR_EVIDENCE", json.dumps({
        "first": sorted(first), "second": sorted(second),
        "indices": indices, "inexact_selected": inexact,
    }), flush=True)
    # A diagnostic hypothesis only: tangent chaining from exact adjacent
    # seeds can cover split pieces without selecting unverified names.
    if inexact:
        assert tangent, inexact
        indices = [index for index, pair in pairs if index in indices and all(records[n]["exact"] for n in pair)]
    assert indices
    return indices

def run_fillets(forge, backend, body, groups):
    original = groups["Open clamp profile"]
    outer, bore, slit = original["groups"]
    base = prefix(original["feature"])
    outer_roots = {base + "side:" + c for c in outer}
    bore_roots = {base + "side:" + c for c in bore}
    slit_roots = {base + "side:" + c for c in slit}
    cap_roots = {base + "top", base + "bottom"}
    pad = prefix(groups["Top pad"]["feature"])
    ribs = prefix(groups["Side ribs"]["feature"])
    holes = prefix(groups["Front holes"]["feature"])
    seam = prefix(groups["Grip seam"]["feature"])
    seam_names = groups["Grip seam"]["names"]
    lip_roots = {seam + "side:" + seam_names[name] for name in ("outer_bottom", "inner_bottom")}
    for label, radius, tangent, expected_count in (
        ("outer", 8, True, 17),
        ("split", 2, True, 2),
        ("bore", 2, True, 2),
        ("pad", 1.5, False, 4),
        ("ribs", 1.99, False, 6),
        ("holes", 1, False, 8),
        ("grooves", 1, True, 2),
    ):
        records, edges, pairs = observe(backend, body)
        def roots(wanted):
            return {name for name in records if face_root(name) in wanted}
        def sides(feature):
            return {name for name in records if face_root(name).startswith(feature + "side:")}
        def caps(feature):
            return roots({feature + "top", feature + "bottom"})
        if label == "outer":
            first, second = roots(outer_roots), roots(cap_roots)
        elif label == "split":
            first, second = roots(outer_roots), roots(slit_roots)
        elif label == "bore":
            first, second = roots(bore_roots), roots(cap_roots)
        elif label == "pad":
            first, second = sides(pad), roots({pad + "top"})
        elif label == "ribs":
            first, second = sides(ribs), caps(ribs)
        elif label == "holes":
            first, second = sides(holes), roots(cap_roots)
        else:
            first, second = roots(lip_roots), roots(outer_roots)
        indices = select(records, pairs, first, second, tangent=tangent)
        print("SEMANTIC_PICK", label, len(indices), json.dumps([e["name"] for e in edges if e["index"] in indices]), flush=True)
        if expected_count is not None:
            assert len(indices) == expected_count, (label, indices)
        applied = query(backend, "solid.fillet", {
            "body": body, "edges": [{"body": body, "index": i} for i in indices],
            "tangent_chain": tangent, "radius": radius, "fit": "exact",
        })
        print("STAGE", label, "VOLUME", forge.measure()[0].volume_mm3, "FEATURE", applied.get("feature"), flush=True)
        records, _, _ = observe(backend, body)
        (root / f"{label}-faces.json").write_text(json.dumps(list(records.values()), indent=2))

results = {}
for label, text in (("reference", source), ("candidate", candidate)):
    output = root / label
    output.mkdir(exist_ok=True)
    command = ("docker", "run", "--rm", "-i", "--network", "none", "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu", "-v", f"{root}:{root}", "--entrypoint", "solidcraft-cli", "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(forge.load_model(text+"\nmodel = SplitClampBlock().build()\n", filename="clamp_profile_probe.py"))
        (body,) = result.created_bodies
        if label == "candidate":
            run_fillets(forge, backend, body, observed_sketches(backend))
        records, edges, pairs = observe(backend, body)
        volume = forge.measure()[0].volume_mm3
        signatures = sorted((round(f["area"], 5), tuple(round(v, 5) for v in f["centroid"])) for f in records.values())
        results[label] = {"volume": volume, "signatures": signatures}
        print(label, "VOLUME", volume, "FACE_COUNT", len(records), flush=True)
        forge.save(output / "model.sc")
        query(backend, "file.export", {"path": str(output / "model.step"), "format": "step"})
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
(root / "comparison.json").write_text(json.dumps(results, indent=2))
assert abs(results["reference"]["volume"] - results["candidate"]["volume"]) < 1e-5
assert results["reference"]["signatures"] == results["candidate"]["signatures"]
print("PASS: original source curve groups and current face pairs reproduce all seven fillet groups")
