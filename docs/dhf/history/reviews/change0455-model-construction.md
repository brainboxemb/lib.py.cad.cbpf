# Change 0455 — Shape, Sketch and model construction

## Result and compatibility

[Change Request 0455](../../changes/0455-sketch-package-ownership.md) is implemented through [PR #1133](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1133), accepted on DEV and promoted through [PR #1149](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1149) and the reviewed [resolution #1150](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1150).

The model author retains existing geometry and modeling calls while the
implementation separates temporary authoring state from the completed
geometry and assembly definitions. No additional CAD operation or runtime
upgrade was introduced. Explicit type imports and direct IR consumers
must migrate: the old SketchChain/OpenSketchChain and
SketchPattern/SketchProfileSelection types are replaced by PathBuilder,
Path2D, OperationReference and ProfileSelection as applicable. Open paths
are stored with sketch entities; local references distinguish entity and
operation indices. The enclosing serialized pattern sequence remains.

## Implementation and reuse

| Owner | Delivered change |
| --- | --- |
| Shape and IR | Common planar/solid geometry contracts; original geometry and ordered authored operations retained. |
| Sketch and Path | Temporary builders separated from completed SketchIR; one PathIR and vertex model; exact local source references. |
| Solid operations | Typed construction functions for extrusion, revolve, sheet metal, Boolean/application, transformations, patterns and modifiers; original material registration transaction retained. |
| Component and occurrence | Temporary roots released on success or failure; exact linked definitions, registration rollback, placement and joint ownership. |
| Compiler/backend | Original completed objects enter ModelIR; ordered sketch operations consumed directly. Existing SolidCraft command/capability boundaries retained. |

GitHub reports 416 changed files for PR #1133, 12,700 insertions and
6,745 deletions. The pre-Ready Git-tree comparison counted 431 added,
removed or modified paths (including both sides of renames); source:
22 added, 10 removed, 90 modified; tests: four added, 151 modified.
Shape3D lost 422 lines, but total source grew through explicit typed
operation functions and retained public method signatures. File size
alone is not evidence of improved architecture.

## Acceptance and source identity

DEV merge: `7e9606cf5c1e4c99a0b569aba72eeab2a15fa560`.
MAIN promotion: `da04c1bc35ba09093ea570179e8b3f57b850e9c5`.
The promoted tree is exactly `18a73af2e884b7fa2c118dc363372eb8c11f1dab`,
with both original branch parents retained. S185 remains the active
milestone; snapshot `3177c3db440c8f46563b26f11a132bf37f90311f` is unchanged.

All four principal test groups passed on both synchronized lanes:
2,773 unit, 517 source integration, 13 architecture and 972 SolidCraft
cases (4,275 total). Static, API and composition gates also passed.
The eight selected Ready package owners and browser verification passed;
both permanent runs' six selected package owners passed. These checks
do not establish full downstream catalog or remote compatibility. The
targeted external source search found no direct consumers of the retired
names; it was not a downstream CAD build.

## Execution efficiency and improvement

Times below are observed Actions wall durations, not active developer time.
PR opened 2026-12-19 10:44:17 UTC; DEV merge 2026-12-20 20:08:02 UTC;
MAIN merge 2026-12-21 06:26:53 UTC. The overnight interval before the
authorized merge was not measured as productive work.

| Phase | UTC start | Duration (s) | Evidence |
| --- | --- | ---: | --- |
| Final Draft | Dec 20 19:44:44 | 406 | [50671366371](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50671366371) |
| Ready, exact evidence reuse | 19:59:45 | 58 | [50672888842](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50672888842) |
| Ready packages | 20:01:08 | 151 | [50673055090](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50673055090) |
| Ready Pages/browser | 20:04:00 | 183 | [50673362903](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50673362903) |
| DEV merge | 20:07:29 | 53 | [50673747332](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50673747332) |
| Permanent DEV | 20:08:19 | 472 | [50673835699](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50673835699) |
| DEV packages | 20:16:33 | 91 | [50674712735](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50674712735) |
| DEV results publication | 20:18:38 | 157 | [50674938989](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50674938989) |
| Resolution Ready | 20:18:32 | 388 | [50674929913](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50674929913) |
| Resolution packages | 20:25:22 | 116 | [50675651641](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50675651641) |
| Resolution Pages/browser | 20:27:44 | 166 | [50675893563](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50675893563) |
| Resolved MAIN merge | Dec 21 06:26:11 | 49 | [50742881424](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50742881424) |
| Permanent MAIN | 06:27:50 | 437 | [50743099056](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50743099056) |
| Permanent synchronized DEV | 06:28:02 | 343 | [50743126579](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50743126579) |

Independent package runs [MAIN](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50744126255)
and [DEV](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50743977936) passed.
The two final permanent product runs overlap in wall time. CAD phases
were 323.1 s on MAIN and 235.6 s on DEV, four workers each, with the
same 972 selected cases. This demonstrates host/execution variability,
not a measured architecture speedup. The previous archived S185 CAD
phase was 280.6 s for 971 cases. The 180 s objective remains open.

Avoidable failures in the implementation included retired imports,
formatter and test-description errors, and early-bound registration
imports that bypassed the existing rollback observer. Those were
corrected rather than relaxing gates. The PR's most recent Actions
page contained 32 primary attempts (20 failures and 12 successes);
earlier attempts are not included in that partial inventory. Exact
work intervals and avoidable interruption counts are unavailable.
Future work should use repository-wide consumer checks and local
format/contract verification before submitting expensive candidates.
The initial resolution Draft failed on the inherited branch-specific
build override; the normal Ready path verified the unchanged tree.

## Delivery follow-up

Both permanent product and package checks are complete. Current
evidence publication on the synchronized revision passed in [MAIN delivery](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50744379574)
and [DEV delivery](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50744232528).
Stable history previously contained 137 pages and DEV contained 185.
The existing [history receiver](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50744551338)
rendered and published all 48 missing pages; both lanes contain 185 step
index pages in the deployed Git tree. Both Extended runs
[MAIN](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50744553902) and
[DEV](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50744547703) passed. The
immutable S185 snapshot is unchanged. No new history snapshot, software
changes or CI gate.
