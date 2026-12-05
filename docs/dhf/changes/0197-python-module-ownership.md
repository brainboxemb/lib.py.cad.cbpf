# Change 0197 — Python infrastructure module ownership

Maintainer-approved 2026-12-05, issue #479. Use the same independently
owned module layout as Production Forge (912d0a44) and the CAD catalog
(8aff6948): modules/<id>/{ci.yml,pyproject.toml,src,tests}.
Keep the product package src/forge, product tests, public API, example
files and accepted S97 snapshot unchanged. Site current/history roots
remain separate. No OO product refactor (#477) in this change.

## First independent slice: CI change classification
The existing standard-library-only classifier and its five real-Git
tests are independent of DHF/Pages, so this is a small initial module
rather than a dependent implementation on an unaccepted branch.
Move .github/actions/software-changes/{classify,test_classify}.py to
modules/ci/src/forge_dev_ci/classify.py and modules/ci/tests/test_classify.py.
The composite action becomes a thin bootstrap to the owning module.
Keep all classification decisions and five test assertions unchanged.
Use explicit type hints and the Stepdown Rule. No external runtime dependency.
Keep old pinned historical workflows runnable with their original tree.

## Checkpoints
1. Record this change before code and keep the independent candidate based on
   accepted S97; do not merge before the #469 documentation delivery.
2. Run all real-Git regression tests and prove standalone installation/CLI.
   Verify no policy gate is weakened and no duplicate Python owner remains.
3. Refresh against integrated DHF layout and the immutable-evidence guard
   after #469. Add only the exact moved classifier/bootstrap paths to the
   maintenance path allowance; preserve the full exact-head primary gate.
4. Proceed with shared contracts/verification, documentation, build,
   archive, Pages and merge-policy in dependency order, preserving their
   test ownership and identities (see #479). Do not claim completion until
   independent module installation/tests and actual site output pass.

Local independent module proof: exact head e5d288bc, Git blob IDs verified
against local copies; original five tests passed directly and from an
installed wheel, CLI emitted software=true. Python 3.13.5/setuptools 82.0.1
(no build isolation); repeat with CI's Python 3.12. Documentation candidate
#469 is now policy-squashed at a617a3a4; synchronize without changing product
or accepted archive, and keep permanent qualification independent.

## Physical package boundaries

S97 product fixtures import forge_dev_tools.native_batch. Preserve the existing
import namespace and CLI entry points rather than changing frozen product
tests or adding forwarding packages. Six independently installed distributions
contribute disjoint paths to the PEP 420 forge_dev_tools namespace:
common, verification, documentation, build, archive and pages. Each owns
its own src, tests, pyproject and ci metadata; no root __init__.py that
would mask other owners. CI and merge policy use their own standalone
names. Actual declared distribution dependencies express the import graph.
Move junit_identity to the pure common module, retaining the existing
native_parallel import for clients. Keep the existing test ownership and
assertions; map old tooling JUnit paths to new module paths explicitly.
Do not use a generic tools package that silently includes all other owners.

Install the selected local module distributions together for primary
qualification; Pages installs only Pages and its documentation/verification/
archive/common dependencies. Workflows which check out an older immutable
source retain their original tools bootstrap. Use explicit module source
paths where no install is needed. Move native-test-weights.json to build.
Current and history Hugo roots remain under site, outside Python modules.

## Independent qualification checkpoints

- Preserve the exact qualified dependency pins and first pass the focused
  source-only primary qualification (static/unit/integration/docs).
- Exercise each installed module in a fresh environment with only its
  dependency closure; the independent read-only workflow exposes separate
  results and manual single-module selection. Pages must not install build.
  The existing qualification scope test exercises the build-owned model
  collection plugin, so retain its complete test file under build ownership.
- Relocate merge-policy implementation byte-for-byte; only the test import
  and workflow bootstrap change. Keep the existing primary gate and trusted
  default-branch checkout. Do not edit main as part of this dev candidate.
- Check all prior JUnit cases with the relocation map, independently render
  Pages, then run full primary once on the final candidate and verify the
  immutable S97 snapshot and build/dev evidence refs after policy integration.
- The chapter-oriented specification presentation is a subsequent work
  package. Preserve existing specification IDs and source files in this change.

Final source review found the Pages active-qualification signature still listed only the legacy tools root. Include the current modules root as well and prove both layouts using real Git commits. This prevents a future module change from being mistaken for unchanged qualification inputs. No historical signature is removed.
