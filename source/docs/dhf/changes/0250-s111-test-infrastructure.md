# Change 0250 — S111 test infrastructure consolidation

Refs #374, maintainer decision 2026-12-06 17:23 UTC.
Previous accepted S110 source `a77105bfe7f81c0ecb9ad80f1365255fe07bf8d1`,
snapshot `d17d63ae42947a008421ad4675164cb48761a9f5`.
Working base `604cdeb187559dfc27331ba2bfb0fc314ce0e13f`. This is a dedicated test-only milestone,
explicitly delegated to the test workstream. Modeling owns subsequent steps.

## Scope and design impact

Integrate the reviewed payloads of #564 (Shell measurement reuse),
#566 (Hole test ownership), and #568 (Sketch Pattern center verification).
Each passed full primary qualification independently. No production
source, public API, example, runtime, requirement or gate change. Preserve
all previous assertions except the equivalent measurement reuse, all
independent saved edits, semantic IDs, evidence paths and native scopes.
No new CI enforcement. The Box writing pilot #567 is excluded.

Production Forge comparison: pinned main
`538faa7e999b5b40c111d1a7c105bbceb15c7ce5`.
All CBPF public contracts and known production-parity gaps remain as in
S110; no extensions or breaking changes are introduced by this test-only
delivery. Production Forge is not modified.

## Ordered implementation and acceptance

1. Copy only the reviewed payloads of the three exact PR heads, including
   the existing numbered change documents. Exclude branch-local build.yml
   variants. Verify protected source, API and example trees match S110.
2. Advance only the root step marker and active qualification selectors
   to step0111, record active design log and plan. Keep all five gates.
3. Run focused source checks, then full primary on the combined head.
   Compare actual JUnit identities and outcomes with accepted S110:
   normalize only the declared Hole path move, preserve all 487 native,
   1501 unit and 73 integration cases; allow already accepted tooling
   additions. Verify stable TEST/VER/case/status links, Hole evidence,
   Shell trace measure reduction and unchanged Sketch Pattern command
   sequences and saved centers. No speedup claim without measured proof.
4. Only after exact-head/current-base review, use owner-authorized merge
   policy, permanent qualification, publication and immutable S111 archive.
   Supersede the three input PRs only after combined acceptance; retain
   their evidence and history. No S110 mutation.
5. Record final retrospective after permanent acceptance. T07 enforcement,
   remaining T09/T10 backlog and broader CI optimization remain separate.

Status: implementation authorized; combined qualification pending.
