# Change 0370 — S136 archive recovery

Issue #816. Review candidate, not an accepted change. The modeling
maintainer directed S136 completion before source reorganization #809.
The test track is holding integration while this archive issue is resolved.

## Failure and exact evidence

S136 source 154e257e8fbe91a8156857102e8d8748defd9530 is integrated.
Ready 48343905740 and permanent qualification job 148449443316 passed
1,700 unit, 164 integration and 544 SolidCraft cases, plus all other
primary gates. Published evidence ee89af50624466d03eab3dc40994c0133157d395
is bound to the exact source. Extended 48346048869 passed.
Archive job 148453367327 refused the step order: the archive tip is
step0133 at e516b0b0abac87a47db8391dfc7f788f4bbbefd6. No step0136 tag exists.

S134 (#752/#781) was an investigation, S135 (#784/#786) architecture
documentation. Neither accepted a product milestone. The agent omitted
their non-accepted numbers from the existing explicit archive policy
before advancing the marker. No modeling failure is indicated.

## Proposed correction

Record these two non-accepted numbers in the existing PARKED_STEPS
set alongside the prior S91 precedent. Do not invent intermediate
snapshots, renumber existing milestones or permit arbitrary gaps.

The existing explicit archive recovery mode must be able to apply
the trusted current archive policy to a previously qualified modern
source. Automatic archival retains the exact accepted revision's
implementation. Legacy recovery retains its existing implementation.
For explicit modern recovery, select the trusted workflow checkout's
common and archive source roots. Install only their declared external
dependencies through existing source_setup; do not install or import
accepted-source packages. Use Python safe-path mode and the accepted
checkout as the working directory and source data. No source edits,
injected arbitrary skipped numbers, direct tag creation or force push.

Retain exact source/evidence SHA validation, full primary manifest,
ancestry, prior tag/tree checks, ordered archive and atomic push.
The workflow passes only whether existing explicit recovery mode is
selected, not a caller-provided policy or module path.

## Verification and release

- Test real Git archive remotes with zero, one and two explicitly
  non-accepted steps; reject unapproved gaps, parked tags and altered
  archive trees. Preserve original test cases.
- Test explicit recovery module selection, unchanged automatic and
  legacy paths, incorrect checkout rejection and exact source/evidence.
- Verify current history rendering and maintenance share the explicit
  non-accepted set. Trusted history dispatch uses MAIN, so coordinate
  a narrow approved policy synchronization; do not promote unrelated
  modeling changes.
- Qualify the repair through existing gates. Review and approve the
  archive recovery change before integration. Use existing explicit
  archive dispatch on DEV with the original exact source and evidence.
  Verify the immutable tag/tree, publication and agent/history results.
  No replacement of qualified evidence is requested.

No recovery execution or archive success is claimed here.

Archive-owner review in #816 agreed with this explicit recovery route,
trusted common/archive roots and the narrow MAIN policy synchronization.
The candidate remains draft; no recovery or history publication executed.
