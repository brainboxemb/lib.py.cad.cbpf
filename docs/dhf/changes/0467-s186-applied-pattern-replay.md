# Change Request 0467 — Applied pattern replay (S186)

**Decision:** Maintainer-approved correction on 26 December 2026.
**Category:** Functional bug fix in a new numbered milestone.
**References:** #1173, #475, #1170 / [CR 0466](0466-restore-s0185-boundary.md),
original CR 0464 and PR #1165.
**Predecessor:** Accepted S185, immutable snapshot
`3177c3db440c8f46563b26f11a132bf37f90311f`;
restored v0.2.0 product baseline `65940a99031c01b5792153838997848739eaa6a1`.
SolidCraft 0.61.0, unchanged.

## Objective and public contract

A model designer can add a single locating key or mounting post to a
plate, and then repeat that applied join using the existing pattern
methods. Select the exact operation that joined the tool to the receiver,
not the concrete geometry class that created it.

- Keep `Shape.linear_pattern(source, ...)`, `rectangular_pattern`,
  `circular_pattern` and `path_pattern` signatures, quantities and
  neutral IR unchanged.
- Support the measured immediate singular direct joins, including
  detached finite straight or rounded closed Path2D sketch extrusions
  in linear rows, boxes and cylinders in linear rows, and cylinders
  in rectangular, circular and path patterns.
- Permit a consuming Combine join only for a start-aligned,
  unreversed linear row without omitted instances.
- No migration for existing model sources; preserve existing cuts,
  revolved joins, body patterns, groups, mirrors, named selections,
  ownership and failure diagnostics outside this correction.
- Earlier intervening history, grouped and mirrored producer-dependent
  cases and Boss repetition remain restricted. Other seed/mode
  combinations with only planning tests are not measured CAD support.
  The broader geometry-independent composition work remains #475.

## Design and source impact

Reapply the reviewed implementation of CR 0464 exactly; no new
architectural changes in this recovery step. Its complete original
class diagrams, call signatures, module impact, command plan examples,
implementation sequence and verification design are available at
[the historical source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/docs/dhf/changes/0464-applied-pattern-replay.md).

| Existing owner | Intended correction |
| --- | --- |
| `pattern_sources.py` | Select a singular immediate additive operation; replace Draft-specific consuming-join eligibility with row semantics. |
| `translators/plan.py`, `shape.py` | Carry selected join demand in the existing plan; preserve exact operation and receiver identity. |
| `translators/booleans.py` | Reuse the existing receiver-bound extrusion lowering for eligible detached sketches; retain ordinary separate-tool ownership otherwise. |
| `translators/patterns.py` | Validate the actual join command, receiver and exact feature span; allow the measured consuming row. |
| `shell_faces.py` | Preserve the earlier shell face-lineage restriction. |
| Frontend and IR | Unchanged. No public method signature or schema change. |

No second operation registry, new translator, per-copy loop, runtime
upgrade or production Forge change. This fixes singular replay
admission, not all geometry-dependent composition.

## Compatibility comparison

Use the previously pinned production SCPF revision
`0baee90cba948910821673293c2c58b8c58673f5` as the comparison baseline.
The existing CBPF explicit applied pattern and ordinary body pattern
contracts are retained; this correction extends measured CBPF
behavior without changing the existing modeling spelling. The
historical comparison did not establish equivalent production
behavior for all these compositions. Do not claim production parity
or additional production capabilities; no fresh production execution
is included. MitCAD remains unchanged.

## Acceptance

1. Confirm restored MAIN and DEV product evidence under CR 0466.
   The S186 candidate may be designed earlier, but do not activate
   or integrate it until rollback acceptance.
2. Restore the exact product, API, specification, verification and
   test changes from historical CR 0464; compare the complete
   functional diff against the prior accepted implementation.
3. Set `ci.yml` to `step0186` with all five primary gates; retain the
   runtime and immutable S185 snapshot. Record S186 in the changelog
   with a tested modeling example and limitations.
4. Fresh Ready and permanent DEV qualification: exact receiver and
   planned feature identity, direct and consuming tool ownership,
   one measured solid, independent station/volume expectations,
   editable count and pitch, saved/reopened models, and existing
   negative and regression cases. Include the four extended consumer
   tests under the normal extended qualification. Preserve all prior
   assertions.
5. Verify the exact immutable `snapshot/step0186` and its matching
   archived evidence, then write a completion review and reconcile
   the plan/design log. Do not overwrite any historical snapshot.
6. Only after S186 acceptance, prepare the replacement package
   version v0.2.2, promote through reviewed MAIN and publish using
   exact MAIN evidence and the existing owner command. Retain the
   withdrawn v0.2.1 tag; never reuse that version. No catalog pin or
   external repository changes.
