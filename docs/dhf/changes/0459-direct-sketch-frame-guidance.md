# Change Request 0459 — Prefer direct sketch frames for one-time placement

Status: proposed documentation correction, authorized investigation.
Issue: [#1153](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1153).
DEV baseline: `e1a17694265cfd343ec7157efce3eb531f19df09`.

## Objective and current behaviour
A sketch with an explicit standard-plane origin and fixed rotation
already produces a direct SolidCraft sketch frame. Passing a reusable
ConstructionPlane instead creates a separate CAD reference object.
Catalog MFT and Guide Rail Square trials confirm that the direct route
can remove redundant objects without changing the existing geometry or
parameter relationships.

## Proposed change
Add a concise authoring rule and example to the existing model-authoring
guide. Prefer Sketch origin/rotation for one-time placement where those
arguments support the intended operation. Retain ConstructionPlane when
a shared reference, another feature, or an editable angular expression
requires it. Do not silently remove explicitly authored reference objects
in the backend.

## Impact and non-scope
Documentation only. No public API, IR, backend, CI configuration,
active milestone or accepted snapshot changes. Automatic single-use plane
elimination is not implemented by this request; it would require an explicit
decision about observable reference identity and equivalent saved edits.

## Acceptance
Compare the guide example to the documented Sketch and revolve contracts.
Require the existing documentation checks and governed DEV integration.
The catalog evidence is linked in issue #1153. No new CAD run is required
solely for the wording change.
