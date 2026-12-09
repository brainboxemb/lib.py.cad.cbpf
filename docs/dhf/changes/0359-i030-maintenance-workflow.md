# Change 0359 — Declarative historical maintenance

Issue #785; parent #374. Baseline DEV 9a0900da. Independent of I028/I029.

## Design

Move archive selection and historical qualification into the owning
archive module. The workflow entry point is not part of the selected
historical tree. Follow the established archive workflow pattern: a
separate sparse checkout of the exact workflow revision supplies the
entry point, and the original source remains in its own checkout.
Keep the historical package installation and runner API unchanged.
No current runner is installed into a historical environment. Preserve
the legacy tools/ layout, selected step/layers, exact source check,
provenance and artifact contents.

Separate the pinned legacy corpus identity and test commands into
declarative steps. Put the impossible-shell CLI exit-code check in the
build owner; keep the independent acceptance assertions and artifact
paths unchanged. No new public modeling API, history writes or workflow
trigger changes.

## Ordered acceptance

1. Extract the matrix selection, dependency preparation and historical
   execution. Test original legacy/modern routes, exact identities,
   selection and failure provenance without running historical CAD.
2. Extract the exact expected developer probe exit-code check. Retain
   the actual legacy corpus, source-route and native diagnostic proof
   on a PR affecting the workflow.
3. Review sparse checkout trust and artifact root, and run independent
   modules plus full current Ready qualification. Explicit historical
   requalification and publication remain dispatch-only.
4. Integrate after preceding accepted infrastructure work; no active
   milestone advance. Reviewed promotion is required for stable use.

## Draft diagnostic finding

The existing source-route launcher failed before executing the pilot:
`forge_dev_tools.layout` belongs to common, but the workflow exposed only
build/src (run 48324341531). Restore the common source root and install
only its declared external dependency. The disposable pilot must not
inherit launcher Python import overrides; it proves the installed guide
route in its own virtual environment. Preserve the existing failure
injection and all oracle assertions. The pinned legacy corpus and actual
Box/impossible-shell diagnostics already passed in that run.
