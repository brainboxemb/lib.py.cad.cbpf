# Changelog

External changes to CAD-Bridge Python Forge (CBPF), organized by
development step. A step is not a Python package version. Availability
depends on the qualified source revision and release lane. Research and
design closures do not introduce qualified product behavior.

**API**: public authoring interface. **Behavior**: observable modeling,
execution or diagnostic behavior. **Compatibility**: consumer migration
or supported runtime changes. **Internal**: implementation, tests or
infrastructure. **Documentation**: reader-facing guidance. Research and
design entries identify investigations without asserting a new supported
feature.

Entries summarize notable changes, not every signature or limitation.
Older entries are reconstructed from the retained step history and may
not enumerate every API or compatibility change.

## Development steps

| Step | Change type | Summary |
| --- | --- | --- |
| 0137 | API, Behavior | Positioned and rotated sketches support principal-axis revolution through their authored origin; explicit AxisLine remains supported. Editable rotations and attached support-face sketches are excluded. |
| 0136 | Internal | Separate authored operation identity from eligibility as a source of another operation; no general new feature-pattern or edge-selection capability. |
| 0135 | Design | Operation composition and architecture design; no qualified software change. |
| 0134 | Research | Rounded-slot construction and opening-edge investigation; no qualified new selector. |
| 0133 | API, Behavior | Support signed principal-axis directions. |
| 0132 | Internal | Retire the active model-group registry in favor of direct test selection. |
| 0131 | Documentation, Internal | Clarify modeling behavior, specifications and verification; improve documentation traceability. |
| 0130 | API, Behavior | Support independent component suppression using direct creation features; replace the earlier pattern-based experiment. |
| 0129 | Behavior | Support the qualified assembly configuration examples with selectable component geometry. |
| 0128 | API, Behavior | Add reusable positioned and rotated construction planes and supported arbitrary-plane mirroring. |
| 0127 | Behavior | Support automatic exclusive pattern-cut suppression. |
| 0126 | API, Behavior | Add parametric dimensional compensation and reusable component properties. |
| 0125 | Documentation, Internal | Stabilize the library and clarify public API usage. |
| 0124 | Internal | Simplify SolidCraft execution and reuse topology inspection. |
| 0123 | API, Behavior | Support exploded views with SolidCraft. |
| 0122 | API, Behavior | Select sheet-metal edges using semantic references. |
| 0121 | Behavior | Support fixed scalar expressions in automatic sheet switches. |
| 0120 | API, Behavior | Support the qualified Hinge revolute-joint construction. |
| 0119 | Behavior | Support independent automatic sheet switches and fixed rail arguments. |
| 0118 | Internal | Simplify backend execution and remove workarounds. |
| 0117 | Compatibility, Internal | Separate host-path policy from backend execution. |
| 0116 | Behavior | Extend qualified sheet-metal composition for length-driven rails, assemblies and grouped latch construction. |
| 0115 | Compatibility, Behavior | Qualify SolidCraft 0.57.0 and drawing tangent edges. |
| 0114 | Behavior | Extend parametric pattern-boundary handling and saved-model edits. |
| 0113 | Behavior | Support standard physical cuts and holes in sheet-metal history. |
| 0112 | Behavior | Support sheet-metal component and occurrence ownership. |
| 0111 | Internal | Improve test infrastructure and verification ownership. |
| 0110 | API, Behavior | Configure Python model import search directories with glob patterns. |
| 0109 | Behavior | Support physical sheet cuts and rectangular feature patterns before folds. |
| 0108 | API, Behavior | Extend engineering drawing support and unify export. |
| 0107 | Compatibility | Rename the library distribution, imports and CLI from forge to cbpf; consumers must update their references. |
| 0106 | API, Behavior | Support sheet-metal hems, path flanges and perforation. |
| 0105 | API, Behavior | Support sheet-metal folds and edge flanges. |
| 0104 | API, Behavior | Support sheet-metal rules, bases and contour flanges. |
| 0103 | Internal | Consolidate remaining family and component implementation ownership. |
| 0102 | Internal | Separate geometry and parameter implementation ownership. |
| 0101 | Internal | Separate backend operation ownership and response handling. |
| 0100 | API, Behavior | Support explicit component instances and immutable definition variants. |
| 0099 | Behavior, Internal | Realize assemblies with document-wide execution planning. |
| 0098 | API, Internal | Introduce generic applied-operation identity and support additive feature patterns. |
| 0097 | API, Behavior | Support static assembly composition, nested subassemblies and associative positioning. |
| 0096 | API, Behavior | Extend component-local naming, dependent operations, cardinal datums, constants, tapered geometry and explicit model-root binding. |
| 0095 | Behavior | Reconcile production parity and support the bounded detached multi-profile cut. |
| 0094 | API, Behavior | Support qualified Boolean-generated edge references. |
| 0093 | API, Behavior | Support component material and appearance. |
| 0092 | API, Behavior | Support positioned and rotated sketch frames. |
| 0091 | Research | Asymmetric edge mirror/fillet investigation parked; not an accepted step. |
| 0090 | API, Behavior | Support configuration tables, independent parameter drives and feature suppression. |
| 0089 | Behavior | Resolve the investigated corner-radius behavior within its qualified geometry limits. |
| 0088 | API, Behavior | Support plastic Boss, Lip, Rest and SnapFit features. |
| 0087 | API, Behavior | Support shell-relative inner and outer face references. |
| 0086 | Behavior | Support composed cut feature patterns. |
| 0085 | Behavior | Support ordinary imported fixed dimensional constants. |
| 0084 | Documentation, Internal | Reconcile maintenance, consumer examples, documentation and test ownership. |
| 0083 | Internal | Move to one active source package and immutable historical snapshots. |
| 0082 | API, Behavior | Support associative cardinal datum references. |
| 0081 | Internal | Organize tests by responsibility. |
| 0080 | API, Behavior | Support Loft. |
| 0079 | API, Behavior | Support Revolve. |
| 0078 | Behavior | Support reusable Hole compositions. |
| 0077 | API, Behavior | Extend the Tube family. |
| 0076 | API, Behavior | Support sketch transformations. |
| 0075 | API, Behavior | Preserve exact named face provenance. |
| 0074 | Behavior | Support symbolic diagonal slot placement. |
| 0073 | Behavior | Support cardinal-datum through-all cuts. |
| 0072 | API, Behavior | Support inward Shell. |
| 0071 | API, Behavior | Support editable Text2D. |
| 0070 | Behavior | Support face-relative holes on independent signed XY extrusions. |
| 0069 | API, Behavior | Support material and appearance. |
| 0068 | API, Behavior | Support named operations and backend topology provenance. |
| 0067 | API, Behavior | Support explicit tangent-chain propagation. |
| 0066 | Behavior | Use intuitive standard sketch-plane orientation. |
| 0065 | API, Behavior | Support composed semantic edge and segment endpoint references. |
| 0064 | Behavior | Extend edge resolution and modifier behavior. |
| 0063 | API, Behavior | Support Python Enum values as creation-time inputs. |
| 0062 | API, Behavior | Extend composite cardinal references. |
| 0061 | Internal | Require executable composition evidence in verification. |
| 0060 | Compatibility | Qualify SolidCraft 0.54.1. |
| 0059 | Internal | Batch backend runtime operations. |
| 0058 | API, Behavior | Support direct applied-operation patterns and concise authoring. |
| 0057 | Research | Investigate a second MitCAD adapter; not a claim of full backend parity. |
| 0056 | Behavior | Extend qualified Bracket and Hole modeling behavior. |
| 0055 | Behavior | Support the bounded first associative-placement integration. |
| 0054 | Internal | Share backend execution and CAD adapter boundaries. |
| 0053 | Internal | Reorganize object-oriented frontend and IR ownership; historical qualification evidence is unavailable. |
| 0052 | API, Behavior | Extend Hole and deferred face-reference support. |
| 0051 | Behavior | Support the flat parametric M8 mounting-rail example. |
| 0050 | API, Behavior | Support curved slots. |
| 0049 | API, Behavior | Support input parameters and derived expressions. |
| 0048 | API, Behavior | Support straight slots. |
| 0047 | API, Behavior | Support dimensioned constants. |
| 0046 | API, Behavior | Support Cone and Torus. |
| 0045 | Behavior | Extend parametric primitive placement. |
| 0044 | API, Behavior | Support basic planar shapes. |
| 0043 | API, Behavior | Introduce the Hole family. |
| 0042 | API, Behavior | Extend patterns and mirrors. |
| 0041 | API, Behavior | Support named edge selection. |
| 0040 | Compatibility | Qualify the SolidCraft 0.53 runtime. |
| 0039 | API, Compatibility | Support an embedded connector. |
| 0038 | API, Behavior | Support source-first model loading. |
| 0037 | API, Behavior | Support solid chamfer. |
| 0036 | API, Behavior | Add edge selection, cardinal aliases and solid fillet. |
| 0035 | API, Behavior | Add Feature, the feature decorator and body pattern methods. |
| 0034 | API, Behavior | Support exact sketch-profile selection. |
| 0033 | API, Behavior | Support associative sketch patterns. |
| 0032 | API, Behavior | Support object-oriented model authoring and component parameters. |
| 0031 | API, Behavior | Support function-root model authoring. |
| 0030 | Behavior | Extend parametric geometry. |
| 0029 | API, Behavior | Introduce the parameter foundation. |
| 0028 | API, Behavior | Introduce declarative Path2D with ordered line and arc elements. |
| 0027 | API, Behavior | Support contour corner rounding. |
| 0026 | API, Behavior | Introduce Polygon2D and semantic contour names. |
| 0025 | API, Behavior | Extend Sketch support and explicit extrusion Boolean operations. |
| 0024 | API, Behavior | Support planar face selection. |
| 0023 | API | Unify supported rotation call forms. |
| 0022 | API, Behavior | Support Shape rotation. |
| 0021 | API, Behavior | Support independent body copy and naming. |
| 0020 | API, Behavior | Support Shape mirroring. |
| 0019 | API, Behavior | Support nested components and occurrence names. |
| 0018 | API, Behavior | Support occurrence placement. |
| 0017 | API, Behavior | Support linked component copy. |
| 0016 | API | Introduce the component decorator. |
| 0015 | API, Behavior | Introduce component context. |
| 0014 | Behavior | Introduce diagnostics and logging. |
| 0013 | Behavior | Support independent bodies. |
| 0012 | API, Behavior | Introduce Extrude. |
| 0011 | API, Behavior | Introduce Sketch. |
| 0010 | API, Behavior | Introduce On and Align placement. |
| 0009 | API, Behavior | Support oriented object references and attachment. |
| 0008 | API, Behavior | Support primitive origins and absolute placement. |
| 0007 | API, Behavior | Support heterogeneous primitive geometry. |
| 0006 | Behavior | Support ordered Boolean operations. |
| 0005 | API, Behavior | Introduce common Shape and composite execution. |
| 0004 | API | Introduce Boolean Join intent. |
| 0003 | API, Behavior | Select a stub or a CAD backend for execution. |
| 0002 | Behavior | Execute a box in SolidCraft. |
| 0001 | API | Load a model without a CAD backend. |
| 0000 | Internal | Establish shared tooling; no product qualification evidence available. |

## Unnumbered maintenance

- Repository cleanup restores the root changelog; the active step remains
  in the existing CI configuration.
- Developer documentation, qualification and publication infrastructure
  are maintained independently of numbered modeling steps. No additional
  public modeling capability is introduced by this maintenance.
