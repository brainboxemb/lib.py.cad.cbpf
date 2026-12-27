# Change Request 0470 — SolidCraft 0.74.0 compatibility

**Milestone:** S188.
**Issue:** #1181.
**Status:** Accepted. [PR #1182](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1182) ·
[Completion review](../history/reviews/step0188-solidcraft-074.md).
**Decision:** Maintainer requested 27 December 2026, before S187 promotion.
**Baseline:** DEV `19a9d864cd067922de06f8bbda112ca523d27113`, accepted S187 software
`0df6ee6145f61aea67f1ab787bf5a50715fd8782`, immutable snapshot
`a5c396055e883740fb6073abb18e77065bd9ad01`.

## Objective

Upgrade the SolidCraft runtime from 0.61.0 to 0.74.0 without changing
the existing modeling contract. Model authors should not need to
change source. First run the complete existing library and tests
unchanged. Saved models produced by the new runtime may not reopen
in older SolidCraft versions; backward file compatibility is not
claimed. No optional feature extensions, solver API additions or
catalog modifications are included.

## Runtime identity

| | Previous | Target |
| --- | --- | --- |
| SolidCraft CLI | 0.61.0 | 0.74.0 |
| Docker release | v0.3.14 | v0.3.16 |
| SolidCraft manifest | b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947 | b3c43db3082fe9731f0892b3a304fbd293c82eec9a161a5a18daf53d357c88f3 |

[Tagged Docker build 52065171773](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/52065171773)
passed all three role-image tests. The SolidCraft role was clean-pulled
and tested at the exact published digest. Upstream tag source
`65d831b41fe8661bf5683c80266a86f9333499a2`.
[Reference issue #130](https://github.com/brainboxemb/tool.cad.reference/issues/130)
reports byte-identical candidate and tagged captures (1,253 commands);
the final reference acceptance is independent.

Keep ci.yml as the single authoritative runtime identity. Preserve
host path policy, managed font directory, qualification layers and
runtime health validation.

## Scope and compatibility risks

The previous [0.61-to-0.67.1 review](../../notes/research/solidcraft-0671-s185-delta.md)
identifies changed Hole replies, fillet overflow defaults, Split
retained-body options, Shell result cardinality, sketch frames and
drawing inheritance. The 0.74.0 reference comparison adds further
declaration changes. These are diagnostic leads, not proof of
regression or grounds to expand CBPF capabilities. Inspect actual
failed commands and saved model geometry before making a repair.

Production comparison: SCPF v0.30.4
`3cca596aa456f6c1fa94b1ddc43ce3fd6a2bd50a`.
The separate 0.74.0 qualification reports 513/513 library tests,
334/335 CAD stages and 203/203 geometry checks. One saved Slot Family
mutation exceeds its analytical tolerance by the previously observed
+0.10667646235378925 mm³ deviation (strict tolerance 0.02 mm³).
Historical bracket and rail failures also reproduce on 0.74.0.
These results do not prove a CBPF failure and no SCPF-specific
acceptance exception transfers to CBPF. Preserve existing CBPF
parameter, quantity, selection, geometry and result ownership contracts.
No new production parity claim or change to production Forge.

## Design and ordered implementation

~~~mermaid
flowchart LR
    A[Existing CBPF frontend and IR] --> B[Existing command planner]
    B --> C[Existing SolidCraft adapter]
    C --> D[SolidCraft 0.74.0]
    E[ci.yml pinned runtime identity] --> D
    D --> F[Independent geometry and saved-edit tests]
~~~

1. Update ci.yml runtime image, version and digest, and allocate
   step0188. Select all five layers in build.yml on the isolated
   issue branch. Do not edit product code, API YAML, test assertions
   or numerical tolerances for the baseline run.
2. Run full normal candidate qualification. Compare exact JUnit
   identities, command failure diagnostics and independent geometry
   against S187 (2,795 unit, 518 integration, 990 backend, 13
   architecture tests; four additional extended model cases).
3. If any existing contract fails, trace its real command/input,
   result and saved behavior. Amend this design for the specific
   affected owner and callers before implementing compatibility
   changes. Keep neutral IR independent. No generic fallback, hidden
   result copies, blanket tolerance relaxation or test deletion.
4. Document only observed behavior and retain any genuine new
   backend limitations. No assumption that the earlier SolidCraft
   version's workarounds can be removed simply because the version
   changed. Further feature and architecture improvements are separate
   changes.
5. Update the Step 0188 changelog/design log and qualify the exact
   Ready candidate; permanent DEV and extended tests must pass.
   Verify the exact immutable S188 archive and complete the Markdown
   retrospective. Preserve S187 and every older snapshot.
6. MAIN promotion and package release are separate approval decisions
   after the runtime compatibility step is accepted.

## Acceptance

- Exact CLI version 0.74.0 and immutable image digest verified in CBPF.
- All existing required tests and independent geometry/saved-edit
  expectations retained; no unexplained test or material result loss.
- Full primary and extended acceptance with exact source/evidence.
- No optional functionality, external repository or consumer changes.

## Compatibility corrections to diagnostic verification

The existing Scale replay contract rejects nonpositive and out-of-range
saved factors and recovers the exact feature and geometry. Distinguish
the new range diagnostic at the two exclusive endpoints from the
nonpositive diagnostic; retain all invalid values and recovery checks.

The rounded-cross regression intentionally requests an invalid tangent
order on the Small edit. Retain the expected rejection and the exact
initial geometry. Accept the SolidCraft tool-level rejection envelope
as well as the earlier structured per-feature error, only for that
specific invalid edit. Verify the rejected geometry remains unchanged.
Do not catch errors on positive saved-edit cases.

The public selected-grid contract fixes the original curve identities
and does not promise that deletion always fails. SolidCraft 0.74.0
returns an explicit omission warning rather than a feature error when
one of two selected curves is deleted. Verify the exact missing ID,
unchanged authored profile IDs, warning, remaining bore center and
independent material volume after deletion and reopening. No silent
reselection or material tolerance change is allowed. Reconcile the
verification criterion and API description with the observed behavior;
the earlier S187 evidence and snapshot retain the old rejection.
