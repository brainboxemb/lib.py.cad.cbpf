# Change 0256 — Distinguish changed debt and missing passing evidence

Refs #374 (T07), Change 0132. Working base
`da17dcde881fbe34f08d87d6a70ab0acc036af87`. Remains advisory; no acceptance gate, exception schema,
selection rule or product change. No new milestone allocation.

## Design impact

The existing verification_delta report separates unmapped declarations
from missing execution evidence per logical TEST ID. A VER may have
multiple TEST links, so one omitted test does not imply that the VER
has no passing evidence. Report the exact mapped VER IDs for which
none of the linked tests has an observed passed case. Also report
remaining baseline debt whose verification record or linked functional
or backend clause changed. Existing debt is not automatically approved
when its meaning changes.

Both fields are additive to the existing schema 1 report. Focused
candidate results remain diagnostic, not failed obligations. Do not
infer assertion adequacy, remove old debt, enforce a threshold or
introduce a new artifact, configuration file or dependency.

## Work plan and acceptance

1. Reuse existing validated evidence, stable IDs, changed-clause analysis
   and declared links. Compute two sorted ID lists by set operations.
2. Extend the existing synthetic tests: focused omission, multiple links
   with at least one passing case, remaining changed versus unchanged
   debt, and indirect backend realization of a changed functional clause.
   Existing results and validation remain unchanged.
3. Exercise the same report against retained permanent S111 and the
   fully qualified #571 candidate. Expected existing two unmapped Tube
   IDs, no mapped VER without a passing case, and no changed debt.
4. Qualify through existing module and source checks; no new native
   case or gate. Review candidate before any enforcement proposal.
