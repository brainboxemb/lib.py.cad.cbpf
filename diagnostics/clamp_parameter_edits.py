"""Compare saved dimension/count edits with a fresh public model.

This tests regeneration, not independent dimensional acceptance.
"""
import json
from math import isclose
from pathlib import Path
import re
import shutil

from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend


root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)
source = Path("diagnostics/clamp_candidate.py").read_text()
cases = (
    ("width_mm", 144),
    ("height_mm", 144),
    ("depth_mm", 104),
    ("rib_count", 2),
    ("rib_count", 4),
)
command = (
    "docker", "run", "--rm", "-i", "--network", "none",
    "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu",
    "-v", f"{root}:{root}", "-v", f"{Path('runtime080').resolve()}:/opt/solidcraft:ro",
    "-e", "SOLIDCRAFT_VERSION=0.80.0", "--entrypoint", "solidcraft-cli",
    "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1",
)


def snapshot(forge, backend):
    (body,) = forge.measure()
    assert body.closed
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    return {
        "volume": body.volume_mm3,
        "minimum": body.minimum,
        "maximum": body.maximum,
        "face_count": len(faces),
        "signatures": sorted(
            (round(face["area"], 5), tuple(round(v, 5) for v in face["centroid"]))
            for face in faces
        ),
    }


def same_bounds(first, second):
    # Compare floating-point coordinates, not binary representations of
    # identical geometry. This is far stricter than the catalog tolerance.
    return all(
        isclose(a, b, abs_tol=1e-9, rel_tol=0)
        for key in ("minimum", "maximum")
        for a, b in zip(first[key], second[key], strict=True)
    )


def query(backend, name, params):
    return backend._payload(
        backend._require_session().call("execute", {"command": name, "params": params})
    )


def session(label, action):
    output = root / label
    output.mkdir(exist_ok=True)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    try:
        with forge:
            return action(forge, backend)
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def build(forge, backend, text):
    forge.execute(forge.load_model(text + "\nmodel = SplitClampBlock()\n", filename="clamp.py"))
    picks = [
        item.to_dict()["params"]["edges"]
        for item in backend.last_commands
        if item.to_dict()["command"] == "solid.fillet"
    ]
    assert len(picks) == 7
    assert all(isinstance(item, dict) for group in picks for item in group)
    result = snapshot(forge, backend)
    result["fillet_seed_counts"] = [len(group) for group in picks]
    return result


saved = root / "nominal" / "model.sc"


def nominal(forge, backend):
    result = build(forge, backend, source)
    forge.save(saved)
    return result


def edited(forge, backend, parameter, value):
    local = root / f"{parameter}_{value}_saved" / "model.sc"
    shutil.copy2(saved, local)
    query(backend, "doc.open", {"path": str(local)})
    response = query(backend, "parameters.change", {"name": parameter, "expression": value})
    assert response["errors"] == [], response
    result = snapshot(forge, backend)
    if parameter == "rib_count":
        restore = query(
            backend, "parameters.change", {"name": parameter, "expression": 3}
        )
        assert restore["errors"] == [], restore
        result["restored"] = snapshot(forge, backend)
    return result


results = {"nominal": session("nominal", nominal), "edits": {}}
assert results["nominal"]["fillet_seed_counts"] == [17, 2, 2, 4, 6, 8, 2]
for parameter, value in cases:
    label = f"{parameter}_{value}"
    changed, count = re.subn(
        rf"(?m)^(    {parameter} = )[^\n]+$", rf"\g<1>{value}", source
    )
    assert count == 1
    observed = {}
    for kind, action in (
        ("fresh", lambda forge, backend: build(forge, backend, changed)),
        ("saved", lambda forge, backend: edited(forge, backend, parameter, value)),
    ):
        try:
            observed[kind] = session(f"{label}_{kind}", action)
        except Exception as exc:
            observed[kind] = {"error": str(exc)}
    fresh, saved_edit = observed["fresh"], observed["saved"]
    same = False
    if "error" not in fresh and "error" not in saved_edit:
        same = (
            abs(fresh["volume"] - saved_edit["volume"]) < 1e-5
            and same_bounds(fresh, saved_edit)
            and fresh["signatures"] == saved_edit["signatures"]
        )
        if parameter == "rib_count":
            original = results["nominal"]
            restored = saved_edit["restored"]
            same = (
                same
                and fresh["fillet_seed_counts"][4] == 2 * value
                and abs(restored["volume"] - original["volume"]) < 1e-5
                and same_bounds(restored, original)
                and restored["signatures"] == original["signatures"]
            )
    observed["matches_fresh"] = same
    results["edits"][label] = observed
    print(
        label, "MATCH", same,
        "FRESH", {k: v for k, v in fresh.items() if k != "signatures"},
        "SAVED", {k: v for k, v in saved_edit.items() if k not in ("signatures", "restored")},
        flush=True,
    )
(root / "comparison.json").write_text(json.dumps(results, indent=2))
assert all(item["matches_fresh"] for item in results["edits"].values())
