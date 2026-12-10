# Change 0378 — I041 development documentation and infrastructure reconciliation

Issue [#849](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/849), part of #374 P0/P1. Maintainer direction: correct the identified discrepancies before additional optimization.

## Scope and design impact

Correct the existing developer guide and central infrastructure program. Keep one priority list. No product, test, executable configuration, workflow, archive or generated-branch changes.

| Problem | Correction |
| --- | --- |
| CI flowchart sends Markdown-only changes through qualification | Separate software qualification from documentation publication |
| Incorrect evidence paths and missing lifecycle anchor | Use the DEV documentation projection, pinned build revision and existing lifecycle anchor |
| Reused results described without distinct source identities | Explain actual execution, accepted source and validation receipt |
| Outdated cleanup and timing records | Record 33 retired branches and the full 232.213 s Ready measurement separately from 27.967 s validation |
| Missing iteration identifier | Register I041 in the existing plan, issue and PR |

## Accepted initial correction

[PR #848](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/848) merged at `741c5f29` after [required check 48494637500](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48494637500). Exactly two Markdown files changed. Software qualification and the independent module matrix were correctly skipped. Verified the projection manifest, evidence index, 30 observed TEST-BOX-IR-DIMENSIONS cases and their JUnit path at pinned build `4933b7fa`.

## Follow-up and acceptance

The initial PR lacked the I041 label and incorrectly implied automatic Pages refresh after all Markdown-only merges. The trusted MAIN merge policy skips CI dispatch for that route. The existing CI push route is different. Correct the guide, register this change and verify the Markdown-only required check. After governed integration, request current DEV Pages through the existing owner command and verify the projection source. Report publication separately from source acceptance. No qualification speedup is claimed.

The full architecture and infrastructure review remains open in the existing [program](../../notes/planning/test-infrastructure-program.md). Do not start a new optimization until the P1 review is complete.
