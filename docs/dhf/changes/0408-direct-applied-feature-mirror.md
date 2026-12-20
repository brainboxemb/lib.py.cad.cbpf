# Change 0408 — S142 direct applied feature mirror

| Item | Definition |
| --- | --- |
| Change category | Backward-compatible public API extension, neutral IR and SolidCraft adapter |
| Baseline | S141 DEV `3d7975a7e50ab44f08b933ff93a07339d77d058c` |
| CAD system | SolidCraft 0.61.0 |
| Change request | #946, #947 P1 |
| Status | Implemented in S142 candidate after S141 permanent acceptance; checks pending |

## Existing and desired behavior

Without a source selector, Shape.mirror reflects a whole body and replaces
its final material. The new optional keyword-only source/feature selection
reflects applied operations onto the same receiver and retains the original
material operations. The existing pattern identity contract from S141
must be reused, not duplicated.

```python
from cbpf import Box, Hole, Plane

plate = Box(120, 100, 10)
hole = Hole(d=8, through_all=True).on(plate.top, x=20, y=15)
cut = plate + hole
beveled = cut.chamfer(1, edges=[(24, 15, 5)])
model = beveled.mirror(Plane.YZ, source=[hole, beveled])
```

One closed plate with two through bores, centers (20, 15) and (-20, 15),
radius 4, upper chamfer 1 mm and sharp lower rims. Independent volume:
`120000 - 2 * pi * (160 + 4 + 1/3)` mm³.
This is proposed S142 syntax; it is not supported on S141.
Use a fixed local pick here to isolate applied composition. The slot-rim
selection and full consumer acceptance are separate follow-on work.

## Public and IR contract

- Existing `mirror(plane)` retains the exact body mirror contract.
- `mirror(plane, *, source=None, feature=None)` accepts one applied
  operand/result, a nonempty sequence, or one completed named-feature
  handle. Do not mix selectors. Resolve names by exact authored handle,
  not a string or the legacy contiguous cut-index scan.
- Source selection uses the same identity/ownership helpers as patterns,
  canonicalized in timeline order. The new IR stores the entire receiver
  as source, typed plane, and distinct normalized nonempty offsets.
  Example geometry: `{"type":"feature_mirror","source":<ShapeIR>,"plane":"YZ","operation_refs":[1,0]}`.
- Same receiver continuity with relation MIRROR. Preserve the receiver's
  authored origin, name, symbolic expressions and original operation history.
  Whole-body reflection keeps its distinct boundary and old wire format.
- Initial adapter scope: direct cut/Hole and applied edge modifiers with
  one exact feature-producing command per selected operation. No recursive
  repeat sources (S143), multi-command spans or additive groups (S144),
  sheet-metal continuation or multi-body result API. Unsupported adapter
  realizations fail explicitly without generating workaround bodies.

## Production comparison

Pinned SCPF stable `bd9f4a4749c72be115eec78637ebf75667770cb1` exposes
rectangular/circular feature pattern selection, not this public feature
mirror contract. CBPF retains existing body-mirror and pattern usage;
the new keyword selection is a CBPF capability extension. Existing
models require no migration. Production Forge is unchanged.

SolidCraft at `4779e45a4dc7e81bded1b43a708281fc55cd3988`:
`features.rs:5638–5679` chooses feature mode when bodies are absent;
`4605–4614` resolves source names in the active component;
`1532–1611` returns the feature name/ID and body transition.
`patterns_tests.rs:3320–3338` exercises dependent applied feature reflection.
These source contracts guide tests; real geometry must still be measured.

## Implementation and verification

1. Adopt the direct-mirror examples from the pinned 20-case draft in #948;
   keep future recursive cases out of the active suite. Verify exact
   source order, named handle, unchanged root on error and old body mode.
2. Add neutral FeatureMirrorIR using S141's common operation offset
   helpers; reject malformed/foreign/out-of-history selections. Add IR
   type to existing ShapeIR dispatch. Preserve receiver origin and
   serialization, including construction plane.
3. Reuse receiver-history feature-span planning and observed bindings for
   the mirror command; no body copy/remove in feature mode. Require one
   existing receiver changed, no new/removed bodies, valid feature ID.
4. Use existing StubConnector with independently authored expected command
   and response, including deliberately non-guessed feature names and
   invalid effects. Simulated evidence is not measured geometry.
5. Measure direct hole and hole + modifier in SolidCraft; independent
   centers, radius, topology, bounds, volume, saved edit and reopen.
   Verify existing body mirror and pattern regression tests. Full current
   head checks, owner-authorized DEV merge, permanent checks and snapshot.

No new test framework, registry or consumer-specific implementation.
Do not start S143 implementation before S142 acceptance. The remaining
P1 work stays on its separately defined milestones.

The static dependency inventory admits exactly two same-layer/shared imports:
modifier translation may recognize the receiver-preserving feature mirror
command, and transform translation may issue a shared diagnostic for
unsupported applied mirror scope. No frontend or IR backend dependency
is introduced; the architecture checks remain active.

## Focused evidence

Run 48967791061 on `6b207dab` passed static/documentation contracts,
1,517 unit cases (34 new), 475 source integration and six selected
SolidCraft cases. Both new direct hole + modifier mirrors passed,
including exact two-bore volume, topology, save/reopen and restored
parameter edits. All six controlled mirror responses passed. Earlier
runs stopped at import ordering, formatting, tuple typing, explicit
layer dependencies and the missing IR concept mapping; corrections
preserved the geometric and response assertions. The public example and
its expected IR are now linked to a separate full-chain CAD witness.
Full Ready and permanent evidence still pending.
