# Step0107 — CBPF identity migration

Candidate #526 / Change 0223. Accepted S106 source `4e1777810c4a606999a78c7e9c0fe58d9a4865d6`, permanent primary passed, immutable snapshot/step0106. Production parity baseline remains `538faa7e999b5b40c111d1a7c105bbceb15c7ce5`; production scpf is not changed.

The intended public change is the distribution/import/CLI identity `cbpf` and repository `brainboxemb/lib.py.cad.cbpf`. All S106 modeling behavior, logical specifications/tests, neutral IR, backend commands, saved edits and native artifacts are retained. Historical snapshots use their original `forge` package; documentation and example tooling resolve the namespace from the selected snapshot, not from whichever package happens to be installed in the host interpreter.

No new geometry, drawing, runtime protocol or consumer migration feature is included. The old import is not provided as an active compatibility package. Internal tool package names and the existing Forge engine class stay unchanged. Remaining production gaps from S106 remain deferred. Drawing (#522) is proposed S108 after accepted S107. Stable promotion and first release remain separately reviewed. Qualification pending.
