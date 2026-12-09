# Change 0370 correction — archive S134 and S135 in order

Maintainer decision 2026-12-09 (#816): retain the actual research and design
snapshots, not parked gaps. Supersedes the skip disposition of #817. S91
remains unchanged. The infrastructure workstream owns the correction.

## Design

Keep the existing archive/steps first-parent chain and immutable snapshot
tags. For research/design, the snapshot tree is the exact merged closeout
tree (whose original active_step remains S133), the second parent is that
closeout source, and an additional parent retains the original research
source and original Actions evidence ZIP with verified SHA-256. Commit
metadata explicitly identifies the research/design status and evidence.
These entries are historical records, not fully qualified milestones.
The existing accepted snapshot format and complete primary manifest checks
are unchanged. Do not edit any historical source or publish a fabricated
qualification manifest. Use an exact pinned recovery identity, not an
arbitrary caller-controlled exception.

S134: #781 closeout 9a0900da24c7ba1a045ec890f1c3857aa93a5851,
#755 research head 7a9ad4627073d461949a72f1a4e8b1a655d7e782,
run 48308535095, artifact 16287307039,
SHA256 487e60e312f0698717b5337d90034a4b9c14b8231e58c39e74743f4a3a50db31.

S135: #786 closeout 06e1b2f7ec704fd406d49c7834db79278db2125a,
#789 research head 690bc2f387f9c7c0bee6ce718d9e96a23e27e4a3,
run 48330779800, artifact 16298129641,
SHA256 42bbce09f374e2983f020dbe76772545fd8f859b01528feb4541bfcb2e6dff2b.

S136: accepted source 154e257e8fbe91a8156857102e8d8748defd9530,
published evidence ee89af50624466d03eab3dc40994c0133157d395.

## Ordered implementation

1. Restore strict ordering, distinguish exact research/design records from
   qualified software, retain original evidence in the archive commit ancestry.
   Validate digests, source ancestry, exact tree and status. Atomic push of
   all three entries, or no publication. Exercise actual local Git remotes.
2. Update existing history projection/publisher and maintenance selection:
   research/design visibly archived, never selected for software qualification.
   Preserve existing accepted-page and immutable historical page contracts.
3. Qualify through existing gates and synchronize trusted MAIN history tooling.
   Only then dispatch explicit recovery with original S136 source/evidence.
4. Verify all tags, trees, parent order, durable ZIPs and history publication.
   Do not release dependent work until the archive is verified.

No new archive system, no rewriting existing refs, no weakened qualification.
