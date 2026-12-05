# Change 0220 — Promote the pinned agent-documentation renderer

Refs #374, #479, #505, #514, #515, #516 and #504. This is a separate
review of the trusted main renderer pin, not a promotion of Forge DEV
or its modeling milestone. Main currently pins d5828fac; the published
site therefore lacks the later developer workflow and direct evidence
navigation.

## Scope

Replace only the read-only render job's exact checkout SHA with
`ee2cf165ed8f575460bbabe8ebb93cfdcd32fdfa` (the accepted #504 squash).
Keep the existing isolated trusted main publisher, source/evidence
freshness guards, shallow input acquisition, permissions, workflow
triggers, static-artifact validation and history behavior unchanged.
Never execute candidate or mutable DEV code in the privileged job.

## Observed candidate evidence

#504 exact full primary 47578522560 passed (1458 unit, 69 integration,
327 tooling, 5 architecture and 473 native tests; 10 existing skips).
Its complete Pages preview 47578443873 passed. Downloaded static
artifact 15957092265 has a valid ZIP CRC, 6468 entries, no symlinks or
unsafe path components, required stable/development/PR routes, 448
developer index pages, the 237-row S104 matrix and one Modeling Guide.
The developer workflow and test navigation are present. This is
candidate evidence, not proof of main publication.

## Acceptance

1. Confirm #504 permanent qualification and agent publication passed;
   S104 archive and non-agent evidence trees remain unchanged.
2. Run main primary qualification, the existing isolated publisher
   regressions and complete read-only Pages rendering at the exact
   proposed pin. Inspect the downloaded main preview for the actual
   developer, matrix, guide and historical navigation and provenance.
3. Review this exact pin under the existing owner policy. Do not
   publish from the candidate PR, bypass input freshness, or merge
   before all required checks are green.
4. Only after separately accepted main integration verify actual
   gh-pages publication and hosted routes. If source/evidence moves,
   rerun the trusted renderer; do not weaken the freshness guard.

No CAD/API/product promotion, historical evidence rewrite, archive
change, new workflow architecture or publication credential change.
