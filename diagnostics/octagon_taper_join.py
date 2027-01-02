"""Diagnostic only: reproduce both sketches and the tapered join in SolidCraft."""
from dataclasses import asdict
import json
from math import isclose, radians, sqrt, tan
from pathlib import Path

from cbpf.forge import Forge
from cbpf.backend.solidcraft import SolidCraftBackend

root = Path("diagnostic-output").resolve() / "joined"
root.mkdir(parents=True, exist_ok=True)
command = (
    "docker", "run", "--rm", "-i", "--network", "none",
    "-e", "HOME=/tmp", "-e", "SOLIDCRAFT_GPU=cpu",
    "-v", f"{root}:{root}", "--entrypoint", "solidcraft-cli",
    "ghcr.io/brainboxemb/cad-solidcraft@sha256:94764077166e5ec3f655a3c4cf79c4078172d99cf403334a606b8c6c9f5aefb1",
)
source = """
from cbpf import *
size_mm = 100
flange_chamfer_mm = 10
flange_thickness_mm = 3
h = half(size_mm)
c = flange_chamfer_mm
flat = size_mm - 2*c
with Sketch("Mounting flange", plane=Plane.XY) as profile:
    Path2D([
        Start(-h+c,-h), Right(flat), LineBy(c,c), Up(flat),
        LineBy(-c,c), Left(flat), LineBy(-c,-c), Down(flat), Close(),
    ])
model = profile.extrude(flange_thickness_mm, name="Flange")
"""


def query(backend, command, params):
    return backend._payload(
        backend._require_session().call("execute", {"command": command, "params": params})
    )


def check(forge, backend, thickness, height, angle):
    (body,) = forge.measure()
    d = -height*tan(radians(angle))
    perimeter = 160 + 120*sqrt(2)
    k = 8*(sqrt(2)-1)
    expected = 9800*thickness+height*(8200-perimeter*d/2+k*d*d/3)
    area = 8200-perimeter*d+k*d*d
    print("JOINED", json.dumps(asdict(body)), "EXPECTED", expected, area, flush=True)
    assert body.closed
    assert isclose(body.volume_mm3, expected, abs_tol=0.05, rel_tol=0)
    assert all(isclose(v,w,abs_tol=0.01,rel_tol=0) for v,w in zip(
        body.minimum, (-50,-50,0), strict=True))
    assert all(isclose(v,w,abs_tol=0.01,rel_tol=0) for v,w in zip(
        body.maximum, (50,50,thickness+height), strict=True))
    faces = query(backend, "model.faces", {"body":body.name})["faces"]
    (top,) = [f for f in faces if f.get("plane_normal") is not None
              and isclose(f["plane_normal"][2],1,abs_tol=1e-8)
              and isclose(f["point"][2],thickness+height,abs_tol=1e-6)]
    assert isclose(top["area"],area,abs_tol=0.01,rel_tol=0)
    return asdict(body)


forge = Forge()
backend = SolidCraftBackend(command, workspace=root)
forge.configure_backend(backend)
rows = []
try:
    with forge:
        result = forge.execute(forge.load_model(source, filename="flange.py"))
        (body,) = result.created_bodies
        for name, value, unit in (("upper_height_mm",12,"mm"),("upper_taper_deg",-30,"deg")):
            query(backend,"parameters.add",{"name":name,"expression":value,"unit":unit})
        # Pick the center of the actual top face only in this direct CAD probe.
        sketch = query(backend,"sketch.create",{
            "name":"Upper housing","plane":{"face":[0,0,3],"body":body},
            "project_edges":False,
        })["sketch"]
        line = query(backend,"sketch.line",{"sketch":sketch,"closed":True,"points":[
            [-20,-50],[20,-50],[50,-20],[50,20],
            [20,50],[-20,50],[-50,20],[-50,-20],
        ]})
        curves = line["curves"]
        assert len(curves)==8
        query(backend,"sketch.finish",{})
        response = query(backend,"solid.extrude",{
            "sketch":sketch,"profiles":[{"curves":curves}],
            "distance":"upper_height_mm","direction":"positive",
            "taper":"upper_taper_deg","operation":"join","targets":[body],
        })
        print("JOIN",json.dumps(response),flush=True)
        rows.append(check(forge,backend,3,12,-30))
        forge.save(root/"model.sc")
        forge.screenshot(root/"preview.png")
        query(backend,"file.export",{"path":str(root/"model.step"),"format":"step"})
finally:
    (root/"session.json").write_text(json.dumps(backend.trace,indent=2))

fresh = Forge()
reopened = SolidCraftBackend(command, workspace=root)
fresh.configure_backend(reopened)
try:
    with fresh:
        query(reopened,"doc.open",{"path":str(root/"model.sc")})
        rows.append(check(fresh,reopened,3,12,-30))
        for name,value,thickness,height,angle in (
            ("upper_height_mm",14,3,14,-30),
            ("upper_taper_deg",-20,3,14,-20),
            ("flange_thickness_mm",4,4,14,-20),
            ("flange_thickness_mm",3,3,14,-20),
            ("upper_taper_deg",-30,3,14,-30),
            ("upper_height_mm",12,3,12,-30),
        ):
            edit = query(reopened,"parameters.change",{"name":name,"expression":value})
            print("EDIT",name,value,json.dumps(edit),flush=True)
            assert edit["errors"]==[]
            rows.append(check(fresh,reopened,thickness,height,angle))
finally:
    (root/"reopen-session.json").write_text(json.dumps(reopened.trace,indent=2))
    (root/"results.json").write_text(json.dumps(rows,indent=2))
