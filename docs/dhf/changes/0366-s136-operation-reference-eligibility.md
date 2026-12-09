# Change 0366 — Operation reference eligibility

Issue #807; architecture proposal #784, integrated by #786.
Status: S136 implementation candidate; full Ready and permanent
qualification and archive pending. The candidate sets active_step to
step0136; this is not evidence of acceptance.

## Objective

Identify an applied fillet or chamfer as a feature-pattern source
without confusing identification with the ability of a CAD system to
repeat it. Keep the existing source argument and exact operation
identity. A model does not need a new feature context or native ID.

The behavior-preserving preparation #800 extracted exact matches from
the existing receiver history. Full Ready run 48338908293 passed
at adfcdd9e / c0216811 (1684 unit, 164 source integration, 544 SolidCraft
cases). It integrated through the repository policy at a221c0487.
Permanent run 48339997947 validated and adopted the exact Ready evidence;
Extended 48340391010 passed. Published current/step0133/adoption.json
binds the tested tree and accepted source. No S133 snapshot was rewritten.

## Scope and compatibility

- Separate pattern applicability from legacy cut/join selection.
  Identify exact EdgeModifierIR results for patterns in addition to the
  current eligible operations. Do not treat all MODIFIER relations as
  repeat sources.
- Apply the same rule to source binding and full receiver-spine offset
  encoding and decoding. Retain the single operation_ref field, legacy
  index and named feature semantics, ownership and current diagnostics.
- Leave feature_suppress_when and its final cut-only policy unchanged.
  Do not admit shell, sheet forming, intersection, transforms, whole
  body copies or previous patterns as new feature-pattern seeds.
- Preserve the existing conservative ambiguity rule for an object
  matching both its own application and a later operand use. No
  precedence change is required for the demonstrated modifier case.
- SolidCraft realization is unchanged in this step. An identifiable
  modifier source must still fail explicitly at backend translation;
  S137 qualifies the actual repetition. Multiple independently selected
  operations, geometric references and grouped modifier execution remain
  separate changes. No change to pattern counts or automatic suppression.

Production comparison: pinned SCPF 92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9
uses the existing positional source argument for rectangular and circular
feature patterns, including a nonempty collection of sources. Retain
CBPF's existing single-source syntax and neutral modes; collections are
deferred, not claimed as parity. Do not copy SCPF's recursive containment
lookup or guessed feature names.

## Design impact

Existing IR receiver history owns exact identity. Introduce a use-specific
eligibility policy rather than a new registry or a backend check in IR.
The frontend uses the same policy for source selection and offset
encoding as BodyPatternIR uses for decoding. Suppression retains the
existing resolution path. No new public class, argument or serialized
field.

Reconcile SPEC-SOLPAT-SOURCE and the four existing API descriptions.
Describe neutral selection separately from supported SolidCraft patterns.
Do not claim geometry qualification from an IR-only witness.

## Ordered work and evidence

1. Confirm #800 permanent acceptance and current DEV; review the functional
   contract and reserve the active milestone according to policy.
2. Update the existing specification and API authorities before code.
   Preserve accepted IDs and all prior verification.
3. Extend the existing neutral history selection and its requesting-use
   policy. Update the frontend and BodyPatternIR together.
4. Extend receiver-history and generic-pattern-source tests. Four modes
   times both modifier kinds must resolve the exact result. Assert actual
   operation_ref values on the full spine, exact identity and unchanged
   legacy serialization. Cover foreign owners, independent copies, equal
   unrelated results, repeated operand and dual-role ambiguity; exclude
   shell and sheet-forming operations explicitly. Keep suppression tests.
5. Verify the backend rejects unsupported modifier sources before CAD
   execution. Preserve all existing additive and shell capability checks.
6. Run static, unit and source integration feedback; then complete
   exact-head/base Ready qualification and permanent qualification. Advance
   and archive the product milestone only under the approved step policy.

No evidence for the proposed new source behavior is claimed in this
record. The four research-only modifier-pattern constructions in #789
prove SolidCraft feasibility, not the public CBPF contract.

## Candidate source feedback

Run 48341011235 on 78545691 passed static, 1699 unit tests and API
checks (31.8 s focused runner). The fifteen added collected cases
include eight modifier/mode selections, four invalid frontend cases,
two explicit backend refusals and one dual-role ambiguity case. Existing
receiver history and sheet tests gained exact identity/policy assertions.
The preceding attempt stopped at one Ruff formatting difference; it
did not execute tests. The full qualification is still required.
