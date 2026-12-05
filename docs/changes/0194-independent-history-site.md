# Change 0194 — Independent history site: stable renderer delivery

Refs #467 and #469, maintainer priority 2026-12-05: make the already
qualified website visible on Pages without waiting for S97 or replacing
accepted S96 evidence.

The default branch already owns the independent Pages renderer and its
workflow (including shared PR output refresh). Deliver only the renderer,
theme inputs, Pages-specific tests and the read-only history policy
dependency from exact qualified #469 head debd5f0d. No DHF source move,
CAD API, model, archive/tag, qualification policy or dev/build/dev
changes on this branch. Retain the existing main publication workflow
and owner-only squash policy. Main still contains legacy step0001; its
existing cheap stable qualification may refresh current build/main
evidence under normal policy, never build/dev or accepted archives.
Do not classify software as Markdown-only or bypass a required check.

Keep the main PR preview read-only and use permanent qualified source and
evidence for the website. Do not copy the candidate specification
preview producer (dependent on newer dev contract-generation tooling).
The normal shared PR evidence lane remains supported. Copy no CAD
generation or execution code. Share the existing parked-step decision
as a small read-only policy constant; no new archive registry.

Acceptance: run the existing main primary qualification and actual Hugo
preview; confirm search isolation, historical redirects, parked S91,
source/evidence provenance and cache manifest. If successful, integrate
via the current owner-authorized merge policy, observe independent
Pages publication and verify the actual hosted /dev/history/ route.
The complete DHF/test-track candidate #469 remains separate for the
next compatible dev delivery. Avoid dispatching the obsolete dev
renderer over the new website before that delivery; coordinate the
modeling owner. No extra permanent branches.
