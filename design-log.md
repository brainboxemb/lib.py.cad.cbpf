# Step0136 — Operation identity and pattern eligibility

Change 0366, issue #807. Candidate following the S134 investigation
and S135 architecture review; S134 and S135 did not create accepted
software snapshots. The internal identity extraction #800 is integrated
and qualified at a221c0487 under the unchanged S133 product milestone.

## Design

A previously applied fillet or chamfer result is identifiable using the
existing single-source pattern argument. The same neutral applicability
rule governs source binding and full receiver-spine offset encoding
and decoding. It does not assert SolidCraft support for repetition.

Keep exact object identity, one receiver spine, legacy source_step and
named selectors, operation_ref serialization and independent owner
boundaries. Retain the previous material-only policy for suppression.
Do not treat every MODIFIER relation as a pattern source. Keep conservative
ambiguity rejection for a result that is also reused as an operand.

## Production comparison

Pinned SCPF 92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9,
cadlib/src/scpf/frontend/shape.py and patterns.py:

| Subject | Preserved / extended CBPF contract | Deferred |
| --- | --- | --- |
| Source argument | Existing exact applied Shape or placed operation; neutral modifier result selection | Multiple explicitly selected applied operations |
| History | Existing receiver-only object identity and ownership | No recursive tool lookup or generated feature-name guessing |
| Pattern modes | Existing four neutral modes and serialized single-source selector | Actual new SolidCraft modifier repetition |
| Suppression | Existing material cut eligibility and positive initial pattern count | No new suppression or count behavior |

Production collection syntax is a comparison, not qualified CBPF parity.
No new public class, field, backend command or CAD capability.

## Qualification

Draft run 48341011235 passed 1699 unit tests and static/API checks.
The complete exact-head/current-base Ready gate, permanent qualification
and immutable snapshot remain mandatory. No accepted S136 snapshot
is claimed. S137 may begin only after this step is accepted.
