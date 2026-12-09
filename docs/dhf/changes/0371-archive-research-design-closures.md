# Change 0371 — Archive research and design closures in chronological order

Issue #816, supersedes Change 0370's skipped-step disposition. The
maintainer decided on 2026-12-09 17:44 CET that S134 and S135 MUST be
archived. They are historical closures, not qualified software milestones.

The agent missed the concurrent decision before requesting merge of
#817; DEV commit 2f184266831bbd1c5ea7b396c4fef51d8c00b007 contains the
superseded skip policy. No archive dispatch or new tag was performed.
MAIN candidate #820 was closed unmerged. Restore the strict chronological
order immediately, retaining the already tested explicit trusted-code
recovery route and the established S91 exception.

## Exact provenance verified

| Step | Disposition | Integrated closure/source | Exact root tree |
| --- | --- | --- | --- |
| S134 | Research closure; not qualified software | 9a0900da24c7ba1a045ec890f1c3857aa93a5851 (#781) | 16d92beeb884f828d423adc1c5df221b9f2e6ff5 |
| S135 | Design closure; not qualified software | 06e1b2f7ec704fd406d49c7834db79278db2125a (#786) | f239aa3830f8ff34fb18735ccdbdba691d308352 |
| S136 | Primary qualification passed | 154e257e8fbe91a8156857102e8d8748defd9530 (#808) | 093188ac39bd883689f36e13a3a7973736e0131b |

The first two source revisions retain the actual step0133 active marker.
Do not modify their source trees, manufacture a qualified manifest or
promote the unmerged research PRs.

S134: #755 research head 7a9ad4627073d461949a72f1a4e8b1a655d7e782,
tested merge source 6406e174446bb484375d5f9f082ad78344f67b2d,
run 48308535095, artifact 16287307039, ZIP 5,871,328 bytes,
sha256:487e60e312f0698717b5337d90034a4b9c14b8231e58c39e74743f4a3a50db31.
This focused run passed two cases, 564 deselected; prior failed
investigations remain separate, not product qualification.

S135: #789 research head 690bc2f387f9c7c0bee6ce718d9e96a23e27e4a3,
run 48330779800, artifact 16298129641, ZIP 1,945,003 bytes,
sha256:42bbce09f374e2983f020dbe76772545fd8f859b01528feb4541bfcb2e6dff2b.
Six focused cases passed, 561 deselected; no primary product qualification.

Additional S134 failed-run evidence to retain:
- 48288054335 / artifact 16274294982 (351,940 bytes,
  sha256:e606a00eed65aea91e0c014243a653e17e40a98fd7ff432425f0a6830c4987e9):
  two-cut saved edit differs from independent volume.
- 48288904640 / artifact 16276601334 (119,514 bytes,
  sha256:d457e893d4fe581bdea73f7efc1ee88cf0ef803f44f17b839f68f4e0a9b0d079):
  incomplete edge selection response timeout.
- 48308060333 / artifact 16287821862 (612,295 bytes,
  sha256:28eed79104414a61f804fee73264a2be6eb00580723a339453f3aa9fb9fa0cab):
  failed grouped execution order.

GitHub artifact metadata and original closeout documents agree. All five
artifacts are presently available; hashes must be recomputed over the
actual downloaded ZIP bytes before durable retention. They expire in
March 2027; links alone are insufficient.

S136 published primary evidence ee89af50624466d03eab3dc40994c0133157d395
is already durable and must remain unchanged.

## Ordered implementation

1. Safety correction: restore the existing S91-only parked policy, assert
   0133 -> 0134 -> 0135 -> 0136. Adapt the existing real recovery
   subprocess regression to the established S91 exception; preserve its
   stale evidence, exact tree and import isolation assertions. Do not
   add a skip or change the accepted-step gate.
2. Review a small explicit closure disposition in the existing archive
   owner, with exact integrated source and original research execution
   provenance. Retain the original ZIPs by digest as an evidence
   commit retained by the existing snapshot's third parent, separately from
   primary qualification. Preserve
   original research head and exact tested source reachability without
   merging research into DEV. Bind these records to the archive commit,
   retaining exact source tree and previous archive parent.
3. Extend existing archive/history readers to recognize the distinct
   research and design dispositions. Maintenance verifies their
   identities/order but refuses them as qualification inputs. The
   incremental DEV history page reports the original focused/failed
   evidence and explicit nonqualified status; never render a fabricated
   primary qualification. Existing accepted and S91 paths remain intact.
   MAIN's trusted history renderer requires its narrow reviewed reader
   synchronization, not a promotion of S136 product code.
4. Qualify against real local Git remotes, including absent/mismatched
   artifact, invalid source, out-of-order closure, nonqualified rejection
   and immutable retry checks; retain all prior qualification gates.
   Then archive S134, S135 and S136 in sequence and publish history.
   Verify exact root trees, ancestry, tags and durable evidence.
5. Only after actual ordered archival and history verification resume
   A01 source restructuring and release the held test integration.

PR #824 supersedes the guard-only candidate #823. All five downloaded ZIP
bytes have been independently SHA-256 verified. The exact tested merge
checkouts are retained as evidence commit parents; the original checkout of
the incomplete timeout run was recovered from its Actions checkout log.
The existing owner command parser also accepts an explicit `/build dev
archive <source_sha> <evidence_sha>` request, using the existing recovery
workflow and exact source/evidence gates. No archive dispatch or new tag is
claimed until the qualified repair is integrated and the recovery completes.
