# Step0112 — Native sheet-metal components

Change 0260 / #413, maintainer-approved 2026-12-06. Previous accepted
S111 snapshot 575ea086aba4c412cec3821cdd719197708d6bd9.
Restore component-owned native sheet history required by catalog #5,
#84 and #85/#86. One linear sheet per definition; no mixed raw sheet
roots, no new operations or configuration combinations. Retain
explicit native rule binding; separate document rules on name collisions.
Use existing component identity, linked occurrence and placement planning.

Production Forge baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
Preserve existing CBPF public signatures and neutral IR. No changes to
production Forge. Native ownership, saved edits and actual consumer
qualification are open until observed. #574 is explicitly deferred from
this step; #374 is a separate workstream.
