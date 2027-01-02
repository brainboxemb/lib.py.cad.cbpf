"""Verify the actual class-based catalog candidate against analytic geometry."""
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
source = Path("diagnostics/honeycomb_grille.py").read_text()+"\nmodel = HoneycombGrille()\n"
nominal = {
    "size_mm":100, "flange_chamfer_mm":10, "flange_thickness_mm":3,
    "upper_chamfer_mm":30, "upper_height_mm":12, "upper_taper_deg":-30,
}
rows = []


def query(backend, command, params):
    return backend._payload(
        backend._require_session().call("execute", {"command": command, "params": params})
    )


def check(forge, backend, dimensions):
    size, flange, thickness, c, height, angle = dimensions.values()
    d = height*tan(radians(angle))
    perimeter = 4*(size-2*c)+4*sqrt(2)*c
    area = size**2-2*c*c
    k = 8*(sqrt(2)-1)
    expected = thickness*(size**2-2*flange**2)+height*(area+perimeter*d/2+k*d*d/3)
    (body,) = forge.measure()
    print("HOUSING", json.dumps(dimensions), json.dumps(asdict(body)),
          "EXPECTED", expected, flush=True)
    assert body.closed
    assert isclose(body.volume_mm3, expected, abs_tol=0.05, rel_tol=0)
    for observed, target in zip(body.minimum,(-size/2,-size/2,0),strict=True):
        assert isclose(observed,target,abs_tol=0.01,rel_tol=0)
    for observed, target in zip(body.maximum,(size/2,size/2,thickness+height),strict=True):
        assert isclose(observed,target,abs_tol=0.01,rel_tol=0)
    faces = query(backend,"model.faces",{"body":body.name})["faces"]
    (top,) = [face for face in faces if face.get("plane_normal") is not None
              and isclose(face["plane_normal"][2],1,abs_tol=1e-8)
              and isclose(face["point"][2],thickness+height,abs_tol=1e-5)]
    assert isclose(top["area"],area+perimeter*d+k*d*d,abs_tol=0.01,rel_tol=0)
    rows.append({"parameters":dict(dimensions),"body":asdict(body),"expected":expected,
                 "top_area":top["area"]})


forge = Forge()
backend = SolidCraftBackend(command, workspace=root)
forge.configure_backend(backend)
try:
    with forge:
        forge.execute(forge.load_model(source,filename="honeycomb_grille.py"))
        commands = [item.to_dict() for item in backend.last_commands]
        print("COMMANDS", json.dumps([item["command"] for item in commands]), flush=True)
        extrusions = [item["params"] for item in commands if item["command"]=="solid.extrude"]
        assert len(extrusions)==2
        assert extrusions[1]["operation"]=="join"
        assert extrusions[1]["taper"]=="upper_taper_deg"
        assert not any(item["command"] in ("solid.loft","solid.combine") for item in commands)
        check(forge,backend,nominal)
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
        check(fresh,reopened,nominal)
        for name,value in zip(nominal,(110,12,4,25,14,-20),strict=True):
            for target in (value,nominal[name]):
                edit = query(reopened,"parameters.change",{"name":name,"expression":target})
                assert edit["errors"]==[],edit
                check(fresh,reopened,{**nominal,name:target})
finally:
    (root/"reopen-session.json").write_text(json.dumps(reopened.trace,indent=2))
    (root/"results.json").write_text(json.dumps(rows,indent=2))
