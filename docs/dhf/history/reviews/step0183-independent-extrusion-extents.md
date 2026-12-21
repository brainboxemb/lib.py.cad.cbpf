# S183 — Independent extrusion extents

**Completed:** 16 December 2026  
**Delivery:** accepted on DEV; permanent qualification and immutable archive verified  
**Implementation:** [PR #1114](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1114) · [Change 0452](../../changes/0452-independent-extrusion-extents.md)  
**Baseline:** SolidCraft 0.61.0, Docker v0.3.14

## 1. Executive summary

A model author can now specify the two sides of an extrusion independently,
including editable lengths that initially equal zero. A sketch can also
terminate at reusable parallel construction planes, start at an offset or
reference plane, or stop at the next body. Through-all cuts can combine an
open side with a finite or reference-based side without creating an infinite
standalone solid.

Previously the scalar and symmetric forms were sufficient for a fixed
thickness, but did not express all these independent driving relationships.
S183 retains those forms and adds the missing intent within the existing
extrusion implementation. Existing source does not require migration.

All five permanent gates passed, including 955 SolidCraft cases. The
accepted source and immutable snapshot have no changed files. Extended
qualification independently passed four additional cases. The step does
not add arbitrary body-face termination, dynamic Boolean participants,
a new solver, runtime upgrade or MAIN promotion.

## 2. Modeling with independent endpoints

An extrusion is measured along the sketch normal. On Plane.XY this is
the Z direction. The existing scalar and symmetric forms are unchanged:

| Expression | Resulting interval (mm) |
| --- | --- |
| extrude(10) | 0 to 10 |
| extrude(-10) | -10 to 0 |
| extrude(10, dir=Direction.BOTH) | -5 to 5 |
| extrude((-2, 8)) | -2 to 8 |

The last form now accepts independently authored scalar expressions.

~~~python
from cbpf import Circle2D, Parameter, Sketch

back_mm = Parameter("back_mm", 4)
front_mm = Parameter("front_mm", 20)
with Sketch("Profile") as sketch:
    Circle2D(d=10)
model = sketch.extrude((-back_mm, front_mm), name="Cylinder")
~~~

The lower bound is signed, so increasing back_mm extends the negative
side rather than translating the entire solid. For this 10 mm diameter
cylinder the independent expectation is V = 25 × pi × (front_mm + back_mm).

| Parameter state (back, front) | Z bounds (mm) | Volume (mm³, approximate) |
| --- | --- | ---: |
| 4, 20 | -4 to 20 | 1884.96 |
| 0, 20 | 0 to 20 | 1570.80 |
| 0, 30 | 0 to 30 | 2356.19 |
| 7, 30 | -7 to 30 | 2905.97 |
| 7, 20 | -7 to 20 | 2120.58 |

These are the independent expectations of the public saved-edit test,
not rounded measurement exports. The test checks bounds and volume at
each state, including after reopening the model. Zero is finite and
does not remove the authored parameter. Both sides cannot initially
be zero for a finite extrusion.

The same signed finite pair is available directly on Shape2D.
Reference ends, open sides and shifted starts are Sketch features.

## 3. Reference-based modeling and material scope

### Terminating at a reusable plane

~~~python
from cbpf import Circle2D, Parameter, Plane, Sketch, ToObject

reach_mm = Parameter("reach_mm", 30)
upper = Plane.XY.move(z=reach_mm)
with Sketch("Profile") as sketch:
    Circle2D(d=10)
model = sketch.extrude((0, ToObject(upper)))
~~~

The plane remains a reference rather than a sampled distance. Editing
reach_mm to 40 moves the end from Z=30 to Z=40. A ToObject offset is
measured along the travel direction of that side: a positive offset
on the negative side extends farther in the negative direction.
Both sides may independently reference parallel reusable planes.

### Start controls

For a sketch on Z=0, extrude(10, start_offset=3) spans Z=3 to 13.
A symmetric total thickness of 10 with the same offset spans -2 to 8.
A finite extrusion with from_object on a plane at Z=20, offset 3 and
length 10 spans 23 to 33. The offset and distance remain independent.

### Open sides and To Next

| Form | Meaning and limit |
| --- | --- |
| (None, finite) | Negative side open, positive side finite |
| (negative, None) | Negative side finite, positive side open |
| (None, None) | Both sides open |
| through_all=True | Existing through-cut form; unchanged |
| to_next=True | One-sided stop at the next eligible earlier body; no explicit distance |

Open sides are cutting tools for the exact support body. They are not
standalone solids or general Boolean operands. A finite zero is distinct
from None. To Next can create a standalone solid or cut an exact receiver;
it cannot implicitly join a stopping body.

In the measured To Next example, two independent 20 × 20 × 2 mm slabs
stop a 10 mm diameter extrusion. When the nearer slab moves from Z=20
to Z=50, the extrusion instead stops at the other slab at Z=40.
Moving the first slab back to Z=10 makes it the stop again. Both slabs
remain independent closed bodies with volume 800 mm³ each.

The plane-based Join test similarly retains an independent stopping slab:
a 40 × 40 × 10 mm base gains a cylindrical boss up to an editable plane
without consuming the slab at that plane. This is explicit receiver
ownership, not automatic participant selection.

## 4. Implementation and architecture

The accepted comparison 022d1739 to ef0fb26c contains 38 changed files,
2,116 additions and 48 deletions, including design, tests and documentation.
It preserves the existing extrusion operation family.

| Responsibility | Actual implementation |
| --- | --- |
| Public authoring | Shared frontend/extrusion.py normalizes extent values for Shape2D and Sketch. ToObject exposes a small reference/offset value. |
| Neutral intent | Existing ExtrudeIR retains independent bounds, reference ends and start controls; scalar traversal retains their parameter dependencies. |
| Translation | Existing ExtrudeTranslator maps finite sides, open sides and reference ends into the existing command. |
| Reference binding | Existing execution plane-reference owner resolves reusable planes; no coordinate sampling fallback or new reference registry. |
| Material application | Existing exact receiver and face extrusion emitter handle applied cuts and joins; standard/construction plane binding reuses that emitter. |
| Downstream contracts | Existing finite-only datum, sheet, lettering, draft and pattern consumers retain their explicit restrictions. |

The primary-side selection is significant: when only one side is open,
that side is emitted as primary. Direct experiments showed that using
a zero-initial finite primary with secondary Through All could select
the wrong direction. The accepted implementation retains the finite
expression as the opposite side and tests both primary orientations.

No second extrusion executor, material ledger or backend-dependent
frontend contract was added. This is a functional extension after the
architecture program, not another architecture correction. The actual
source paths and restrictions are recorded in Change 0452.

## 5. Verification and geometric evidence

The 18 new SolidCraft cases consist of 16 neutral adapter cases and two
public-source cases. They use independent analytic expectations, actual
closed bodies, bounds and feature identities rather than merely checking
that the command succeeds.

| Scenario | Cases | Independent checks |
| --- | ---: | --- |
| Finite sides | 3 | Both sides editable, zero initial or after edit, cylinder volume and bounds |
| Reference ends and starts | 5 | Positive, negative, both ends, From Object and symmetric offset; actual plane IDs |
| Exact support open interval | 2 | Mixed finite/open or both open; stock height and finite side edits |
| To Next | 1 | Changing nearest slab; both independent slabs retained |
| Reference Join | 1 | Explicit stock grows, separate stop retains bounds and volume |
| Additional receiver cuts | 4 | Outward-open, mixed reference/open, To Next and plane-limited cut; independent axial witnesses |
| Public Python source | 2 | Signed and reference endpoints, parameter reachability, saved edit and reopen |
| **Total** | **18** | **All passed** |

For the exact-receiver tests the stock is 40 × 40 mm in section, with a
10 mm diameter bore. The remaining volume is 1600 × stock_height minus
25 × pi × cut_depth. A through cut uses the full stock height. A
finite/reference-limited cut uses the independent specified depth.
Witness bodies must remain closed with their original volume and,
where tested, original bounds. The feature ID remains unchanged.

The frontend and neutral translation tests additionally refuse conflicting
extent modes, invalid signs, both-zero finite bounds, open sides without
the exact support, incorrect receivers and implicit To Next joins.
The source tests exercise both direct profiles and Sketch. The two
public saved-model cases are representative, not a claim that every
adapter case was repeated through public authoring.

Test sources:
[adapter replay](../../../../tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py),
[public replay](../../../../tests/integration/forge/test_public_independent_extrusion_extents.py),
[frontend](../../../../tests/unit/frontend/test_independent_extrusion_extents.py),
[translation](../../../../tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py).

## 6. Permanent acceptance

The permanent run logs independently report these executed case counts.
The primary manifest binds all five successful gates to the accepted
source. The four backend worker totals are 261 + 247 + 208 + 239.

| Category | S182 | S183 | Change |
| --- | ---: | ---: | ---: |
| Unit | 2560 | 2587 | +27 |
| Source integration | 504 | 504 | 0 |
| Tooling | 539 | 539 | 0 |
| Architecture | 7 | 7 | 0 |
| SolidCraft primary | 937 | 955 | +18 |
| **Total** | **4547** | **4592** | **+45** |

| Checkpoint | Evidence |
| --- | --- |
| Focused candidate | [49793182799](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49793182799), 14 selected SolidCraft cases |
| Full Draft | [49794888132](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49794888132), all five layers on a2976ade |
| Ready | [49805680432](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49805680432), exact-tree reuse of full Draft; required check passed |
| Accepted DEV | [ef0fb26c](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/ef0fb26cf60e90532a8254bed9aca30e68edb06c), owner-policy squash |
| Permanent | [49806091904](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49806091904), full qualification, publication and archive passed |
| Published manifest | [69bebb5b](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69bebb5b8af35160a3fe8702b8b2eba95f7df956/step0183/manifest.json), exact accepted source and five passing gates |
| Immutable archive | [snapshot/step0183](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0183), 4889fe354abaf791cbaa88cfe2b379a08d8f210d |
| Archive equivalence | Exact accepted DEV and snapshot comparison returned zero changed files |
| Extended | [49807411203](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49807411203), four passed, source and primary evidence pins verified |

The permanent manifest records 313.6 seconds (backend 245.0 seconds),
with four batch containers and 1,061 observed CLI launches. The CI
summary reports 314.6 seconds; these are different reporting boundaries.
Extended took 83.35 seconds for its selected backend cases. These are
CI measurements, not agent work durations. The primary manifest records
Extended as pending at primary publication; the separate completed run
provides the later result. Agent publication and the Pages dispatch job
passed; final Pages rendering is not independently verified here.

## 7. Execution efficiency and interruption register

### Historical performance comparison (19 December 2026)

This retrospective uses the published permanent [S182 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0182/manifest.json) and [S183 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0183/manifest.json), with the corresponding backend JUnit inventories. It does not replace the original acceptance.

| Measurement | S182 | S183 |
| --- | ---: | ---: |
| Full qualification (s) | 310.6 | 313.6 |
| CAD phase (s) | 243.9 | 245.0 |
| CAD cases | 937 | 955 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1061 |
| Tooling (s) | 30.4 | 30.6 |
| Unit (s) | 10.2 | 10.2 |
| Source integration (s) | 2.9 | 2.8 |

The permanent qualification changed by 3.0 s, of which the CAD phase changed by 1.1 s. The measured CAD inventory changed by 18 cases and the launch count by 4. These are separate hosted executions, not a controlled benchmark; overlapping check durations are not additive. The permanent result does not establish active work time or causation. See the [review index](README.md) for the comparison convention.

**CAD workload by exact JUnit identity.** 937 common cases: 875.1 → 847.6 summed case-seconds; 18 added identities (11.7 s), 0 removed (0.0 s). Median matched-case time ratio 0.98 across 919 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_independent_extrusion_extents` (16 cases, 10.3 s); `test_public_independent_extrusion_extents` (2 cases, 1.4 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0182/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0183/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.


The first candidate run 49792598791 passed static and 2,587 unit
cases but exposed a missing ToObject entry in the generated
documentation type inventory. Commit 3f65c5be corrected that inventory.
The focused candidate then passed 14 selected geometry cases. Review
identified four further exact-receiver modes, which were added before
the full Draft. Ready reused the exact tested tree; permanent
qualification ran independently after the owner merge.

Direct research #1117 (50 cases) established feasibility before
implementation, not public acceptance. Body-face termination was
deliberately deferred despite positive direct witnesses because the
reference contract does not yet accept body-qualified face identity.
No accepted test assertion or gate was weakened.

Forward designs already exist on independent branches: #1115 public
sketch relations, #1118 associative references, #1119 sweep/pipe/coil.
They include measured research and are review candidates, not approved
product implementation. Their existence does not prove that work
continued throughout every qualification wait.

The maintainer requested that every avoidable response boundary be
recorded. The following observations are supported by the conversation
and the implementation PR comment register.

| Observed interruption (16 December, UTC) | Cause and useful work remaining | Corrective action |
| --- | --- | --- |
| Before the 13:15 intervention | Stopped after green Draft rather than proceeding to Ready | Continue exact-head review and Ready without duplicate approval |
| Before the 13:49:22 intervention | Stopped after DEV/snapshot checks and a manifest lookup returned 404 | Read the permanent workflow logs for the evidence SHA; continue independent design and report preparation |
| Before the 13:54:05 continuation | Repeated status and repository rules without a repository change | Complete permanent evidence lookup and commit the completion review rather than repeat the same status |

Other earlier repeated continuation requests are visible in the workstream
summary without reliable individual timestamps or exact stop causes.
They are acknowledged as an incomplete interruption record rather than
assigned invented durations. No independently measured active or idle
agent duration is available; no 30-minute uninterrupted work claim is
made. The necessary dependency for the final retrospective was the
permanent acceptance and immutable archive, not the subsequent
independent Extended or Pages runs. A missing guessed manifest path
was an avoidable discovery problem; the exact published revision from
the workflow log resolves it.

## 8. Remaining scope and next work

S183 completes the approved independent finite, open, parallel-plane and
next-body extrusion behavior within the stated receiver rules. Arbitrary
body-face ends/starts, unsupported taper combinations, dynamic material
participants, general occurrence targets and finite-only downstream
extensions remain outside this delivery.

The next substantial functional package is public sketch relations
(#1115), using accepted S147–S153 reference, dimension and solver owners.
Its proposed public vocabulary and additional relation roles require
review before a numbered implementation is allocated. Associative
references and Sweep/Pipe/Coil remain independent forward designs.
No additional architecture program or runtime change is implied.
