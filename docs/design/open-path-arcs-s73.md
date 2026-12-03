# Deferred — open paths and additional exact arcs (proposal)

Status: deferred, no standalone step reservation, per maintainer priority clarification 2026-12-03. Parent #198. General open chains and sweep/tangent arcs are not prerequisites for sketch transformations. Only the closed center/end arc subset may be considered in S76 if necessary for actual HUB75 geometry; public syntax/scope still requires review.

## Current and production contracts

Current S70 2fe9ed89f56c48c2efeeef854a9750df6a4a4465 Path2D requires
Start, ordered lines/three-point arcs and terminal Close. ContourIR has
equal vertex and segment counts, cyclic connectivity, and semantic
names used by native edge provenance. Production pin
538faa7e999b5b40c111d1a7c105bbceb15c7ce5 sketch.py supports separate
connected closed profiles and open line/tangent-arc chains. Do not
copy legacy builder syntax blindly or confuse a wire with material.

Proposed review choice: preserve closed Path2D behavior and consider
explicit closed=False for open chains, versus inferring an open path
from omitted Close. Explicit intent avoids converting a forgotten
Close into valid nonmaterial geometry; no decision without review.
An open chain has n+1 vertices for n segments, no wrap-around edge
or end-to-start fillet, and cannot be treated as a filled extrusion.
Keep exact authored connectivity and names, reuse line/arc lowering
where appropriate, and isolate open-curve ownership from ProfileIR
material Boolean semantics. Native Pipe/Sweep follow in later steps.

## Exact arc vocabulary for review

- Existing ArcTo/ArcBy through/end remains unchanged.
- Consider a center/end element (ArcCenterTo(end=..., center=...,
  clockwise=False)) matching production arc_center_to. Native
  sketch.arc.center_point uses start/center radius and projects end
  onto that radius; require equal authored endpoint radii, reject
  inconsistent input rather than silently projecting an unintended
  endpoint. Qualify symbolic constraints and edit persistence separately.
- Sweep variant uses native center/start/sweep; derive next endpoint
  only under a reviewed symbolic/analytic contract, with degrees and
  signed sweep unambiguous. Do not lower to approximate three points
  or polyline without proof.
- Tangent element (ArcTangentTo(end=...)) uses native sketch.arc.tangent
  start point ID plus explicit observed previous curve ID. Never rely
  on the native default first curve at a junction. Start after a line
  for initial proof; curved predecessor and symbolic endpoint need
  separate evidence.

## Qualification

Use native 0.54.1 describe registry and actual connected point/curve
identity, exact radius, orientation and tangency; compare clockwise
and counter-clockwise with major arcs, no coincident or zero-length
segments, missing/ambiguous predecessor rejection. Open line/arc chain
must produce no material profile; closed contour remains unchanged.
Save/reopen and independently edit dimensions; reject unsupported
material extrusions or Booleans before mutation. Preserve named
segments through the qualified native operations; no synthetic
closure. Later pipe/sweep should consume ordered observed curves,
not a guessed path. New public API and IR changes require approval.

## Actual HUB75 dependency

Catalog `models/components/hub75_frame_coupler/scpf/center_family.py` blob 6daa068b0182cbe94a2c6b49b50fd154a3d1aff9 authors four repeated closed guides, each six center/end arcs and four lines. Production #678 explicitly requests two native mirrors from one guide. Verify whether the existing closed Path2D can express these exact symbolic arcs; if not, qualify only the needed center/end arc subset within S76, separately from any open-chain work. Proposed `ArcCenterTo(end=(x,y), center=(cx,cy), clockwise=False, name=None)` follows the existing ArcTo vocabulary and production `arc_center_to` contract. Validate equal initial endpoint radii, retain symbolic center and endpoint expressions; never approximate the arcs. Open-chain syntax proposed `Path2D([...], closed=False)`, default unchanged. Tangent/sweep spelling remains separate review if not needed for this consumer. No new public signature approved by this note.


Roadmap clarification 2026-12-03: no reserved step. S73 is #307, S74 is #310, S75 is #317, S76 is transformations (#303). Filename retained to preserve links.
