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
