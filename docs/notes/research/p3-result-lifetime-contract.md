# P3 — Current material result lifetime

Continuation of #947, following the design and five confirmed counterexamples
in #948 section 21 and research #1026, run 49229088201. The maintainer's
2026-12-14 continuation is interpreted as permission to prepare this bounded
internal candidate. S161 remains the accepted baseline; S162 is parked.
No new numbered step, public behavior or merge is authorized.

## Design and impact

Replace the live-handle set inside BodyExecution with a mapping to the
current producing result index. Retain the ordered result history and
separate historical feature bindings. On a validated transition, retire
consumed handles and assign every observed handle to the current index.
A retained or reused handle cannot revive an earlier result. A copy
retains source ownership. Partial loss invalidates the earlier complete
result; this change adds no partial-member selector.

Distinguish no material result (None) from a valid empty material tuple.
SolidExecutor uses the existing planned result role for that distinction;
RemoveCommand already validates that no material is returned. Preserve
all other response checks and the public frontend and neutral IR. The
Mitcad adapter already records its consecutive single-receiver results
and feature indices, so it needs no new command or planner.

Resolve a final root only if its index is unique, its result is material,
and all its handles remain owned by that index. Require the exact live
inventory. Historical feature lookups do not consult material ownership.
No new persistent saved-member identifier is claimed.

Production Forge comparison: no public API or IR delta. Pinned SCPF main
0baee90cba948910821673293c2c58b8c58673f5 remains untouched. This is a
CBPF execution invariant, not a claim of production feature parity.

## Ordered verification

1. Reuse the individual research oracles from #1026 on this independent
   candidate; retain the failing research branch unchanged.
2. Check complete and partial transfer, empty/no-result, unique roots,
   nonconsuming copy, independent owner scope and atomic failed transfer.
3. Run all source layers, including the Mitcad source integration tests.
4. Run all primary measured SolidCraft regression cases on this candidate.
5. Review the exact diff and evidence before deciding milestone and merge.
   #1027 remains an independent candidate; do not stack or merge it yet.

No consumer migration, command serialization, backend protocol,
public signature or archive change.


## Draft regression and review checkpoint

Source run 49229930716 passed 1859 unit tests (nine additional), 479
integration tests, seven architecture tests and all selected static/API
checks. The initial formatting-only failure was corrected without
changing test assertions.

Complete primary draft run 49230146886 on 65d7774e passed 1859 unit,
479 integration, 539 tooling, seven architecture and 741 measured
SolidCraft cases, with the pinned S161 runtime. Total check duration:
292.3 s, measured backend layer 218.9 s. The shared Mitcad source
checks pass; retired measured Mitcad cases were not executed.

The bounded internal candidate is suitable for formal review. Restore
the inherited build request, update the authoritative software
architecture description and submit for the existing Ready gate.
Keep ci.yml at S161. No new milestone, archive mutation, public contract
or merge is requested by this checkpoint. Only an explicit owner
merge can integrate the candidate. #1027 remains independent.
