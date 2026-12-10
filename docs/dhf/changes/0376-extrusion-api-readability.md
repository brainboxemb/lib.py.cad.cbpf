# Change 0376 — Extrusion API readability

Issue #845. Maintainer feedback: the rendered Sketch.extrude entry on
Hugo is a dense wall of text. Baseline DEV b6ee7a25. This change is
documentation-only; no new modeling behavior, schema, public signatures,
test identity or active milestone.

## Cause and design

The source description in api/modeling/features/extrude-sketch.yml
contains no blank lines and mixes user instructions, constraints and
implementation history. The existing modeling_render._paragraphs
already preserves separate paragraphs while joining soft-wrapped
lines. The standalone reader API and embedded family API share that
renderer. Do not patch generated HTML or introduce a second format.

Rewrite both extrusion descriptions by modeling task: basic extrusion,
extent and direction, region selection, through cuts, supported datum
placement, repeated cuts, and taper as applicable to each overload.
Use short paragraphs with recognizable labels. Keep the existing
numeric region-selection example and all limits. The Step0073 design
log reference belongs in this change record, not in the reader's
instructions; retain its actual datum behavior in the API description.
Preserve existing usage, examples, signatures, parameter and return
contracts, stable IDs and support evidence.

## Acceptance

1. Compare every original behavior and limitation against revised text;
   preserve all non-description fields exactly.
2. Check normalized API data and actual generated Markdown for both
   operations, including the shared family rendering path. Blank lines
   must survive the existing renderer.
3. Review the rendered standalone API and family API in Hugo; ensure
   short labeled paragraphs, correct anchors and unchanged evidence.
   Source inspection is not a browser review.
4. Qualify through existing gates; no new CAD step or historical
   snapshot changes. Audit other dense descriptions separately using
   their existing source and verification contracts.

## Maintainer priority change — 2026-12-09

API documentation is now the primary product workstream. Preserve the
unmerged architecture changes without further implementation. The
existing AGENTS.md already prohibited descriptive use of the word
"native"; the first extrusion draft failed to observe that rule.
Correct all reader-facing prose in both extrusion contracts, including
summaries, parameters and returns. The additional through-all name
restriction is already enforced in Sketch.extrude and is documented
here, not introduced by this change. Preserve code, IDs, signatures,
defaults and evidence. Define the API writing/review standard in the
existing documentation guide and update the current plan. Inventory
197 YAML files across twelve API categories (includes category and
value-type definitions; not an operation count). Full review pending.

## First constructor review

The expanded maintainer scope includes five basic solid constructors:
Box, Cylinder, Sphere, Cone and Torus. Read their original API contracts
and public implementations; additionally read the Box functional
specification. Rewrite the explanations by dimension, axis, origin,
resizing and limitations as applicable. Preserve each constructor
signature, type, default, example code and evidence file reference.
The Box example title is changed to describe its purpose rather than
its regression-test origin. The wording distinguishes unsupported
features from behavior not yet verified. No product implementation is
changed. Source review is complete for this first draft; final review
against verification records, generated output and browser is pending.

The initial inventory contains 197 YAML files, including 13 category
metadata files; 184 remaining files describe operations or geometry
value types. Seven of those files now have rewritten text in this
candidate. The other 177 require review; none is declared accepted
solely on the basis of this inventory.

## Hollow sections, tapered box and drilling operations

Review the remaining fifteen entries in the 3D primitive category
against tube.py, tapered_box.py, hole.py and neutral hole validation.
Explain geometric dimensions, wall limits, origin, blind and through
extent, head recesses, thread options, face and absolute positioning,
reusable hole groups and their limitations. Correct previously omitted
bounds that are already enforced in the implementation. Preserve all
existing signatures, types, defaults, example code and evidence links.
No code or acceptance criteria changed. All twenty 3D primitive API
entries and both extrusion entries now have revised reader-facing prose.
The candidate has 22 revised entries out of 184 non-category YAML files;
162 remain to review. These are source edits, not final browser acceptance.

Draft 48392810265 failed the active API mapping check: commas in two
unquoted flow-style parameter descriptions were interpreted as extra
YAML keys. Correct the two descriptions without changing their meaning.
Synchronize DEV 5c8ce232; the intervening four files from the independent
branch-retirement work do not overlap this API change. Earlier draft
48392213244 passed for the seven-entry revision. Current qualification
and visual review remain required.

## Planar profiles and path elements

Review all 23 entries in primitives2d, including closed profiles,
lettering, all five slot constructions and all path elements. Read
existing path normalization, path elements, polygon and slot source,
and the planar primitive validation definitions. Explain actual
coordinate conventions, dimensional restrictions, parameter behavior,
corner rounding, naming and closure. In particular, distinguish
slot cap centers, overall ends and the arc center; distinguish absolute
and relative path coordinates and rounding at the beginning of a line.
The existing signatures and example code are unchanged. No product
implementation or test assertion changed. The candidate now has 45 of
184 non-category API entries rewritten; 139 remain. Final qualification
and visual review are still required.

## Geometry values

Rewrite the eleven geometry definitions and their reader-facing usage
labels. Explain coordinate systems, bounding boxes, attachment frames,
vector direction, construction-plane translation and rotation, extrusion
direction, named references and supported edge/face selections. Review
shared geometry implementations and the existing usage examples. Keep
all enum values, aliases, identifiers and example code unchanged.
The candidate now has 56 of 184 non-category entries rewritten.
128 entries remain for source revision; all final visual checks remain.

## Parameters and CAD mathematics

Review all fourteen parameter and CAD mathematics entries against the
scalar expressions, dimensional correction, unit resolution and model
loading implementations. Explain per-side correction with numerical
examples, editable dimensions versus concrete Python snapshots, units,
automatic declarations and explicitly selected model inputs. Explain
mathematical functions with their domains, units and parameter behavior.
Preserve signatures, defaults, example code and evidence links. The
candidate now contains 70 revised entries of 184 non-category files;
114 remain. Source revision does not constitute final qualification.

## Transformations

Review all twelve transformation entries against Shape, Shape2D and
construction-plane implementations and the existing documented support.
Distinguish relative and absolute positioning, local origin and alternate
anchor, plane-local and owning-coordinate distances, geometry rotation
and component placement, and reference-based positioning. Preserve the
qualified scope for combined bodies and parameter-dependent placement.
The candidate now has 82 revised non-category API entries; 102 remain.

## Body properties and Boolean operations

Review all eleven body entries and seven Boolean entries against the
existing implementation and API limits. Explain independent copies,
face selection, original contour references, final-model edits,
configuration tables, automatic suppression and physical material.
Distinguish a solid union from placed-feature application and a planar
material definition from an evaluated solid. Remove obsolete step
references from public prose. Preserve operation identities, signatures,
examples and evidence. The candidate now has 100 revised non-category
API entries; 84 remain. Final qualification and visual review remain.

The parameter and mathematics revision deaa5a02 passed draft
48493706096. Subsequent Pages checks 48493913515 and 48494200965
rejected revised Shape.on wording because two existing assertions
expect literal sentences for an unsupported target and the absence of
an implicit Boolean operation. Retain the asserted wording, which is
compatible with the revised explanation; no test change is needed.

## Sketches and planar contour operations

Review the twelve Sketch entries and four Shape2D contour entries.
Explain sketch lifetime, coordinate systems, body references, open
chains, pattern count and spacing limits, suppression, fixed initial
profile selection, and independent contour transformations. Review the
public sketch, contour and pattern validation implementations. Distinguish
unsupported cases from cases not yet verified. The candidate contains 116
revised entries of 184 non-category files; 68 remain. All final page and
qualification checks remain required.

## Solid features, plastic features and sheet metal

Review the remaining 23 feature entries against the public Shape,
Loft, Feature and plastic-feature implementations and the corresponding
validation rules. Explain edge selection, wall thickness, profile
sweeps, operation naming, feature and body patterns, screw bosses,
snap fits, sheet rules, bend geometry and manufacturing perforations.
Retain the distinction between supported CAD operations and operations
that can only be expressed in Python. Add existing dimensional and
count limits where the source establishes them. No implementation or
test assertions changed. All feature API entries now have revised prose.
The candidate has 139 revised entries out of 184 non-category files;
45 component entries remain. Final qualification and visual review
remain required.

## Components, assemblies and drawings

Revise all 45 component-category entries, including named definitions,
linked occurrences, decorated factories, root parameter binding,
configuration, coordinate systems, geometric placement, revolute joints,
material properties, exploded views and technical drawings. Read the
component, property, drawing and presentation implementations and retain
the supported boundaries of the existing API. Explain model coordinates
versus paper coordinates and the difference between physical placement
and displayed presentation. All 184 non-category API entries now have
revised descriptions; the 13 category metadata files are separate.
No product code, test assertions, API signatures or example code changed.

Intermediate qualification failures 48494788202 and 48495181512 were
caused by checkout parents differing from the PR event base/head, not
by a reported modeling assertion. The latest candidate still requires
fresh exact-head qualification, complete terminology and content checks,
and review of the rendered documentation before acceptance.

Synchronize the candidate with DEV 1484efd9 after the
independent I041 merge. The three intervening documentation files do
not overlap the API readability changes. Preserve both parent commits.
The workflow for the previous full-prose revision 48496000248 checked
out a merge against the newer DEV while its event still identified the
older base; its revision guard rejected that mismatch before tests.

## Category introductions and first complete qualification

The synchronized 184-entry candidate 4c42a189 passed the
read-only qualification and all four selected module jobs (verification,
documentation, Pages and build) in run 48496167958. Review the 13
category metadata descriptions separately, removing implementation
terminology and describing the operations readers can find in each
category. Retain the category titles and order. The source prose pass
now covers all 197 API YAML files. No API identifier, parameter type,
default, unit, category order or example code is intentionally changed.
The final category revision still requires its own qualification and
rendered-page review.

## Review of published candidate HTML (2026-12-10)

Full Ready qualification 48496700064 passed for a9da8384 against DEV
1484efd9, and the test projection published the tested merge
7fc9cfdd. Inspect the 13 API category HTML files, shape overview and
cheatsheet from that projection. The 184 unique definitions are present;
the Shape2D parent also repeats its two nested named-geometry entries.
The rendered prose exposes one remaining prohibited term in an
AnchorFrame method description. More importantly, all six geometric
value dataclasses use their Python class docstrings in place of the
revised canonical YAML descriptions. Enum descriptions already use YAML.
This is a documentation projection error, not a geometry error.

Correct the existing Documentation generator to use an explicitly
supplied dataclass description, keeping the docstring fallback for
historical definitions without one. Update reader-facing method
comments, use the correct owning coordinate system in the plane table,
and replace the remaining eleven underscore-separated example titles
with descriptions of their modeling tasks. Preserve names, signatures,
example paths/code, category order and all existing test assertions.
Extend the existing source-contract evidence check to compare generated
geometry descriptions with their canonical YAML and check the published
geometry prose. Do not introduce a separate renderer or test framework.

DEV advanced independently to 44f3991c through I042 and I043. Their
changes were synchronized without overlap in f5fb2d2c. The previous
Ready result does not qualify the new source or current base. Require
fresh draft and Ready checks, then inspect the new published candidate.
Browser screenshots are unavailable in this session: GitHub's published
HTML can be read through the repository connector, but the live Pages
host cannot be resolved from the local browser environment. The HTML
content audit is not visual acceptance of the live website.

Synchronize the intervening independent I044 changes at dcd862e5
without overlapping source edits. Draft 48502534092 was rejected by the
revision guard before tests due to that base advance. Draft 48502756515
then passed revision validation and lint but failed Ruff formatting of
one new assertion; apply the exact reported format without changing its
meaning or reducing coverage.

Draft 48503217989 passed the focused qualification and the independent
Documentation, Verification and Build checks. Pages failed on an
existing relative link in software-architecture.md to test_cadmath.py,
which I043 moved to tests/unit/frontend/. Correct that documentation
link without changing architecture or test ownership. The separate
Pages workflow 48503217997 passed all checks, including Chromium
workspace verification, but that browser test does not visually
review the API reference itself.

Complete the extrusion pilot's second content pass against
ExtrudeIR and the two public methods: document the exact nonzero
scalar domain, positive magnitude with dir, ordered interval bounds
including zero endpoints, examples of the resulting extents, the
independent XY profile versus Sketch entry point, and the support
requirements for through-all cuts. Retain the existing taper sign
and state the restricted parameter-driven signed extent. Clarify that
at and move are both unavailable for face-attached hole groups.
The changes are documentation only, except the already recorded
generator repair and added source-contract assertions. No tests
are weakened.

## Current reader visual review

The full source-only current-template-preview artifact from Pages run
48503909824 (head db5c9432, artifact 16380988863) was downloaded and
rendered offline in Chromium with its original compiled Hugo stylesheet.
This resolves the earlier screenshot limitation; it is not live-site
navigation or executed geometry evidence. Audit all 29 API/cheatsheet
routes: 184 distinct reference headings and no missing local link targets.
The reader overview still contains one prohibited descriptive word;
correct that generated navigation sentence, not any public identifiers.

Review desktop (1600px), intermediate (900px), and mobile (390px) layouts
for all 29 routes (87 checks). The desktop parameter table breaks the
word Required across lines. A scoped CSS rule for unit and default columns
removes all 207 measured occurrences of that split across the checked
viewports, with no new overflowing tables and no page-level horizontal
overflow. Four previously scrollable tables retain their existing behavior.
Keep mobile card layout, semantic table markup, and historical pages
unchanged. Inspect the rendered extrusion desktop and mobile layouts.
Synchronize independent I045 test ownership changes at ef575ea8; no overlap.
Draft qualification 48503909875 and Pages 48503909824 passed before this
small reader fix. Require fresh qualification of the resulting revision.

## Candidate reader review after independent producer integration

The candidate artifact 16393756326 (Pages run 48522716901, tested merge
ef7b730a) is a source-only rendered preview. All 29 API/cheatsheet routes
were inspected, with 1,343 intra-candidate links resolved and no prohibited
descriptive term in the visible API text. The 3D primitive groups and
qualified method names are present. The published TEST site at gh-pages
da13a0b8 still uses the MAIN renderer: 12 of 13 inspected API category
routes have two H1s, and the landing page has no reader cards. The candidate
artifact is not proof of the live TEST cutover; Change 0391 remains open.

The preview labels its source as qualified despite explicitly having no
executed test evidence (17 API/cheatsheet pages). Use `Step` and `Source
revision` in the current reader, with the separate existing qualification
status. Keep the historical labels and output unchanged. Verify source-only,
failed and passed status text in the existing renderer test. No modeling
contract or evidence format changes. Synchronize I050 and I051 without
changing their test ownership or accepted files.

Inspect the follow-up rendered artifact 16395229563. All 184 definitions
and 1,343 links remain present; the root API index and geometry overview
still use the legacy mode for their provenance. Use the existing current
reader mode in both call sites and assert their emitted pages as well.
Ready 48529773669 reported a missing blank line; the blocked execution
also caused the dependent evidence assertion to fail. Correct the format
without changing any evidence assertion and require fresh qualification.

## Current API visual presentation

Maintainer priority, 2026-12-10: improve the visual reading experience
before any further category redesign. Keep the approved homepage and
palette; preserve the current categories, public definitions, legacy
links, signatures, parameters and examples. The first CSS pass qualified
at 9937cabe (primary 48540979487, Pages/Chromium 48540979555).
The 16 screenshot combinations show excessive space before the first
operation and redundant root navigation. Use a denser reading rhythm,
explicit index and cheatsheet links, compact index columns on wide
screens, and expandable support evidence using the existing disclosure
shortcode. Apply the same current-reader marker to standalone Shape and
geometry value pages. Do not edit frozen history or generated branches.
Review the exact candidate HTML and screenshots in both themes and at
desktop and mobile widths; check navigation, visible provenance,
operation anchors, support links and historical isolation. Publish
through the existing independent TEST lane for maintainer review.

### Landing feedback and corrective layout

The maintainer rejected the first landing redesign after viewing actual
TEST: three simultaneous navigation columns, large individual link cards,
and repeated headings made the reference harder to scan. The second
candidate 5acc0ffc passed primary 48543449948 and Pages 48543449975.
That is not visual acceptance. Use one compact panel per task group,
plain links inside the panel, and no right-hand TOC on the API landing.
Keep the left navigation and theme switch available and preserve the
detail-page TOC. Reuse the existing Markdown headings and links, with
Hugo owning the group wrappers and CSS owning the layout. The complete
operation index and all its legacy anchors remain below the task grid.
Check that all five task groups fit in the first desktop viewport and
that mobile groups stack, without changing categories or API behavior.

### Resume after S137

The maintainer resumed the API presentation work after S137 integrated on
DEV at 5d128adc. Preserve all accepted positioned-revolution behavior,
both qualified examples, fixed-rotation limits and the new axis-origin
convention. Reconcile only the two overlapping API entries and the active
plan, keeping the complete other DEV changes (including the runtime pin
and authoring-guide relocation). The previously qualified Path elements
classification stays intact. The approved homepage is unchanged. Review
the detail-page presentation next; do not extend the public API.

### Detail-page reading rhythm

The published Primitives 3D HTML showed a repeated Reference/Step/revision/
qualification preamble and Box's introductory usage duplicated in the
complete examples. Keep one short runnable usage, the exact syntax,
parameters, return and behavior directly visible. Preserve every complete
example and evidence link in a separate expandable section, using the
existing disclosure shortcode. Keep step and qualification visible together,
with the full source revision immediately below; never hide candidate status.
Use the existing palette for a subtle syntax accent and lightweight
disclosures rather than adding nested cards. The root navigation, historical
rendering and API content remain intact. Browser review checks both
disclosures, syntax, parameters and existing navigation in both themes and
screen sizes. Visual acceptance is still required on actual TEST.

### Rendered example-link regression

Pages run 48581334888 rejected the new details treatment in both the
candidate and DEV-shaped render: Missing API example link
path-elements/path-mixed. The immediately preceding render 48580832836
passed the same example inventory before the disclosure change. Keep the
existing Hugo example-catalog shortcode at page level rather than inside
the Markdown body rendered by the disclosure shortcode. Preserve each
example's name and both destinations, while keeping its full source
expandable. Do not relax the rendered-link audit. Synchronize the disjoint
DEV test-configuration relocation (#900) before retrying. S137 snapshot
a85f37be is now present and records accepted source 5d128adc.


### Remove repeated category labels from detail pages

The category page already identifies its modeling domain in the page
heading. On current detail pages use local section names, such as
Standalone calls, Methods and operators, or Operations. A parent page
still names its child category. Keep the existing group fragments (the
published DEV Primitives 3D page uses primitives-3d--standalone-calls
and primitives-3d--methods-and-operators), operation headings and
reference anchor. Retain the complete category labels in the root index,
Cheatsheet and historical presentation. The change is limited to display
labels; no public contract, canonical API records, example links,
qualification provenance, homepage or CSS changes. Assert both the
shortened headings and unchanged root/historical headings in the existing
current reader test. Fresh Pages and primary checks remain required.

### Synchronize the current DEV documentation architecture

DEV advanced to 8a2337a3 during the reader work. Integrate its two accepted
architecture changes, including the design-log and API metadata relocations.
Retain the complete current DEV documentation architecture and insert the
approved API writing standard and exact-source publication rule. Preserve
both the older-snapshot geometry-description fallback and new metadata
resolver, the current reader assertions and relocated metadata path, and
both the design-log fixture coverage and example disclosure assertion.
Require fresh checks of this combined revision; earlier evidence does not
qualify the new tree.

### Review checkpoint and current plan reconciliation

The synchronized reader candidate 414c33d4 against DEV 8a2337a3 passed
primary 48587713270, all four affected modules and Pages 48587713297.
Offline Chromium review of rendered artifact 16426280335 checked 32
API/Cheatsheet routes in two themes and two screen sizes. The recorded
review found no page overflow or duplicate content IDs on individual
pages; 184 distinct operation/value-type headings and 846 internal API
links were checked. This is preview evidence, not live publication.

DEV subsequently accepted its model-authoring guide cleanup at bc4ea8fc.
Synchronize the five disjoint files and retain both separate assertions
in test_pages.py. The approved writing standard remains linked from
AGENTS.md; transient workstream priorities live in the current plan.
Record the verified S137 permanent manifest and exact snapshot in that
plan, without changing its archived source or evidence. No new modeling
behavior, renderer change or acceptance gate is introduced here.

The full candidate diff still requires review against its current base.
The 197 API YAML patches contain no changed field lines for IDs, forms,
signatures, syntax, parameter types, units, defaults, category order or
example file/code keys; this is a patch inspection, not proof of all
semantic equivalence. The four product source files change docstrings
only. The exact current revision must pass existing gates and receive
maintainer acceptance before integration.

### Stable reading column when the right-hand navigation appears

Maintainer feedback on the published TEST reader, 2026-12-10: navigating
from the API landing to Body operations changes the position and width
of the reading column. Reproduce in Chromium using the published HTML
and compiled stylesheet: at a 1600 px viewport the landing has content
x=432 px and width=992 px; Body operations has x=384 px and width=832 px.
The landing removes the desktop TOC from flex layout and overrides the
standard content maximum. Keep the existing desktop TOC slot in layout
with visibility:hidden, and remove that landing-specific width override.
The existing Hextra breakpoint still hides the TOC on narrow screens.
Do not introduce a new layout, show redundant navigation, or change
homepage or historical pages. Add an exact reading-column alignment
assertion at mobile, breakpoint and desktop widths to the existing
Chromium test. Compare the rendered result before claiming acceptance.

### Consistent navigation on individual geometry and Cheatsheet pages

The compiled candidate 606bd85a passed Pages/Chromium 48594839975.
An expanded offline Chromium audit of artifact 16429875126 measured
32 pages at eight widths and in both themes (512 combinations). All
category pages match the landing and all pages match at desktop widths
from 1280 px. No overflow or extra page headings were observed.
Individual geometry value pages and the Cheatsheet still use Hextra's
ordinary single-page layout; it removes the left sidebar at tablet
widths. At 1024 px the landing starts at x=304 with width 672, while
those pages start at x=48 with width 928. Use Hextra v0.13.0's existing
Docs single-page template through standard Hugo type front matter on
these current-reader routes. Do not copy a theme layout or add another
CSS override. Keep legacy URLs and historical Markdown generation.
Extend the existing navigation alignment check across these routes and
intermediate widths. The subsequent synchronized Pages run 48595460862
failed before candidate rendering on a FlexSearch CDN TLS timeout in the
DEV render; retain the exact checks and retry on the corrected revision.
