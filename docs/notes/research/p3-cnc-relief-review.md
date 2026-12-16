# CNC corner-relief follow-up — research, not a public contract

No milestone number or public API is approved here. S164 #1041 remains
the active Ready product candidate; Split and Scale have separate
bounded proposals. The CNC feasibility branch #1038 remains independent.

## Meaning and verified scope

The pinned SolidCraft `solid.dogbone` operation removes cylindrical
cutter reliefs at eligible internal corners. Normal reaches the sharp
corner on the bisector; minimal stops a specified gap short; T-bone
places the cylinder along one selected wall. These are geometric
manufacturing intents, not ordinary fillets. A blind pocket's relief
must not penetrate below the floor.

The measured cases in
[p3-fixed-participant-contract.md](p3-fixed-participant-contract.md)
cover blind rectangular pockets, open grooves, through slots, fixed
edge and face selections, diameter and pocket edits, wall-order
reversal and shared component definitions with rotated occurrences.
They verify independent volume, bounds, ray stations, exact ownership
and saved replay. No general tangent blend, curved corner, arbitrary
machining topology or consumer model migration is demonstrated.

## Existing architecture to reuse

At S164 Ready head `a1b4ea1f31e387f56f96746d48d9629069c5d18a`,
`src/cbpf/shared/geometry/edges.py` already defines immutable owner-local
edge selections, and `backend/solidcraft/commands/edge_modifier.py`
already distinguishes coordinate picks from body-qualified observed
edge indices. Do not introduce a second edge naming system or store
engine indices in public or neutral geometry.

A later design can use a separate neutral material operation with
the exact source, selection intent and dimensional cutter diameter,
plus explicitly reviewed style-specific parameters. This is not a
new mode of the fillet/chamfer command: its effects and eligibility
are distinct. Reuse the current body identity, owner verification,
late selection resolution and managed feature ledger. Preserve the
definition-before-placement assembly order.

Edge selection and face selection are different demands. A pocket-floor
face asks for inside corners along the normal, not merely its boundary
edges; `Edges.from_faces` already has a different established meaning.
Do not silently substitute one for the other. The first public scope
and signature must be reviewed against existing consumer models and
production SCPF. No selection API is chosen by this note.

## Engine-specific constraints

The [pinned command](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/dogbone.rs)
requires edge or face selection and a positive length diameter.
It accepts a gap only for minimal, a side only for T-bone, an optional
maximum corner angle and an optional cutter axis. It reports relieved
and skipped edges, including reasons; zero relieved corners is refused.
An adapter must preserve the distinction between an invalid selection
and a valid selection containing ineligible corners. It must not
silently interpret partial removal as successful exact selection.

The [pinned wedge implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/feature-fabrication/src/dogbone.rs)
specifies equal-length walls using a relative tolerance of 1e-9 and
a deterministic turn around the edge axis normalized to point up.
The shorter choice is the complement of longer at a tie. The
square-pocket research cases in run 49329717677 independently verify
that behavior during edits into and out of equality and saved reopening.
This covers root rectangular pockets along +Z, not arbitrary edge axes
or an approved public guarantee.

## Candidate acceptance questions

- Exact material receiver and retained identity; independent witnesses,
  component ownership and no unrequested created or removed bodies.
- Positive length and symbolic diameter, invalid style/parameter
  combinations rejected; explicit dimensional and angular units.
- Scope of supported selections and which skipped reasons are permitted.
- Stable saved relief feature and independently measured floor and
  side geometry during changes to bit diameter and upstream stock.
- No separate framework, Python-generated cutter fallback, or change
  in existing fillet, chamfer, pattern or placement semantics.

A consumer-specific R1 tangent blend remains a separate capability
question. Do not infer it from the corner-relief geometry.
