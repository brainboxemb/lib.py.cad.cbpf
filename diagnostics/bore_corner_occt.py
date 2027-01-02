"""Build the same minimal solid independently in OCCT and compare the STEP."""
import json
from pathlib import Path
import cadquery as cq
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps

root = Path("diagnostic-output")
def measure(s):
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(s.wrapped, props, 1e-9, True, False)
    return props.Mass()
def box(x0,y0,z0,x1,y1,z1):
    return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,cq.Vector(x0,y0,z0))
def fillet_at(s,r,points):
    edges=[]
    for p in points:
        best=min(s.Edges(),key=lambda e:e.distance(cq.Vertex.makeVertex(*p)))
        assert best.distance(cq.Vertex.makeVertex(*p)) < 1e-5
        edges.append(best)
    return s.fillet(r,edges)
def compare(stage, reference):
    candidate = cq.importers.importStep(str(root / f"{stage}.step")).solids().val()
    assert reference.isValid() and candidate.isValid()
    row = {"stage":stage,"reference":measure(reference),"solidcraft_step":measure(candidate),"difference":measure(candidate)-measure(reference),"reference_faces":len(reference.Faces()),"step_faces":len(candidate.Faces())}
    print("OCCT_COMPARE",json.dumps(row),flush=True)
    if stage=="bore":
        local=[]
        for y0,y1 in [(-50,-40),(40,50)]:
            for x0,x1 in [(-10,0),(0,10)]:
                region=box(x0,y0,20,x1,y1,32)
                a,b=candidate.intersect(region),reference.intersect(region)
                assert a.isValid() and b.isValid()
                local.append({"box":[[x0,y0,20],[x1,y1,32]],"difference":measure(a)-measure(b)})
        print("CORNER_DIFFERENCES",json.dumps(local),flush=True)
        row["corners"]=local
    return row
s=box(-70,-50,0,70,50,140)
s=fillet_at(s,20,[(-70,0,0),(-70,0,140),(70,0,0),(70,0,140)])
s=s.cut(cq.Solid.makeCylinder(45,100,cq.Vector(0,-50,70),cq.Vector(0,1,0)),box(-4,-50,0,4,50,70)).clean()
rows=[compare("base",s)]
for name,r,pts in [
    ("outer",8,[(0,-50,140),(0,50,140)]),
    ("split",2,[(-4,0,0),(4,0,0)]),
    ("bore",2,[(45,-50,70),(45,50,70)]),
]:
    s=fillet_at(s,r,pts)
    rows.append(compare(name,s))
(root / "comparison.json").write_text(json.dumps(rows,indent=2))
cq.exporters.export(s,str(root/"occt_reference.step"))
# This diagnostic reports the existing independent tolerance, not acceptance.
assert all(abs(row["difference"])<=0.05 for row in rows), "Independent 0.05 mm³ criterion not met."
