"""Diagnostic only: measure SolidCraft taper on the tutorial's exact upper section."""
from dataclasses import asdict
import json
from math import isclose, radians, sqrt, tan
from pathlib import Path

from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend

root = Path("diagnostic-output").resolve()
root.mkdir(exist_ok=True)
command = (
    "docker", "run", "--rm", "-i", "--network", "none",
    "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu",
    "-v", f"{root}:{root}", "--entrypoint", "solidcraft-cli",
    "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1",
)
# Create the exact profile with the existing public sketch path. The probe
# bypasses only the CBPF extrusion admission guard, never a catalog model.
source = """
from cbpf import *
size_mm = 100
chamfer_mm = 30
h = half(size_mm)
c = chamfer_mm
flat = size_mm - 2 * c
with Sketch("Upper profile", plane=Plane.XY) as profile:
    Path2D([
        Start(-h+c, -h), Right(flat), LineBy(c,c), Up(flat),
        LineBy(-c,c), Left(flat), LineBy(-c,-c), Down(flat), Close(),
    ])
model = profile
"""


def query(backend, command, params):
    return backend._payload(
        backend._require_session().call("execute", {"command": command, "params": params})
    )


def expected(height, angle, size, c):
    d = -height * tan(radians(angle))
    perimeter = 4*(size-2*c) + 4*sqrt(2)*c
    area = size*size - 2*c*c
    k = 8*(sqrt(2)-1)
    return height*(area - perimeter*d/2 + k*d*d/3), area-perimeter*d+k*d*d


def verify(forge, backend, height, angle, size, c):
    (body,) = forge.measure()
    volume, area = expected(height, angle, size, c)
    print("MEASURED", json.dumps(asdict(body)), "EXPECTED", volume, area, flush=True)
    assert body.closed
    assert isclose(body.volume_mm3, volume, abs_tol=0.05, rel_tol=0)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    (top,) = [f for f in faces if f.get("plane_normal") is not None
              and isclose(f["plane_normal"][2], 1, abs_tol=1e-8)
              and isclose(f["point"][2], height, abs_tol=1e-6)]
    assert isclose(top["area"], area, abs_tol=0.01, rel_tol=0)
    growth = max(0, height*tan(radians(angle)))
    for observed, target in zip(body.minimum, (-size/2-growth, -size/2-growth, 0), strict=True):
        assert isclose(observed, target, abs_tol=0.01, rel_tol=0)
    for observed, target in zip(body.maximum, (size/2+growth, size/2+growth, height), strict=True):
        assert isclose(observed, target, abs_tol=0.01, rel_tol=0)
    return asdict(body)


forge = Forge()
backend = SolidCraftBackend(command, workspace=root)
forge.configure_backend(backend)
rows = []
try:
    with forge:
        # Confirm actual public refusal separately from CAD behavior.
        try:
            forge.load_model(source.replace("model = profile", "model = profile.extrude(12, taper_deg=-30)"), filename="unsupported.py")
        except Exception as exc:
            print("PUBLIC_REFUSAL", type(exc).__name__, str(exc), flush=True)
        result = forge.execute(forge.load_model(source, filename="octagonal_profile.py"))
        (identity,) = result.created_sketches
        profile = query(backend, "sketch.inspect", {"sketch": identity})
        curves = [curve["id"] for curve in profile["curves"] if not curve["construction"]]
        assert len(curves) == 8
        response = query(backend, "solid.extrude", {
            "sketch": identity, "profiles": [{"curves": curves}],
            "distance": 12, "direction": "positive", "taper": -30,
            "operation": "new", "body_name": "Upper"
        })
        print("EXTRUDE", json.dumps(response), flush=True)
        rows.append(verify(forge, backend, 12, -30, 100, 30))
        forge.save(root / "model.sc")
        forge.screenshot(root / "preview.png")
        query(backend, "file.export", {"path": str(root / "model.step"), "format": "step"})
        for name, value, size, c in (
            ("chamfer_mm", 25, 100, 25),
            ("chamfer_mm", 30, 100, 30),
            ("size_mm", 110, 110, 30),
            ("size_mm", 100, 100, 30),
        ):
            edit = query(backend, "parameters.change", {"name": name, "expression": value})
            print("EDIT", name, value, json.dumps(edit), flush=True)
            assert edit["errors"] == []
            rows.append(verify(forge, backend, 12, -30, size, c))
finally:
    (root / "results.json").write_text(json.dumps(rows, indent=2))
    (root / "session.json").write_text(json.dumps(backend.trace, indent=2))
