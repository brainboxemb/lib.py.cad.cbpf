# S179 — Shared pattern quantities

2026-12-16 UTC. Change 0448, PR #1103, issue #947, audit #1098 R4.
The original input matrix (#948) and detailed follow-through (#1106)
remain the functional source; this is a bounded architecture correction,
not completion of the feature catalogue.

## Finding-level result

The neutral quantity owner, `ir/pattern_quantities.py`, now provides
original-inclusive count and grid bounds, nonzero signed scalar pitch,
count/extent evaluation, initial grid index validity, original position
and effective physical reversal. Shape, Sketch and root Component use
the same initial count-spacing contract for their existing operations.
The SolidCraft row-field helper is shared by the body/applied, sketch
and occurrence paths. Source binding, material roles, observed curve
identity and occurrence identity remain distinct. The exact signed
expression and authored reversal are preserved; sign is not frozen
into a direction. The initial seed omission refusal applies at model
definition in both Shape and Sketch, including even centered and
signed grids. Profile selection still permits the original.

Research #1107 at `127d4d1f3d7e77bf95c0692f8d19b8f07aaf86fd`,
run 49735906766, reproduced 15 Sketch authoring failures, with
11 controls and all 2355 prior unit cases passing. The measured
SolidCraft 0.61.0 signed count-spacing and omission results in run
49643257105 support the bounded signed-pitch correction. S179 preserves
the existing positive extent/path and circular-count boundary, the
500-instance public bound and the current source families. The six
failed retired-sketch-omission research cases remain evidence of a
separate lifecycle gap, not accepted behavior or a reason to refuse
ordinary negative pitch. No new distance mode, public signature or
runtime version.

Actual product diff against the reconciled DEV base: nine files,
+283/-148 lines. The increase primarily extracts neutral validation
and completes initial seed checks; it does not add another dispatch
hierarchy. Existing diagnostics, parameter roles and exact result
owners are retained. The final cross-domain verification is tracked
in #1109; creation-only Sketch negative-pitch evidence and direct
SolidCraft sign-edit research are not presented as an adapter
signed-replay test.

## Exact acceptance

| Check | Result |
| --- | --- |
| Candidate | 7c79efed6c079292000308a7795b3a07eea4eab9 |
| Focused | 49739029633, passed; 43 selected SolidCraft cases |
| Full draft | 49739878889, passed, 372.3 s |
| Ready | 49740993292, passed by exact reuse, 31.4 s validation |
| Tested merge | b0a2de3e01111a34ee25f80b9b9b54d4dfcabcd6 |
| Merged DEV | 0d7f720ce1418671b4924a380e41612ee7a07965 |
| Permanent | 49741309881, qualification and archive passed, 380.5 s job-reported qualification |
| Evidence | fc83bb6a94b673b36b8a3dd84dcee4efbb9bc2fe |
| Archive | snapshot/step0179, 929b8be7a2007e39577f297f9f964409166e1a10 |

Full and permanent: 2469 unit, 504 source integration, 539 tooling,
seven architecture and 910 SolidCraft cases (4429 across these five
categories). The permanent manifest identifies the exact integrated DEV
source, non-exploratory execution, all five passed gates and 379.1 s
manifest duration. The candidate, tested merge, accepted source and
immutable archive all have tree
`36ba1e8ca0881849aadb65647b802149d04a1dd3`.

## Execution and remaining work

The initial Ready assessment was withdrawn after the input audit found
the signed-pitch and seed-omission inconsistencies. Source-only research
and focused checks preceded the complete run. The formatter-only failure
49738867103 was corrected without changing assertions. The candidate was
synchronized with DEV's audit Markdown without altering that accepted
document, then qualified at the exact reconciled head. The Ready transition
reused the complete result; permanent qualification executed a fresh full
inventory, not an adoption receipt. Distinguish the job summary from the
manifest duration; active work time was not independently measured.

S180 was developed on its own branch after S179 merged while the S179
permanent run and archive completed. Retain the single R1–R5 closing
verification, not a second audit inventory. The signed Sketch replay
evidence follow-up does not change S179's accepted source or archive.
Other distance roles and expanded result/owner capabilities remain
separate roadmap decisions.
