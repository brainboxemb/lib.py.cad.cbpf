# Read-only probe fixture

Exact source and analytic contract from brainboxemb/2026-011-02.cad.solidcraft PR #357, pinned ede729177868378163913a698d741df550233fa7, models/components/mft_rail_corner_bracket/forge/. Do not merge this probe branch into dev: it temporarily changes the frozen S68 tree only to isolate native feasibility. No consumer changes. Final S70 must be a new independent snapshot after accepted S69.

Native evidence: run 47117783451 passed both new tests (343 native total), including the exact consumer model and all ten saved-design edits. All unit/integration/static/docs tests passed; the overall run failed only on Ruff formatting. The fixture is now formatted only (no semantic edits); original consumer source remains pinned above.
