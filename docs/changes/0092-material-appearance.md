# Change 0092 — native material and appearance

Maintainer priority 2026-12-03: #281 follows accepted S68 and precedes Text2D and Shell. One bounded successor S69 covers both related methods; later reservations shift by one.

Restore production `Shape.with_material(name, *, density_g_cm3, color=None)` and `Shape.with_appearance(color)` as the starting contract. Physical material/density and visual override must remain distinct. Review neutral representation, body ownership, ordering, copy/occurrence and native persistence semantics before implementation. Qualify actual native mass, appearance, unchanged geometry, save/reopen, invalid input and unsupported adapter behavior. MFT Rail Corner Bracket/Insert and HUB75 appearance are consumer acceptance candidates. Preserve frozen snapshots and production source. No consumer pin changes until independent qualification.

Accepted and permanently qualified on dev 2026-12-03. See #281, #286 and [detailed design](../design/material-appearance-s69.md).


Full exact-head run 47120163495 passed 1455 tests (981 unit, 51 integration, 75 static, 347 native, 1 docs), all lint/format/types and 26 composition cases. Squash merged dev 90d0155c54943132a8269d821fe5d01fc9566e2f. Permanent dev run 47121017947 passed and published non-exploratory all-green step0069 manifest at that exact SHA. Public API qualified for final-body annotations and independent copies/linked definitions; unsupported intermediate and Mitcad paths reject explicitly. Consumer qualification remains separate. #281 closed.
