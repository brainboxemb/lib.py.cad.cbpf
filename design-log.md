# Step0130 — Feature-owned component placement feasibility

Change 0328 / #700. Investigate independent activation of two placements of one shared plate definition in saved assembly configurations. The native component Pattern feature owns generated copies, not the original occurrence. Direct copies and captured moves are not suppressible creation features. SolidCraft 0.57.0 provides no identified native route to remove the original independently without removing the shared geometry or introducing an invalid extra seed.

Native Front/Both characterization (TEST-CONFIG-SC-PATTERN-PLACEMENT) passed focused runs 48141282916 and 48142540413. One definition and stable occurrence identities survive saved activation/reopen; independent physical body count, bounds, volume, mass, BOM and STEP round-trip agree. Rear and None remain unsupported/unproved by the investigated route. Track the missing native capability separately in #705. No public API change, new runtime, workaround, or claim of four-row capability.

I006 integrated at 6d34f389 with successful permanent run 48142446633. Full S130 candidate and permanent acceptance/archive are pending. S131 specification and verification audit is separate (#702).
