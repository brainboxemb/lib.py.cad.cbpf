# Change 0093 — face-relative holes on signed sketch extrusions (#287)

Status: maintainer approved priority 2026-12-03, immediately after S69 Material & Appearance, before Text2D and Shell. S70 is reserved; Text2D moves to S71 and Shell to S72, subsequent reservations shift by one. Existing public spelling remains unchanged. This addresses a direct consumer blocker (brainboxemb/2026-011-02.cad.solidcraft#357).

## Scope and design impact

REQ-001/002/010/011/012/013/014/015. Preserve existing .top/.bottom, Hole/CountersinkHole.on(), local XY offsets, inferred inward direction and native + operator. No new public parameter or hardcoded world-coordinate workaround. The receiver is an independent sketch extrusion with signed extent; its authored orientation is derived from the sketch frame, while the actual outward cap and associative face frame must be resolved from observed native topology. For the consumer XY case, BOTTOM must be outward -Z and hole inward +Z, TOP outward +Z and hole inward -Z, independent of signed extrusion direction. Face-local XY mapping must follow the existing qualified native frame contract, not the arbitrary face pick point; verify actual world XY coincidence. Do not equate sketch normal with outward material direction. Distinguish local cardinal cap selection from explicit component-cardinal Face semantics. General rotated/nonstandard/composite reference scope requires separate evidence; reject ambiguous or missing caps rather than guessing.

Use accepted S69 as predecessor for implementation. Existing S68 read-only inspection identifies local_owner_orientation in backend/references.py as a failure boundary; review ShapeIR/ExtrudeIR/SketchIR orientation and exact native face-frame binding before choosing the minimal implementation. Reuse shared selection policy and existing native hole execution; no backend IDs in IR and no frontend kernel. Mitcad capability remains separate. Production comparison uses pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, existing face-relative and absolute hole API; consumer currently needs native signed extrusion support. No change to production or historical snapshots.

## Acceptance

- Independent XY negative extrusion: exact BOTTOM, native countersink d=5.5, head d=10.5, 90 degrees, through-all inward +Z, symbolic thickness; verify shaft and conical entry, actual XY.
- Independent XY positive extrusion: exact TOP, d=14 clearance, inward -Z, through-all, verify same world XY center for tool access. Use asymmetric offsets to catch mirrored axes.
- Qualify both holes before joining gussets; verify only their receiver is cut, neighboring solids untouched, one joined body, native history and analytical volume/topology; save/reopen and edit relevant dimensions including thickness and hole position without Python rebuild.
- Test signed extrusions, missing/ambiguous native support, explicit cardinal regression and existing primitive hole/face behavior. Retain native requests/results and independent geometric checks. Consumer qualification is separate and must use accepted S70 pin.
- Existing runtime and shared CI unchanged. Full step qualification and permanent dev gate required before downstream integration.


## Native feasibility evidence

Probe #290 run 47117783451 passed the two new native tests and all ten
saved edits of exact consumer source pinned ede729177868378163913a698d741df550233fa7;
overall failed formatting only. Corrected probe head
52f7dad844ee4c38bc96335a7593506a62e027df, run 47119105527, passed every
layer (968 unit, 51 integration, 75 static, 343 native, 1 docs; 26 composition).
The temporary S68 probe must not merge. S70 draft #292 repeats this evidence
on a new independent snapshot after S69; rebase and final qualification
required before a consumer pin.

S70 candidate #292 focused run 47120440626 passed 1467 tests (990 unit, 51 integration, 75 static, 350 native, 1 docs), 26 composition cases. Rebased only S70 tree onto accepted S69 90d0155c54943132a8269d821fe5d01fc9566e2f, with predecessor tree verified identical. Exact head bf51a8b44f12e2b347de8bca62869be3c90f28c0 full 47121327093 passed. Squash merged dev 2fe9ed89f56c48c2efeeef854a9750df6a4a4465. Permanent run 47122340318 passed 1467 tests and published the all-green non-exploratory step0070 manifest at that exact SHA. #287 closed. Consumer may pin S70 and qualify #357 independently. #296 read-only follow-up investigates combined native material and holes, not a blocker for the accepted S70 geometry.
