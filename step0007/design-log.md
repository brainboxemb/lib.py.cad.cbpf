# Step0007 design log — Heterogeneous primitives

Status: candidate. [Approved change 0023](../docs/changes/0023-heterogeneous-primitives.md).

## Accepted decisions

- Axis and Vector are shared neutral geometric values. Axis retains
  uppercase tokens; Vector retains authored magnitude and normalizes
  only for direction use. Zero is a valid vector, not a valid axis.
- Common ShapeIR and ordered Boolean plan remain. CylinderIR and SphereIR
  carry specific dimensions; direct typed commands map native geometry.
- Engine, session and connector remain unchanged.
- Approved S7-only correction: preserve authored union grouping during
  native lowering. For a + (b + c), realize b, join c, then join a;
  a + b + c still realizes a, joins b, then c. Two composite operands
  are realized separately before combining. Union is commutative, so a
  completed right subtree can serve as native target when the left
  operand is primitive. Cut and intersection keep their operand order.
  The native target/history may differ from S6; public API and IR do not
  change. This correction is not applied retroactively to S0–S6.

## Temporary limitations and follow-up

| ID | Limitation | Review trigger |
| --- | --- | --- |
| S6-L01 | Single surviving native body and preserved target identity | [#44](https://github.com/brainboxemb/lib.py.cad.forge.DEV/issues/44), before independent objects and Components |
| S6-L03 | Placement is geometric, not an authored history feature | Anchor/face/history proofs |
| S7-L01 | No angle constructors, rotation, AxisLine or topology-selected axes | Concrete transform, revolve or pattern use case |
| S7-L02 | No explicit anchors; centered origin only | Anchor review |

S6-L02 (Box only) is addressed by this candidate; closure requires qualification.

## Qualification observations

Native and scripted qualification pending. No claim of production parity.

## Compatibility with production Forge

Source baseline: brainboxemb/lib.py.solidcraft.forge main at
b115b13ae7164dcbda48ee6910bd019b5c330fa3, frontend/primitives.py,
frontend/selectors.py and public __init__.py.

| Contract | S7 vs production | Status |
| --- | --- | --- |
| Cylinder(d=, h=), Sphere(radius), centered default | Same usage and geometry | Preserve |
| Axis.X/Y/Z and uppercase string axis | Same values and meanings | Preserve |
| Cylinder axis=Vector(x,y,z) | New public Vector and arbitrary primitive direction; old Cylinder only accepts principal axes | Extension |
| Cylinder/Sphere/Box anchor= | Old Forge supports it; S7 does not | Deferred compatibility gap, anchor review |
| Box(thickness=...) | Old keyword is thickness, DEV uses height since S1 | Existing signature incompatibility, not introduced in S7; review before migration |
| AxisLine, patterns, revolve, transform, occurrence rotation | Old APIs exist; DEV does not yet expose them | Deferred, not removed from production |
| Vector angle constructors, rotate, Euler angles | Not selected | Deferred until actual use case |

Do not claim full source compatibility. Package name differs (forge vs
scpf), and production remains untouched. S7 preserves S6's accepted
public contracts and extends them. Record the comparison in each new
snapshot's design log, distinguishing additions, preserved contracts,
deferred gaps and actual breaking changes.
