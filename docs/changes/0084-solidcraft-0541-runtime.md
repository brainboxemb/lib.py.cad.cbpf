# Change 0084 — SolidCraft 0.54.1 runtime qualification (S60)

Maintainer requested priority 2026-12-03, #246. Follow the established independent numeric runtime migration step (change 0064). S59 is accepted and permanently qualified. Docker owner issue brainboxemb/docker.cad.solidcraft#44 targets runtime v0.3.11, SolidCraft upstream v0.54.1 at c8cf30aafdb524964e11f46a48bc2ccd4009da0f. At planning the latest published Docker release is v0.3.10; do not pin the unpublished image or substitute a moving edge tag.

## Qualification contract

Copy accepted step0059 into step0060 after runtime release is published and smoke-tested. Rename package and integration metadata assertion; initially change only the SolidCraft pin. Retain the exact Mitcad digest, batch harness, check graph, native test selection, modeling source, API, examples and geometry assertions. Capture the observed image ID, repository digest and CLI version. Run all required gates, including the same 305 native test nodes. Repair only proven compatibility problems; report regressions separately, no tolerance relaxation. Preserve historical snapshots, runtime pins and original saved-design bytes. Exercise actual 0.53 saved design migration (including thread model if available), native edit/save/reopen, fillet followed by hole/pocket/chamfer and existing feature identity evidence. Consumer/plugin qualification remains separate.

## Performance comparison

S59 accepted dev 9d9236814fdf7fb5737f4a063252feb16512946a:
- Ready full run 47069691876: 206.6s runner, 148.69s native.
- Permanent run 47070352376: 172.30s runner, 122.56s backend, 2 batch containers, 418 SolidCraft and 4 Mitcad CLI launches, summed CLI time 86.59s.
- S58 full run 47064511607: 320.7s runner, 207.41s native, before infrastructure optimization. Not the controlled baseline for this kernel change.

Compare exact same existing native node identities, geometry results, per-test times, backend and full wall times. Prefer repeated paired runs on the same runner with identical harness and image pins except SolidCraft; retain separate evidence for additional migration tests. Compare per-role timings where available from runtime-batch.json. 0.54 improves repeated validation after blends and offset geometry; 0.54.1 also fixes old thread document opening, per upstream/runtime owner notes. No assumed speedup or hard timing threshold. Do not mix more infrastructure changes into the first comparison. S61 composition draft #243 must be rebuilt from accepted S60; Text2D S62, Shell S63.

## Readiness

Blocked on published immutable Docker v0.3.11 and exact release evidence. No runtime pin or implementation changed at planning.

Release readiness confirmed: Docker v0.3.11 published 2026-12-03T09:22:25Z with smoke-tested images; tagged versions.env confirms SolidCraft 0.54.1. Candidate #248 at fef863f1cc6fbd214425a4c9768ac304490f054f, full qualification 47076243089. Includes actual published S59 0.53 modeled M6 thread fixture (blob fd0924dde03b3d534b2856a9823ed6823bdd75d8), separate from the 305 original native tests. Arbitrary custom thread migration not yet proven. Mitcad digest and all shared execution tooling remain unchanged.

Accepted S60: exact-head full run 47076243089 passed all gates (1338 tests, including 306 native), observed SolidCraft 0.54.1 and released digest sha256:558ed1e01eee94607f0eb568dc2e37c77c1c66c4385a3f90a8d5cdb551ab5039. Runner 229.1s, native pytest 163.01s, 424 fresh CLI launches in two containers. The actual published 0.53 modeled-thread design reopened and resaved successfully. No new compatibility repairs or tolerance changes. Merged dev 26f8e3c144872c92e1144ca3ce02035609798ec3; permanent run 47077415025 pending. Cross-run comparison against S59 does not demonstrate a speedup. Controlled benchmark remains open. S61 candidate reconciled onto accepted S60 in #243.

Permanent run 47077415025 green (199.22s manifest runner, 142.97s native pytest). All 305 old JUnit identities match; additional modeled-thread migration 1.996s. Distinct hosted runners: common test time 121.632s -> 140.151s, not causal. First same-runner pair #250 / 47077804706 passed: S59 305 tests 124.94s; S60 306 tests 107.33s (14.1% lower despite added test). Reverse-order benchmark started; no general kernel speedup claim.

Reverse pair 47080097842 also green, S60 first 118.05s (306), S59 second 99.03s (305). Both pairs show the second run faster. Aggregate native test elapsed time across two pairs S59 223.97s, S60 225.38s (0.63% higher; extra S60 migration case included). Order/cache/runner effects overwhelm any conclusion of overall kernel improvement. All original native identities remain proven from permanent evidence. No general speedup or slowdown established. Keep further controlled per-feature benchmark optional, not an acceptance requirement.
