# Step0138 — SolidCraft 0.61.0 compatibility

[Change 0401](changes/0401-s138-solidcraft-061.md), issue #930.
Maintainer-approved runtime upgrade; first qualify unchanged CBPF source
and tests. Accepted S137 snapshot a85f37be remains immutable.

## Design

Pin the released Docker v0.3.14 SolidCraft role, version 0.61.0.
Keep the existing host path policy, five qualification layers, public API,
neutral IR and numerical expectations. Diagnose actual compatibility
failures before changing backend code. Keep the existing public signatures; qualify backend improvements made
possible by 0.61 within this step.

## Production comparison

Pinned SCPF stable 92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9.
Preserve symbolic parameter relationships and saved-model edits,
geometry-linked drawing dimensions, standard views, notes and revision
behavior. No new parity or compatibility claim before qualification.

## Limits and deferred work

Straight-slot coordinate-expression lowering, curved-slot width issue #791,
parameter-driven polygon placement and drawing compatibility are within
S138. New unrelated drawing operations remain out of scope.
Do not modify the working catalog clamp's positive four-arc ring profile.
No backward saved-file compatibility with earlier SolidCraft is claimed.
Geometric-reference and edge-modifier proposals follow the runtime step.

## Qualification

The runtime-only baseline passes all 2,952 JUnit cases and all 26 composition
rows after correcting the runtime evidence pin. Review of drawing exports
identified the title-block units cell and linked isometric view inheritance.
Retain that upstream behavior; clarify the API and extend the existing
projection verification. Centralize the runtime identity in ci.yml, resolve composition backend
roles from that configuration, and reject incorrect observed digests
before CAD execution or evidence acceptance. Final qualification and
archive acceptance remain separate gates. See Change 0401 for exact runs
and comparison limits. Ready 48762973919 is an intermediate checkpoint
(2,964 cases and 26 composition rows); backend work continues in draft.
Independent test-track integrations need not wait for S138.

Focused backend qualification now covers curved-slot width, all 18 straight-slot
saved-edit combinations, 12 polygon saved-edit combinations, drawing occurrence
inheritance and mixed cm/mm parameter batches. The 89 selected CAD cases in
48776058933 passed with the eight affected module jobs. Exact PNG comparison
retains both drawing exports. Public API signatures remain unchanged. The full
current-base qualification is still required before acceptance.
