# Step0133 — Signed principal axis directions

Change 0344, issue #741. Approved small public modeling extension.
Unary minus on the three existing Axis members returns the existing
negative unit Vector. No geometry, backend or serialization change
to existing Axis or Vector values.

## Production comparison

Production SCPF main at 92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9
defines the positive principal-axis enum in
`cadlib/src/scpf/frontend/selectors.py`.

| Subject | Preserved contract | CBPF extension |
| --- | --- | --- |
| Axis | X, Y, Z and existing string values | Unary minus returns a negative unit Vector. |
| Oriented geometry and selection | Existing Axis and explicit Vector paths | Negative-axis shorthand has the same intent as the explicit Vector. |
| Principal-axis-only selectors | Existing Axis requirements | No implicit expansion to arbitrary vectors. |
| Direction limits | Existing operation-specific checks | Sketch linear patterns still reject out-of-plane vectors. |

The only new shared dependency is Axis to Vector; Vector has no
dependency on Axis. There is no new enum, backend protocol or
general arithmetic contract. This is a CBPF extension, not a claim
of additional production parity. Catalog migration is independent.

## Acceptance

Source draft 48272103925 passed before the final Edges.parallel
assertion and milestone preparation. Retain the complete Ready and
permanent qualification, exact immutable snapshot and retrospective.
I017 owns its current independent integration boundary. See Change
0344 for measured costs and known mistakes.
