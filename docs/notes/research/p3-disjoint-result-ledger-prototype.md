# P3e research — Disjoint logical results of one operation

2026-12-15. Refs #1044/#948. Research only; do not merge this
experiment as a product change. S170 accepted source is the baseline.
S171 is an independent numbered candidate.

## Question

Can the existing owner-local BodyExecution ledger represent two
independently live roles of one operation without duplicating the
producer, adding a second body registry or redefining the historical
feature index?

A candidate logical key is (producer operation index, semantic role).
Ordinary operations keep their current integer result reference.
For a producer with named disjoint roles, the integer denotes the
complete aggregate only while every role is current. The role key
denotes one authored output, not a physical body ordinal or name.
The planner chooses the keys and prevents cross-owner use; the
adapter supplies measured membership and guarantees its replay
semantics. No public selector or IR change in this experiment.

Store the per-operation disjoint tuples in the existing result list;
the live body map points to the exact logical result key. Commit
all role membership and the producer feature atomically, before
any consumer. An ordinary operation may consume one role's observed
handles and produce a new result, leaving its sibling live. Reject
scalar access to the aggregate and overlapping final roots, stale
role access, duplicate members, role collisions and foreign handles.
The existing feature index stays the operation index.

The experiment only admits nonempty disjoint roles. Empty ordinary
results remain as previously supported. An empty role needs explicit
logical lifetime rather than a vacuous handle-membership check;
do not infer dynamic/empty-role support from these controls.
No new independent registry, public API, adapter binding or engine
capability is implemented by this research.

## Controls

1. One producer operation with two roles and unrelated witness;
   complete aggregate and individual roots agree before consumption.
2. Transfer the positive role to a later ordinary operation; its
   sibling, witness and original feature identity remain available.
   Whole/side overlap and stale whole/role access fail.
3. Transfer the sibling and preserve two distinct final roots.
4. A multi-member role requires complete-set access and rejects
   partial ownership after one member is consumed; other role remains.
5. Reject duplicate/foreign/empty role membership atomically, then
   commit a valid result at the same operation index.

Run existing shared ledger tests and the added controls. This does
not prove a stable side selector in SolidCraft, frontend ownership,
serialization of explicit side references or general concave replay.


## Additional controls

The first prototype passed 2,221 unit and seven architecture tests
in run 49509969336. Keep the original tests. Add independent controls
for two different producers with the same role labels, transfer order,
reuse of a previously removed physical handle, and whole-aggregate
transfer of multiple disjoint role members. The role identity is
(producer, role), not the role alone or the physical body handle.
This remains an isolated experiment; the adapter must still establish
that saved replay can bind the complete set of a requested role.

Re-run the complete prototype suite against accepted S171, with producer
identity and physical handle reuse controls retained.
