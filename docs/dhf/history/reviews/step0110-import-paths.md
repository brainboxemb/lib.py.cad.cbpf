# Step0110 — Configurable model import paths: completion review

Accepted 2026-12-06. [#556](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/556),
[Change 0241](../../changes/0241-import-paths.md), [PR #557](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/557).
Written after permanent primary, extended and exact archive verification.
UTC timestamps; elapsed wall time is not measured active engineering time.

## Delivered scope

The maintainer rejected a new package layout and individual-symbol imports.
The actual catalog contains models/components/<name>/cbpf/*.py and similar
assembly directories. Configure ordinary Python module directories:

~~~python
from cbpf.forge import Forge

forge = Forge()
forge.set_import_paths(["models/**/cbpf"])
model = forge.load_file_model("model.py")
~~~

In the model: import HubPanel; model = HubPanel.Hub75Panel(...).
A reusable file can simply be HubPanel.py. No __init__.py, package manager,
custom import finder or model syntax. Existing direct imports still work.
Both load_model and load_file_model use the configured context. CLI accepts
repeated --import-path. Preserve compiler, IR, backend and native behavior.
Production source_loader's scoped Python path/cache approach was inspected
before implementation.

Implementation decisions: explicit paths, * and ** glob expansion; resolve
relative to configuration-time cwd, preserve pattern order, sort directory
matches within a pattern, remove duplicates, first matching module wins.
Missing directory matches are an atomic structured error; [] clears;
get_import_paths returns resolved directories. Existing literal directories
with bracket characters are accepted. Temporarily scope sys.path, flat
module cache and bytecode setting, restore on success/error; refresh
import caches. Reject names shadowing CBPF or Python core modules.
No filesystem access for unconfigured source loading is added by this
feature. These are trusted serial host model loads, not a sandbox or
concurrent interpreter isolation. No project TOML, Remote configuration,
RustPython/WASM filesystem claim or actual catalog migration.

## Chronology

| UTC | Observed event |
| --- | --- |
| 15:48:43 | Maintainer approves new import-path step after S109. |
| 15:48–15:51 | Verify S109 permanent primary/extended/archive, write S109 review and reconcile deferred #210. #555 merged. |
| 15:52:37 | Create #556, inspect production local import context and actual catalog/host loader. |
| 15:54–15:56 | Record Change 0241, implement host paths, unit tests and docs. |
| 15:56:07 | Draft PR #557 created. |
| 15:56:10–15:56:42 | Source preflight fails Ruff formatting; automatic developer pilot hits same cause. |
| 15:57–15:59:51 | Apply exact formatting diff, cover literal path metacharacters and actual repeated CLI globs. Focused source feedback passes, no native execution. |
| 16:00:07 | PR ready; full native qualification begins. |
| 16:00:09–16:03:55 | Full candidate passes, three native workers. |
| 16:04–16:05 | Merge guard detects independent publication merge to 49535e22. Disjoint paths verified; refresh exact tree without product diff change. |
| 16:05:28–16:10:43 | Required refreshed full primary passes. Source pilot and independent modules pass. |
| 16:11:42 | Existing merge policy accepts #557, exact current-head/base evidence. |
| 16:11:54–16:17:36 | Permanent primary, evidence, archive, agent projection and Pages dispatch succeed. |
| 16:16:42 | Immutable archive commit, exact merged and qualified tree. |
| 16:16:28–16:19:06 | Extended qualification passes. |
| After 16:19:06 | Write final review and update roadmap on Markdown-only follow-up. |

Approval to archive timestamp: 27m59s. This is wall-clock elapsed,
including S109 documentation, two native PR runs, permanent CI, review
and waiting, not active engineering time. During CI inspected actual
catalog import collisions and native batch integration route, raw S109
sheet evidence and S110 source JUnit. The final gate dependencies also
required deliberate synchronous waits after independent work was exhausted
(at least 205 seconds of successful explicit waits, plus one timed-out wait
and subsequent extended waiting). No claim of uninterrupted productive
work or work between sessions. No interim user-facing progress report in
this work interval; ordinary failures were handled without asking the
maintainer to continue again.

## Qualification measurements

| Run | Candidate/scope | Wall s | Qualification / native s | Result |
| --- | --- | ---: | --- | --- |
| 47669931335 | 12552239 draft | 32 | 1.2 / not run | Failed: Ruff format |
| 47670087057 | abf9ae44 focused | 122 | 96.3 / not run | Passed |
| 47670309060 | abf9ae44 ready | 226 | 185.1 / 105.9 | Passed, superseded base |
| 47670884958 | d6fbc230 ready | 315 | 278.8 / 158.2 | Passed, exact refreshed head/base |
| 47671542558 | a77105bf permanent | 342 | 224.0 / 122.5 | Passed, archive and dispatch |
| 47672018921 | a77105bf extended | 158 | 92.5 / 59.2 | Passed, 3 native |

One failed PR qualification versus S109 two and S108 twelve. Formatting
was still an avoidable defect; the developer pilot also failed from
the same formatting cause. Reusing the cheap source route avoided native
feedback during implementation. Actual five new loader unit cases and
one CLI integration case passed; focused artifact 15996426878 JUnit test
body durations 0.012, 0.014, 0.005, 0.001, 0.002 and 0.144 s, total
0.178 s. Focused total 96.3s includes pre-existing broad gates. The automatic
developer workflow pilot also ran overlapping cheap checks (122.861s
overall); it was not manually requested. No new native tests or modified
native assertions.

The extra full run was required because independent publication tooling
merged while ready S110 CI was executing, despite coordination request
in #525. Changes in 24 paths were disjoint from S110's 13 paths, with 14
additional tooling tests. Retain the exact-head/base gate; the coordination
cost was 315s wall of refreshed qualification, rather than a feature
failure. Runner/shard variation also exists: native 105.9,158.2,122.5s
for unchanged S110 geometry. Do not attribute this solely to the
publication change or to import path configuration. S110 permanent
224.0s vs S109 270.7s, improvement 46.7s; native 122.5 vs 155.8s,
improvement 33.3s. No isolated matched-run benchmark.

## Exact acceptance evidence

- Final candidate d6fbc23085245b7ef7299fb7cc61534108bad34f.
- Accepted source a77105bfe7f81c0ecb9ad80f1365255fe07bf8d1.
- Permanent [primary](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47671542558),
  [extended](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47672018921).
- Primary build/dev manifest at a7946a445e6d871871b425eb772659ecca9083c8:
  exact source, passed all primary gates. 1501 unit, 73 integration,
  378 tooling (10 skipped), 5 architecture, 487 primary native.
- [snapshot/step0110](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0110)
  d17d63ae42947a008421ad4675164cb48761a9f5; tree
  285d5a34b64a8393b828842acec6da81c60764d4; identical to PR merge and
  accepted source. S109 archive unchanged.
- Extended 3 passed. Agent projection and Pages dispatch succeeded;
  actual deployed website not independently inspected. No main promotion.

## Consumer handoff and review

Actual catalog has 76 Python files directly under cbpf dirs; repeated
component.py, materials.py, verification.py and model.py. Keep existing
model.py entrypoints; name only reused library files distinctly, e.g.
HubPanel.py. Standard module lookup is by filename, no automatic aliases.
The existing SnapshotBatch.session owns one persistent Forge engine per
role; native.py uses /workspace cwd and read-only repo mount.
Configure the existing build engine once with models/**/cbpf; no new
native process, no additional PYTHONPATH plumbing. Catalog #68 pin-only
S109 pass observed; actual S110 catalog migration is a separate acceptance
and not claimed here. Runtime runner uses Forge.load_model with no
configuration, so unchanged default path; host/runtime integration
requires its own qualification if requested.

Improvements: verify formatting before push; preserve source-only
feedback for source changes; coordinate merge windows before ready
full runs, not after another track has changed the base. Existing
merge guard correctly prevented stale acceptance. Maintain honest
active/elapsed distinction and final report only after archive. Technical
scope accepted; no new step reserved without maintainer priority.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S109](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0109/manifest.json) | [S110](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0110/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 270.1 | 223.1 |
| CAD phase (s) | 155.8 | 122.5 |
| CAD cases | 487 | 487 |
| CAD workers | 3 | 3 |
| CLI launches | 750 | 750 |
| Tooling (s) | 51.2 | 44.3 |
| Unit (s) | 9.2 | 7.3 |
| Source integration (s) | 2.1 | 1.8 |

Qualification was 46.9 s shorter; CAD was 33.3 s shorter. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_composed_cut_pattern_saved_edits` (22.0 s) and `test_native_composed_seat_on_orthogonal_arms` (17.2 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 487 common cases: 440.4 → 348.8 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 0.80 across 480 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0109/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0110/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
