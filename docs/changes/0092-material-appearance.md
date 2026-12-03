# Change 0092 — native material and appearance

Maintainer priority 2026-12-03: #281 follows accepted S68 and precedes Text2D and Shell. One bounded successor S69 covers both related methods; later reservations shift by one.

Restore production `Shape.with_material(name, *, density_g_cm3, color=None)` and `Shape.with_appearance(color)` as the starting contract. Physical material/density and visual override must remain distinct. Review neutral representation, body ownership, ordering, copy/occurrence and native persistence semantics before implementation. Qualify actual native mass, appearance, unchanged geometry, save/reopen, invalid input and unsupported adapter behavior. MFT Rail Corner Bracket/Insert and HUB75 appearance are consumer acceptance candidates. Preserve frozen snapshots and production source. No consumer pin changes until independent qualification.

Priority approved; detailed implementation design and native capability proof still required. See #281.
