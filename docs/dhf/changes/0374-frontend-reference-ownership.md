# Change 0374 — Frontend reference ownership

Issue #836, part of #809. Ordinary internal organization; no milestone
advance or new modeling behavior. Implementation follows permanent
acceptance of #834 (A03a).

## Owner and design

Place the existing frontend geometric-reference modules under one owner:

| Existing source | Destination under references/ |
| --- | --- |
| named_references.py | named.py |
| provenance.py | provenance.py |
| construction_plane.py | construction_plane.py |
| axis_line.py | axis_line.py |

Named collections and authored contour provenance describe references;
they are not actual SolidCraft topology. The construction plane and
axis line convert authored scalar coordinates into neutral intent.
Keep public AxisLine identity through the root export and API inventory.
Do not move neutral reference semantics or backend observation here.

Move the existing Shape._normalize_edges implementation into the named
reference owner. Shape still owns operation application, ownership check,
feature capture and root registration. The helper uses the existing
owner's vertex/segment properties, with only a type-checking body import.
Retain lazy collection access for each member: constructing both
collections eagerly could introduce failures for unused ambiguous names.
Preserve union order, exact source/index identity, wildcard expansion,
de-duplication, diagnostic code and unchanged non-named selectors.
Do not introduce a new selection registry, generic mixin or CAD query.

```mermaid
flowchart TD
    Body["Shape modifier request"] --> Owned["Existing ownership check"]
    Owned --> Named["references/named.py: normalize authored selector"]
    Named --> Kind{"Selector kind"}
    Kind -->|Union| Members["Resolve each member in order"]
    Members --> Named
    Kind -->|Vertices or profile| Collection["Read requested named collection"]
    Collection --> Exact["Match name or exact source/index; expand wildcard"]
    Exact -->|Invalid| Error["INVALID_EDGE_SELECTION"]
    Exact -->|Valid| Intent["Normalized neutral Edges"]
    Kind -->|Other| Intent
    Intent --> Apply["Shape creates EdgeModifierIR and registers result"]
```

## Verification

1. Confirm A03a permanent qualification and current DEV. Inspect direct
   consumers and actual documentation bindings; update implementation
   paths, not public API contracts or historical evidence.
2. Relocate the four modules and existing edge normalization in a bounded
   implementation. Compare definitions and algorithm against previous
   code; verify only intended import paths and method-to-function
   adaptation differ. No new runtime dependency from references to
   concrete body/primitive constructors.
3. Preserve existing named-reference tests (foreign equal contour,
   wildcard, ordered collections, sketch move, ambiguity), plane and
   revolution contracts. Add an independent mixed-union selector witness
   with expected member order, duplicate-name handling and exact source
   rejection; verify a failed application does not modify authoring roots.
4. Update existing architecture path/import checks and software
   architecture owner map and flow. Keep existing API, test identifiers
   and qualification inventory unchanged. Run focused, full exact-head
   Ready and permanent qualification. No new historical snapshot.

This is preparation only. Pattern source preparation, sketch/component
decomposition and neutral IR ownership remain separate bounded changes.

## Candidate implementation

A03a permanent primary 48382664136 and Extended 48383721796 passed
at DEV a48d0972. The reference module relocation preserves the three
other modules byte for byte; named selection now calls the same
algorithm with an explicit owner. The three existing Shape call sites
retain their application and registration order. Added mixed-union,
unused-collection and public AxisLine identity witnesses; extended the
existing architecture checks. Candidate CI and evidence review pending.

Draft 48387239831 stopped at two formatting differences; applied the
reported Ruff formatting without changing the algorithm or assertions.
A02 run 48378524715 had successful primary qualification and Pages
request, but its independent agent publication stopped because DEV
moved. The workflow's overall failure was not a primary test failure.

Draft 48387719517 was rejected before qualification because the PR
checkout did not match its event parents after the independent DEV
advance. Synchronize with eabcc3e4; the intervening infrastructure
changes have no overlapping paths with this slice. Extend the existing
architecture reading guide and distinguish the actual candidate tree
from remaining work. No new documentation system or public contract.

Draft 48388058616 passed lint, format, typing (321 files), eight
architecture tests, the public API check and composition contract.
The test-description contract rejected a missing Given/When/Then in
new regression docstrings. Add the independently stated scenario and
expected result to each new test; no assertion changes.

Draft 48388395661 passed 1,682 unit tests, eight architecture tests and
all selected source and API checks. Full Ready 48388613201 passed at
head d94b448a and base eabcc3e4: 1,682 unit, 189 integration, 512 tooling,
544 SolidCraft integration cases and all configured gates. Independent
source comparison confirmed identical Git blobs for the three moved
reference modules, the same Shape class outside the extracted method
and three adapted call sites, and the same selector algorithm after
method-to-function adaptation and formatting. DEV advanced through
I039 #815 while Ready was running; synchronize with b6ee7a25. The
three changed paths from I039 do not overlap this slice. Fresh Ready
qualification is required; the earlier pass is not current-base acceptance.
