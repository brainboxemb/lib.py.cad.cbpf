# Change 0412 — Combined applied worktop operations (S146)

Status: accepted verification step on DEV at `a83d22e7`. Approved modeling objective #946 and
bounded P1 delivery #947. Baseline DEV `db63667b8b087677d0a3cd012f59c7aefead1942`;
S145 permanent primary 48981548192, Extended 48982139634 and immutable
snapshot 3c593b78 verified. No public API or architecture change is
proposed; new behavior discovered during qualification requires a
bounded implementation decision.

## Objective and limits

Prove the public operation chain needed by Simple MFT on one receiving
component: a bottom-anchored stock with corner chamfers, a positioned
revolved lead-in bore and its rectangular feature pattern, then a
diagonal named slot cut, its upper chamfer, a linear feature pattern
and two feature mirrors. The slot pitch is a parameter expression.
The finished definition is also placed as a linked rotated occurrence.

Compared with pinned production Forge SCPF
`bd9f4a4749c72be115eec78637ebf75667770cb1`, retain the existing
positioned revolve, applied feature pattern and component concepts.
The recursive feature-source mirror and named cut rim are already
accepted CBPF extensions from S142–S145. This step neither modifies
production Forge nor introduces a new public signature or IR format.
Existing models require no migration. No claim of arbitrary feature
families, owner transitions or multi-body result composition.

## Independent expectations

Use a compact 220 × 180 × t plate, bottom Z=0, four 4 mm plan-view
corner chamfers. Four radius-3 bores at (±95,±30) have lead-in c.
Eight radius-4 slots have straight length L=20, diagonal cap stations
(sx*d, sy*d), with d in {p, p+L/sqrt(2), 3p-L/sqrt(2), 3p}.
The same c controls bore and slot lead-ins. Nominal t=10, p=25, c=0.5.

V = [220*180 - 2*4² - 4*pi*3² - 8*(2*4*20 + pi*4²)]*t
    - 4*pi*c²*(3+c/3) - 8*c²*(20+pi*(4+c/3)).

Check four bore walls, sixteen slot cap walls, four full cones,
sixteen half cones and sixteen sloping planes. Verify all cap axes,
surface areas, exact lower and upper boundary lengths, unchanged
stock bounds and one closed body per physical occurrence.
A copy at (300,50,0), rotated 90 degrees about Z, shares the original
definition. Transform independent sample points as (300-y,50+x,z)
and verify the actual picked bevel heights in both placements.

The exact command history includes one box, stock chamfer, one
revolved cut, its rectangular pattern, one through-all slot extrusion
cut, its upper chamfer, a linear feature pattern and two feature
mirrors. The slot group binds only the observed cut and modifier,
then those plus the prior repeat identities in timeline order.
No standalone cutter copies or coordinate-picked edges.

## Ordered work and acceptance

1. Reuse existing Forge test fixtures and existing pattern/rim/ownership
   verification criteria. Add one primary public-chain integration case.
2. Run cheap source, static and document checks; then focused CAD
   verification. Exercise saved pitch 25→24, thickness 10→12,
   bevel 0.5→0.7, reopen changed model and restore all values.
   Diagnose real gaps without lowering expectations or adding alternate
   geometry paths.
3. Full Ready qualification, owner-policy integration, permanent
   primary publication and exact immutable snapshot. Existing Extended
   tests remain intact and independently executed.
4. Hand off accepted source pin and evidence to the catalog owner for
   the actual 46-hole, eight-slot MFT and its eleven-placement assembly;
   preserve independent catalog STEP, geometry, edits and interference
   checks. Flex Bench Dog remains an unchanged regression; its current
   four sketch fillets are intentional. Catalog migration and MAIN
   promotion are separate. No runtime improvement is assumed.

Research and consumer oracle: PR #948, preparation at `5f7c1c17`.

## Accepted evidence

Focused 48983698075, full Ready 48983854264 and permanent primary
48984438736 passed. The archive `snapshot/step0146` has the exact
accepted source tree. No production implementation changes were needed.
See [final review](../history/reviews/step0146-combined-worktop.md).

The catalog maintainer's later comment on #433 (09:28:10 UTC) defers
actual 1 mm lead-in adoption and feature mirrors. The accepted library
witness is available for future consumer integration; no catalog source,
consumer requirement or release decision is changed by S146.
