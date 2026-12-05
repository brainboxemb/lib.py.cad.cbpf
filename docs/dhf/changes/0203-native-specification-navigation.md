# Change 0203 — Native Hugo specification navigation and compatibility

Design preparation 2026-12-05 for #374/#479. Maintainer-approved direction:
read specifications as coherent chapters, use native Hugo content adapters,
layouts and partials (CAD project reference), and retain exact traceability.
Dependency: accepted #488 / Change 0201, including its current-head qualification.
This was prepared as design only. Concurrent S99 promotion occupies Change 0202; this independent draft is rebased onto the exact pilot candidate. It must not be merged before Change 0201 and S99 acceptance. No product API or
modeling milestone changes.

## Actual inventory and information architecture

The S97 qualification artifact 15943476424 and rendered preview 15942862904
contain 20 authored families, 99 unique functional clauses, 48 backend
records and 218 verification obligations. Organize the existing data:

| Chapter | Family keys, in reading order |
| --- | --- |
| Solid Modeling | primitives3d/box; primitives3d/round-dimensions; primitives3d/tube-family; features/finite-extrusion; features/loft; features/revolve; features/boolean-join-edges |
| Sketch Modeling | sketch/construction-plane; sketch/profile-selection; shape2d/contour-transformations; sketch/patterns |
| Features | primitives3d/single-hole; primitives3d/hole-composition; features/shell; features/plastic; features/solid-patterns |
| Transformations | transformations/mirror; transformations/occurrence-placement |
| Configuration and Presentation | features/configuration; features/presentation |

Each chapter has unique controlled anchors internally. Two verification
obligations are shared across chapters in S97: VER-SHELL-PAIR-INTENT and
VER-CONFIG-FRONTEND-SUPPRESSION. Preserve both relationships; matrix links
choose a deterministic canonical chapter or show both. Do not copy or
modify normative records. Recompute inventory against the active qualified
revision (S98 or later), rather than hard-coding S97 counts into runtime.
New/unknown families must remain reachable; older lanes with incomplete
data must not fabricate content.

The S97 dev output has 28 specification routes and 540 distinct per-family
main-content anchor occurrences: 367 controlled record anchors and 173
other anchors (API/geometry/section/example). Compatibility includes all
existing routes and fragments, not merely unique controlled identifiers.

## Implementation order

1. After #488 acceptance, generalize the pilot into one Hugo chapter adapter,
   one chapter template and existing reusable family/verification partials.
   Author ordered chapter metadata in site/current/data/forge; no copied
   per-chapter logic, no new Python markup. Validate duplicate/unknown family
   assignment and incomplete lane fallback. Preserve canonical example API
   order, source/qualification warnings and observed case outcomes.
2. Current specifications index and navigation should prioritize chapters.
   Keep the existing family pages as explicit compatibility/detail links
   until their native replacements preserve all route+fragment contracts.
   Do not index duplicate compatibility pages in current search; keep
   historical, shared PR and candidate search exclusion unchanged.
3. Migrate family detail rendering using the same native partials. Preserve
   existing API anchors, parameter/signature links, model diagrams and
   variant preview resources (configuration has an explicit local PNG case),
   exact source/report links and formal reference IDs. Do not use blanket
   redirects that discard fragments. Only remove current legacy Markdown
   assembly after equivalent Hugo output is demonstrated.
4. Matrix and Modeling Guide: native presentation using existing normalized
   relations and authored guide metadata, with deterministic chapter/family
   links. Preserve distinction between declaration, uncollected, unmapped,
   failed, diagnostic and accepted execution evidence. Verify counts against
   the actual report rather than treating a test mapping as a pass.
5. Qualification: independently installed Pages module tests, current-only
   real Hugo without history/CAD, rendered route/fragment inventory audit,
   exact canonical examples and controlled IDs, current search routes and
   no duplicate content. Verify desktop/mobile light/dark and disclosure
   interactions. Full Pages comparison preserves historical output and
   legacy redirects; final exact-head primary and permanent qualification
   remain mandatory. Confirm accepted snapshot/evidence refs unchanged.
6. Subsequent changes move API/cheatsheet and landings; history migration is
   separate and only justified with strict route/anchor/evidence equivalence.
   Remove superseded Python code per slice. The main trusted renderer
   deployment is a separately reviewed promotion; no unreviewed mutable
   dev execution with publication credentials.

No new public feature, no YAML specification schema change, no fabricated
test evidence, no production Forge or CAD repository modification.

## S98 baseline reconciliation (2026-12-05)

Accepted source 3ae10e9d; permanent evidence artifact 15943969105, snapshot
b0564bcb and build/dev 7ac1be7a. Independently parse the actual normalized
specifications.json, rather than estimating from source YAML counts.
All 20 family keys remain assigned. The S98 features chapter gains the
new pattern contract and associated backend/verification records:

| Chapter | SPEC | BKS | VER |
| --- | ---: | ---: | ---: |
| Solid Modeling | 32 | 17 | 55 |
| Sketch Modeling | 21 | 8 | 39 |
| Features | 30 | 14 | 77 |
| Transformations | 4 | 2 | 11 |
| Configuration and Presentation | 13 | 8 | 41 |
| Unique union | 100 | 49 | 221 |

Zero duplicate controlled identities within each chapter, same two
cross-chapter shared VERs, and zero unassigned verification declarations.
Counts are an acceptance baseline, not a hard-coded rendering constraint.

## Implementation boundary

S99 was promoted concurrently while #488 was requalifying. Prepare the five
chapter navigation slice on a separate draft branch, without modifying #488
or the modeling branch. The candidate must remain blocked until the pilot
has been integrated and the S99 evidence frozen. Use a single native section
and chapter adapter; legacy family/category routes remain direct detail links
with all their anchors, but leave normal search/sidebar when native data is
staged. Unassigned/incomplete older families remain reachable on the native
index. Preserve existing legacy rendering for callers without staged native
data (including history and shared PR). Add an independently checked native
navigation/route audit and retain the current-only no-CAD CI path.

First current-only Hugo build at 3c074261 completed rendering (1.976 s).
The independent audit incorrectly required a nonempty search index when
only the deliberately search-excluded source-only candidate was staged.
Require search for actual current lanes, but keep the candidate-only fixture
valid without an index. The parallel Pages module install encountered a
PyPI download timeout; no test result was obtained in that run. Static
qualification caught formatting before CAD. #488 then squash-merged as
0f1e449e, exactly the pilot tree already in this draft's ancestry. Retain
that accepted commit in the branch ancestry without changing pilot content.


## S99 rendered acceptance checkpoint

Accepted S99 adds assembly ownership/execution obligations to the
Transformations chapter (6 SPEC, 4 BKS, 16 VER). The five chapters now
cover 102 unique SPEC, 51 BKS and 226 VER; 381 per-chapter anchor
occurrences (two shared cross-chapter VERs). Current-only and complete
preview 47552439290 passed with 104/68/121/26/62 exact controlled anchors,
canonical examples and links in both lanes. Actual Hugo source-only build
1.969 s, full current render 3.778 s; current search 45 pages (previous 65),
only chapter/index/matrix specification routes. Artifact 15946231860
independently CRC checked: 5,444 files, all 554 existing S99 candidate
family main-content anchors retained (381 controlled, 173 other), no
duplicates in the new chapters. Dev observed report links: 541 occurrences;
source-only candidate has none. Offline Chromium checks of index and five
chapters, at 1440 and 390 px in light and dark, no page overflow and working
native disclosures; external assets and JS excluded. Review found the
chapter cards should use the existing forge-route-grid layout, not a
new container class. Correct this and strengthen independent compatibility
anchor and incomplete-older-lane search checks before final qualification.
