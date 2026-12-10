# Change 0277 — Separate native host path policy from CBPF execution (#611, S117)

Maintainer-approved direction in #611 and S117 continuation. Start from
accepted S116 dev `7d4ecf5072b7d67d44a66e47c360e5e2aca70f67`;
permanent primary/archive run 47802869980, snapshot 516e7a0a.
Keep SolidCraft 0.57.0 and immutable image v0.3.13. Production SCPF
reference remains 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, the S116
parity pin. Preserve all model/IR, geometry, feature identity, drawing
and assembly contracts. No production SCPF changes.

## Design impact

- Native SolidCraftConnector accepts an explicit keyword-only
  allowed_paths tuple of trusted native directory strings, empty by
  default. Only composes CLI flags; no os import or environment lookup.
  Existing positional constructor calls still work, with workspace-only
  access. SolidCraftBackend's API and injected-connector path do not
  change. A native Python host that used implicit environment grants
  must instead construct and inject the configured connector.
- The standalone CBPF CLI is a trusted host composition boundary:
  capture the existing compatibility environment variable before
  executing the user's model, and use it only for native startup.
  A scripted connector never reads or applies native path policy.
- The managed Docker qualification host already owns native launch
  argv, workspace and lifecycle evidence. For current S117, explicitly
  attach the runtime.yml path grants at that host launch boundary,
  limited to SolidCraft MCP launches. Retain the workspace grant from
  the connector, quote individual directory arguments, do not add
  Mitcad or non-MCP grants, and do not duplicate grants. The active
  batch clears ambient configuration; immutable historical snapshots
  without the new host policy marker retain the prior environment
  compatibility behavior so S115/S116 can still be reproduced.
- The scope is a general directory grant, not a read-only font
  permission. The existing managed non-root runtime authorizes only
  /usr/share/fonts, in addition to the model workspace. No allow-any-path,
  writable arbitrary roots, fake OS modules or permission expansion.

## Ordered checkpoints

1. Record this change before source implementation. Reconcile the
   active step, build selection and design log; do not modify immutable
   snapshots or other independent workstreams.
2. Remove direct OS imports in the connector, tighten the architecture
   import allowlist, and extend the embedded subprocess witness to
   reject OS imports originating in CBPF source (standard library
   imports are not the target). Exercise default workspace-only argv,
   explicit multiple roots, ignored ambient environment and native
   CLI policy captured before model execution.
3. Exercise the managed host launch argv without Docker using a fake
   executable and existing lifecycle accounting, verify correct quoting,
   historical compatibility and ambient restoration. Native font,
   shell attachment and text edit tests remain unchanged.
4. Run cheap source/tooling gates first and fix failures before native
   qualification. Full primary and exact current-head/current-base
   qualification, then governed dev merge, permanent evidence and
   immutable S117 archive. Runtime #180 and Remote #276 independently
   qualify the accepted successor; do not claim their success here.
5. Keep the wider #597 audit independent of this urgent repair. Further
   workaround removal (including direct native response identity)
   requires its own equivalent-response/replay evidence and approved
   scope. No new sheet-edge contract (#595) in this repair.

## Verification obligations

Existing embedded host execution and IR parity fixtures, CLI scripted
fixture, native Text2D geometry/saved edits, shell attachment, native
body identity and assembly contracts remain unchanged. The new
argument/host-policy witnesses are cheap unit/tooling verification,
not replacements for native qualification. No prior qualification is
claimed for the candidate.

## Candidate checkpoint

Implementation e9313674, formatting/logging cleanup 9576469e, PR #614.
Independent Python modules and agent documentation preview succeeded.
Step qualification run 47825272279 stopped before executing any product
tests because ci.yml still selected step0116 while step.txt selected
step0117. Synchronize ci.yml; this is a milestone metadata defect,
not native execution evidence. Re-run the unchanged qualification gates.
