# Change 0401 — S138 SolidCraft 0.61.0 compatibility

Issue #930. Maintainer approval on 2026-12-11: open a new step, start
with the basic runtime upgrade, and defer optional feature extensions.
Baseline DEV `8d0165964345185735d80102f9eea09f9621813c`, accepted S137 snapshot
`a85f37be275d3af4dd7a8292c718a80f94101e04`.

## Objective and design impact

Change the qualification runtime from SolidCraft 0.57.0 / Docker v0.3.13
to SolidCraft 0.61.0 / Docker v0.3.14. First execute the existing library,
examples and tests unchanged. No intended change to public signatures,
defaults, supported modeling operations, neutral IR, geometry expectations,
verification definitions or qualification scope. Existing model authors
should not need to modify their source. Saved SolidCraft models and
drawings may use newer file formats; backward compatibility with older
SolidCraft installations is not claimed.

Keep one root package and the explicit host path policy, including the
existing managed qualification font directory. Do not edit historical
snapshots, production SCPF, consumer models or the accepted S137 evidence.
Only evidence-driven compatibility repairs are in scope. Optional
simplification and additional capabilities require separate review after
the unchanged-code baseline.

## Released runtime

[Docker v0.3.14](https://github.com/brainboxemb/docker.cad.solidcraft/releases/tag/v0.3.14)
was published 2026-12-11 09:31 UTC. Tagged build
[48754083436](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/48754083436)
passed all three role-image smoke tests. SolidCraft role manifest digest
`sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.
Tagged versions.env pins 0.61.0; the actual digest and CLI version must
also be observed in CBPF qualification. Retain the immutable SemVer
image reference in ci.yml, consistent with the existing runtime policy.

## Production comparison

Pinned SCPF stable revision `92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9`:
its parameter guidance requires symbolic relationships and saved-model
edits, and its drawing guidance and frontend/drawings.py expose standard
views, notes, revision and geometry-linked dimensions. Preserve CBPF's
existing versions of these contracts; no new parity claim, public API
extension or deliberate compatibility break. Existing CBPF-only
capabilities remain governed by their own specifications. The SCPF
v0.3.14 candidate's sheet-local frame correction, drawing units-cell
change and separately accepted slot-volume limitation are diagnostic
leads, not CBPF acceptance exceptions.

## Ordered work and evidence

1. Confirm current DEV, accepted S137 archive, released Docker evidence
   and production baseline. Document the design before changing the
   active step. Coordinate with independent Pages and test-track PRs.
2. On the issue branch only, update the runtime pin and active_step to
   step0138. Keep the existing five qualification layers and unchanged
   product source, tests, API and oracles. Run normal candidate
   qualification, including existing parameter/slot/drawing, saved
   model, sheet metal and assembly regressions.
3. Compare the observed test identities, failure diagnostics, runtime
   digest, geometry and timing with exact prior evidence. If baseline
   evidence predates the exact DEV tree, distinguish that from an
   isolated same-source comparison; no speed claim from unlike runs.
4. Review the actual 0.57/0.61 command schemas and implementation only
   as needed for compatibility. Investigate upstream #30039 expression
   coordinates for straight slots, #30160 local sketch frames after
   reopening, #30346 schema descriptions, and drawing metadata/title
   block changes. Preserve existing behavior; do not broaden supported
   input domains or replace working slot construction at this stage.
5. Diagnose actual failures, add bounded independent regression coverage
   where needed and document the cause before repair. Preserve numerical
   oracles, required checks and source ownership. No blind image baseline
   replacement. Escalate new behavior or material incompatibility.
6. Qualify the exact current Ready tree, then use the owner-authorized
   merge policy. Verify permanent evidence and immutable S138 archive.
   Extended and Pages remain independent. Update CHANGELOG and final
   retrospective only with accepted results.

## Deferred work

Direct expression-coordinate lowering and simplification of straight
slots, optional drawing capabilities and further curved-slot research
(#791) follow the baseline review. The current catalog tube clamp is
a positive open-ring profile built with four arcs, not a slot-cut
operation; do not change it during this upgrade. No new public feature
is part of this initial step.

No CBPF execution on the released runtime is established yet.

## Initial full qualification and correction

Ready [48756465265](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48756465265), head 704b0e4e, merge fc4ac391, executed all 2,952 JUnit cases with no failures or skips, including all 547 SolidCraft cases. Runtime health observed the released v0.3.14 digest and CLI 0.61.0. The independent composition evidence gate rejected the candidate: tests/composition.yml still required the previous runtime identity. Artifact 16507072328 reports all 26 composition rows as runtime_mismatch and all 28 observed test links passed. This is a missed configuration update, not a measured geometry failure.

Correct only the expected CLI version and image digest in the active composition specification. Preserve its 26 cases, checks and test mappings, the runtime-matching rule and all other gates. Require fresh full qualification after the correction. Initial measured total 146.224 s (runner summary), SolidCraft phase 92.887 s, 775 CLI launches; identical prior product/test tree on 0.57.0: 221.273 s, 151.497 s, 775 launches. Different runners and an incomplete acceptance result prevent a controlled speed claim.

## Corrected baseline and drawing compatibility review

Ready [48757336646](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48757336646), head 1b74efa0, merge 80ebaf36, artifact 16506308358: all 2,952 JUnit cases and all 26 composition rows pass (20 verified, six verified rejections). Comparison with the exact DEV artifact 16505735391 from run 48753993592 finds all eight JUnit identity and outcome sets identical after normalizing only the active step identifier. Both runs launched the CLI 775 times. Exact baseline duration 187.616 s, SolidCraft phase 118.195 s; corrected candidate 199.370 s and 125.765 s. The earlier baseline above has an identical source tree but predates the exact DEV commit. Runner variation is substantial; no controlled performance improvement is established.

The upstream 0.57.0 and 0.61.0 source schemas were compared. No declared parameter or dimensioned-sketch struct field changes were found. Several straight slot, polygon and circle point inputs now accept coordinate expressions; new optional drawing and flat-pattern response fields exist. A complete live CLI schema capture is not part of this baseline. Existing slot and parameter tests pass without implementation changes. The released Docker smoke separately proves expression-driven slot cap centers at ±30 mm and ±45 mm, zero degrees of freedom, and undefined-expression rejection; this does not establish additional CBPF capability.

Actual drawing PNGs and command traces were compared. The full title block now includes Dimensions in mm (upstream SolidCraft #26748); the compact Technical drawing is pixel-identical. Full SamplePlate, Inherited and Shown images differ by 2,556 pixels with channel delta greater than 12, confined to the title block. Mixed additionally has 625 changed pixels at the isometric view's tangent lines. The identical CBPF requests create an independent isometric base view in 0.57.0 but a linked pictorial child of the front view in 0.61.0 (upstream #28396). Its omitted tangent setting now follows the front view's explicit show setting. The existing specification preserves drawing and view inheritance, so retain the upstream relationship rather than introducing a backend override. Clarify API descriptions and extend the existing tangent-edge test and verification criterion with the actual linked view, setting provenance and analytically projected tangent line. Preserve all prior assertions and product source. No baseline image is replaced. Fresh exact-head qualification is required after these evidence-driven documentation and test changes.

## Runtime identity ownership — approved S138 correction

Maintainer decision 2026-12-11 10:09 UTC: remove the duplicate runtime pin in this step before integration. The initial composition failure revealed independent runtime expectations in ci.yml and tests/composition.yml. The subsequent green qualification corrected the values, not the ownership defect.

Keep the released image tag, expected CLI version and full repository digest together in ci.yml. The active composition manifest uses schema 2 to identify the SolidCraft backend role without repeating its runtime identity. Its cases, evidence mappings, rejection criteria and gaps remain unchanged. The static composition validation resolves the role through the existing common runtime configuration reader and rejects a missing or malformed digest. Runtime preparation verifies the observed digest and version before publishing runtime.json or running CAD tests, including on job-local cache reuse. Batch execution and verification evidence also check the expected digest when the central pin declares one. The composition collector still checks passing test identities and expected versus observed runtime data; it does not accept the observation as the expectation. Retain the report schema and legacy schema 1 composition inputs for historical checkouts, with no change to accepted snapshots.

Use the existing modules, runner and test framework. No public modeling API, product source, numerical tolerances or test scope changes. Add focused tests for ci-only runtime change, early invalid configuration and incorrect observed digest, including cache reuse, and retain all historical proof tests. Requalify the entire candidate and verify permanent evidence and snapshot acceptance before closing S138. The prior Ready 48759529303 is green but is not final acceptance of this correction.

The first central-runtime candidate (d270fbbd) failed formatting in
run 48761527807 before CAD execution; all eight affected modules passed.
The exact Ruff correction was applied at 2b9a16aa. Follow-up review found
that backend-only feedback did not execute the composition input validator.
Run that same existing check before runtime preparation in this selection,
not after CAD execution, and reject legacy duplicate composition pins when
the central digest is configured. Add negative witnesses at batch execution
and verification collection; check successful preparation after an invalid
digest is corrected, both cold and cached. This retains historical schema 1
inputs without permitting two active runtime authorities.

## Approved backend work — 2026-12-11 10:33 UTC

The maintainer clarified that backend adaptations and improvements enabled
by SolidCraft 0.61 belong to S138 itself. This supersedes the earlier
deferral and acceptance recommendation. Ready 48762973919 passed all
2,964 cases and 26 composition rows; it is an intermediate checkpoint.
Keep this PR in draft for implementation and focused feedback. Independent
test-track changes may integrate; synchronize against actual DEV before
final qualification. No exclusive acceptance window is requested yet.

1. Reproduce #791 using neutral CurvedSlot2DIR with derived radius,
   literal width 2 mm, sweep 270 degrees and positive extrusion 12 mm.
   After saving and reopening, edit interference 0.4 to 0.3 mm. Check
   centerline radius 5.8 to 5.85 mm, both cap centers, inner and outer
   radii, cap radii, fixed orientation, fully constrained sketch, parameter
   inventory and analytically calculated volume. Preserve existing tests.
   If reproduced, pass an explicit width dimension for numeric widths
   before locating the profile; verify the result rather than assuming it.
   This is a correction to existing behavior, not a new constructor.
2. Evaluate direct expression-coordinate lowering for straight slots.
   Prove the three length conventions, literal and parameter width, mixed
   points, saved edits and signed placements. Remove auxiliary commands
   only when equivalent measured results are established. General diagonal
   endpoint support is limited to the cases actually verified; do not
   silently freeze other coordinate dependencies.
3. Evaluate expression-valued polygon centers and existing parameter
   lowering, including saved edits. Circle center/diameter already support
   expressions. Review drawing link and source assignment behavior before
   deleting any commands; additional drawing operations are not assumed
   necessary. Keep the public signatures and neutral IR independent of
   SolidCraft. Document supported behavior and remaining limits.
4. Review the exact candidate diff and retained existing assertions, restore
   inherited draft selection before acceptance, run complete current-base
   Ready qualification and then coordinate the short owner integration and
   archive window. Do not edit the qualified catalog clamp or production SCPF.

### Curved-slot width reproduction and correction

DEV advanced independently through #934 to b53c1d8d. The initial focused
run 48765497992 correctly refused mismatched checkout parents. All seven
accepted DEV paths and 28 candidate paths were disjoint; merged the exact
combined tree and verified all 1,934 non-tree entries before moving the
issue branch. No merge or reservation of DEV was requested.

Focused [48765705187](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48765705187), head affde18c, executed the new neutral-IR test. Static checks passed. The nominal and reopened 5.8 mm geometry passed. After changing interference to 0.3 mm, the centerline is correctly at 5.85 mm, but the boundary radii are 0.95, 0.95, 4.9 and 6.8 mm instead of 1, 1, 4.85 and 6.85 mm. The prior consumer failure is independently reproduced on 0.61.0. The width is not driven; automatic location freezes the outer start point. Retained 0.61 command evidence for the existing arc_center_slot example shows creator curve order a1, a3, a2, a4, so the wrapper's width role at curves[1] really targets a cap. Use a width dimension before locate for fixed expressions (including explicit-unit and constant expressions); keep the creator's existing parameter-driven width dimension for expressions referencing parameters. Reuse the neutral parameter reference walker rather than parsing expression strings. Verify the unchanged failing test and all existing curved-slot cases before further changes.

Focused 48766109214 blocked CAD execution at the architecture gate: the
neutral dependency walker currently lives in parameter_edits.py, which
is not an allowed dependency of the slot translator. The walker has no
edit-specific behavior. Move its existing implementation unchanged to
ir/parameter.py, update the four existing consumers and the slot
translator, and record the precise neutral module dependencies. Do not
relax the dependency test or introduce a second walker. This is a bounded
ownership correction needed to distinguish fixed from parameter-driven
coordinates and widths. The curved-slot geometry correction still needs
execution evidence.

Focused [48766494038](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48766494038), exact head deff0eac, passed all 11 selected cases (the new fixed-width regression and all 10 existing curved-slot cases), static checks and eight affected module jobs. Actual edited radii and analytic body volume now satisfy the unchanged independent expectations. Artifact 16511923601 retains the model and both observed sessions. This is focused evidence, not final S138 acceptance.

### Straight-slot lowering — implementation design

SolidCraft #30039 fixes both authored points when each contains at least one actual parameter reference. A wholly literal point is still free, even when written as text. Use the existing neutral reference walker to select direct placement only when both authored points, after applying position, contain parameter references. Keep the numeric dimensioned construction for fixed points and the existing shared-axis midpoint/length solution for mixed fixed/parameter points. Mixed independently directed points remain unsupported; do not pretend a literal point is fixed by passing a string constant. Numeric or constant-expression width is dimensioned explicitly before location; width referring to parameters is already driven by the creator. For both placed points, omit the redundant length/location and orientation constraints; the creator owns the point dependencies. All three length conventions remain distinct. This removes the rigid diagonal angle command and its extra construction-curve inspection branch; retain the final constrained-boundary check for direct placements and ordinary curve identity checks. No extra user parameters or changes to the neutral slot geometry.

Prove the actual edited cap centers, widths, geometry and stable boundary identities for each constructor with independently changing X and Y coordinates, literal/parameter width and a change of direction through a signed coordinate. Preserve existing horizontal/vertical, rigid diagonal, MFT pattern/mirror and all curved-slot regressions. Use the existing source translation tests to check the direct and mixed command forms, not to simulate measured geometry. Record any failed direct mode explicitly rather than silently reverting or changing a geometry assertion. The public signature stays unchanged; any broadened supported coordinate domain is stated only after execution proof.

### Direct overall-length slot correction

Focused run 48767412987: static, unit and source integration passed; the center-to-center literal-width case passed. The overall-length case failed after changing the first X coordinate from -12 to 5 mm. Artifact 16513524783 shows authored end points (5, -6), (18, 14), width 4, zero DOF and no solver errors, yet cap centers (3.910023, -7.676887) and (16.910023, 12.323113) lie on a translated line: the cap spacing remains the full end-point distance instead of that distance minus width. A solved sketch is not proof of correct geometry. Do not use the overall creator for directly driven ends. For valid overall lengths derive both cap centers from the authored points and half width along the normalized end-to-end vector, then use the center-to-center creator. Keep all expressions at the SolidCraft translation boundary and verify the unchanged geometric expectations, both width modes, both other constructors and existing cases before acceptance. No extra user parameters or public signature changes.

Focused run [48768527522](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48768527522), head 97fcc8f8, passed all 35 selected CAD cases (including seven new saved-edit cases), 1,397 unit tests, 475 source integration tests, static gates and eight independent module jobs. Artifact 16515515136 contains exact measured results. The derived cap-center lowering passes the same overall-length geometric expectations; the direct center-to-center and midpoint creators also pass. The original shared-axis mixed-endpoint cases and curved-slot cases remain green. General mixed diagonal placement remains outside the proved domain. The overall-length must remain greater than width; do not claim correct results outside that domain. A type-check failure before the successful run was corrected without changing geometric expectations.

### Parameter-driven regular polygon position

SolidCraft 0.61 allows expression-valued centers. The existing regular polygon translator rejects all such values even though the neutral profile already supports position expressions. Lower the center through the existing scalar translation, keep the current across-flats/corners size conversion and construction identity checks. Test both size conventions with a fixed or editable size: a hexagon centered at (-8, 12) moves to (5, -3) after reopening; where applicable change the size from 13 to 16 mm. Check the actual six vertices, support circles, body volume and bounds, stable curve identities and declared parameter inventory. Do not equate this with a fully constrained orientation; the existing creator leaves orientation free. Keep all existing tests. No signature or IR change.

### Polygon orientation and fixed size correction

Focused run 48769359233, artifact 16514796898: both fixed-size hexagon
cases passed; the first parameter-size case failed after the size edit
13 to 16 mm. The actual support circles have the correct center (5,-3)
and radii 8 and 9.237604307 mm, but the boundary vertices rotate by about
2.29e-8 rad (the left vertex Y is -2.999999788 rather than -3). The
sketch retains one rotational degree of freedom. With a fixed size the
sketch retains two degrees of freedom: size and orientation. The existing
public polygon description specifies a flat along positive Y and an
editable size; do not relax the independent coordinate tolerance.

For parameter-driven polygon centers, dimension a fixed apothem explicitly
using the existing dimensioned draw command; a parameter-driven diameter
is already dimensioned by the creator. Constrain the last returned boundary
line horizontally, matching the documented positive-Y flat and SolidCraft's
ordered corner generation. Share the existing horizontal/vertical command
with slots rather than introduce another serializer. Retain the existing
fixed-center path and its tests for this focused compatibility change.
Check zero remaining sketch freedom, all original geometry assertions and
stable identities. Verify mixed constant/parameter center coordinates and
multiple even side counts before removing the API's previous placement
limitation. No new public signature or numerical tolerance changes.

Run 48773834017 stopped at formatting after the shared alignment command
rename; 48774027558 stopped at the explicit architecture import check.
The regular polygon translator needs the same backend-neutral reference
walker as the slot translator. Record that single allowed dependency and
remove its obsolete diagnostic dependency; no broader architecture
permission. Extend the new, not-yet-accepted polygon test matrix to four,
six and eight sides with mixed and fully parameter-driven centers. Keep
the original analytic hexagon checks and tolerance as the six-sided case.

Focused run [48774474105](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48774474105), head 303466c9, passed 64 CAD cases, 1,397 unit and 475 source integration cases, static gates and eight independent modules. Artifact 16518730157 independently confirms all twelve reopened polygon sessions and all 34 sketch observations with zero degrees of freedom. The original size/orientation geometry tolerance remains unchanged.

### Remove the mixed straight-slot placement workaround

The existing shared-axis workaround uses a derived midpoint, absolute
coordinate distances and a separate alignment command. In SolidCraft 0.61,
with one parameter-driven defining point, the other wholly numeric point
can be fixed by its observed identity with the existing FixPoints command.
The saved center-point slot trace in artifact 16515515136 confirms the
boundary order [line, end cap, line, first cap], and the creator returns
its midpoint identity. For center-to-center, fix the literal cap center;
for center-point, fix the literal midpoint or end cap. Overall ends use
the already-qualified signed cap-center expressions; both derived centers
reference the moving endpoint, so neither needs a separate fix. Keep the
existing one-command dimensioned path for wholly literal points. No extra
user parameters or artificial zero-multiplied expression references.

Replace the previous shared-axis fallback and remove the now-unused
slot-specific location serializer. Prove both mixed endpoint orders in
all three conventions, fixed and parameter-driven width, signed saved
edits, exact cap centers, curve identities and fully constrained geometry.
Preserve the existing direct-pair and shared-axis tests' geometric oracles
and all existing consumer pattern/mirror checks. The previous mixed-diagonal
translation rejection is an explicitly reviewed supported-domain change,
not a removed error check for invalid geometry. Only publish the broader
API description if the actual tests pass. Overall endpoints must remain
farther apart than the width, as in the authored constructor.

Focused run [48775328973](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48775328973), head 9e82511f, passed 76 selected CAD cases (all 18 direct/mixed slot cases), 1,397 unit and 475 source integration tests, static gates and eight independent module jobs. Artifact 16518326314 retains the measured models. The shared-axis placement fallback is removed; the three straight-slot API descriptions can now describe mixed coordinates. Overall length remains constrained by the authored valid domain.

### Drawing occurrence inheritance and parameter edit qualification

The 0.61 standard view operation returns a linked pictorial isometric view. In retained central-runtime drawing evidence, the front view owns the occurrence assignment, the two projected views inherit it, and the isometric view redundantly sets the same occurrence. Remove the second explicit source assignment, retaining independent view inspections and all body, export, identity and dimension assertions. Check that each of the three derived views inherits the exact front occurrence, even when the isometric style is explicit, and that this survives saved reopen. Keep drawing signatures, placement, tangent policy and export settings unchanged.

The parameter executor already supports a single atomic expression batch, canonical values and failure invalidation. Before changing it, exercise an actual mixed cm/mm batch where length depends on width and width depends on an edit-only cm input; save, reopen and change the driver, checking canonical dimensions, display units, dependencies and measured geometry. This is coverage of existing parameter intent, not a new edit API. Extend the draft selection to include drawing and parameter integration tests; keep the other focused tests. Update the verified polygon and slot API descriptions without changing their signatures.

Focused run [48776058933](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48776058933), head 8e595286, passed 89 selected CAD cases, 1,397 unit tests, 475 source integration tests, static gates and all eight affected modules. Artifact 16519016600 retains the actual drawing and parameter sessions. Mixed-unit values (length, width, driver) are (60, 30, 30) mm at construction and saved reopen, then (80, 40, 40) mm after the driver edit. The parameter units are cm, mm and cm, and both dependency edges survive. No parameter executor change is necessary for this behavior. The two drawing source assignments replace four previously observed assignments across two sheets. Both exported PNGs (1684 x 1191 pixels) compare exactly pixel-for-pixel against the central-runtime baseline; the three dimension values and status remain unchanged. All derived views inherit the exact occurrence including the explicitly shaded isometric view after reopen. In artifact 16518326314 all 18 straight-slot reopen sessions contain 51 inspected sketches with zero degrees of freedom; the mixed point cases use at most one fix and no separate orientation or length command. Candidate Pages artifact 16517937202 contains all three updated straight-slot descriptions and the polygon placement description without the obsolete restrictions. The permanent DEV preview correctly retains the accepted base content until integration.

Restore the exact inherited build.yml; focused selection is development-only. Run the full qualification on the actual DEV base, including all retained CAD tests and composition rows. The new API descriptions and verification specifications are part of the candidate. Keep S138 open; no acceptance or integration claim until complete evidence and maintainer authorization.
