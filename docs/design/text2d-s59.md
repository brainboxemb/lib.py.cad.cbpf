# S59 Text2D — proposed contract and native feasibility

Status: maintainer approved earlier ordering 2026-12-03, public design for review. #198. No implementation or native qualification claimed. Production Forge reference v0.30.1 at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, frontend/profiles.py blob 83d3c25df833813a93dcb9c1615ef65d5cf9f919. Production has Text2D(text, *, height=6.0, font="DejaVu Sans Bold"), native editable lettering, baseline-local placement. SolidCraft 0.53.0 reference sketch.text blob 452c7a603be73c70a66db0b62c0e0e2b2689b457 adds explicit native alignment, font styles, scalar baseline/height/angle, line spacing and text expressions.

## Proposed first public contract

    Text2D("FORGE", height=6, font="DejaVu Sans Bold").move(x=-15, y=-3)

Keep production spelling and baseline semantics; decide reproducible default font before implementation (production DejaVu Sans Bold vs runtime built-in Liberation Sans). Height is capital height in mm, not font point size. Preserve numeric expressions for height and local movement, plain authored text and font family. Non-empty text/font, finite positive height, typed geometry. Do not introduce text-to-polygons or an external font renderer. Native text owns glyph outlines and counters. Text2D belongs under Primitives2D; use the existing Sketch context and extrusion/Boolean operators. Multi-glyph text may have disconnected regions; do not silently union disconnected bodies, fill counters, or select only first region. For first proof use attached finite add/cut on an existing plate. Independent text extrusion and result cardinality require explicit evidence before advertising support.

## Native investigation and acceptance

- Use fixed known font and uppercase I (simple), O (counter), and two separated glyphs (IO). Record actual sketch.text result, curve IDs and region list, and whether native text identity remains available after sketch.finish.
- Use one bottom-anchored Box 60 x 40 x 5 with text on its exact top face. Raised letters and recessed engraving through existing attached extrude. Verify one target body, untouched bounds except raised Z, positive/negative volume delta, interior counter retained and separated glyphs all included. Derive expected material using native planar region area and independent volume measurement; additionally use actual point/section checks. Do not compare screenshots alone.
- Save/reopen; change height and placement parameters independently, verify native sketch expressions and changed geometry without recompiling. Verify font identity and missing-font behavior; no unreported fallback. Test text containing newline and non-ASCII only after native evidence.
- Explicitly review optional bold/italic, horizontal/vertical alignment, rotation and multiline spacing, font portability, and text-expression parameters. First native slice need not publish them. Existing Shape2D rotate or pattern contract must be either qualified or explicitly restricted; don't silently accept unsupported combinations.
- Neutral Text2DIR stores semantic text and scalar values; frontend owns validation, adapter owns native command and actual region identities; no generated outlines in IR. Mitcad capability remains unverified until proven. Existing architecture and composition gate remain mandatory.

