# Step0129 — Assembly configuration examples

Change 0325 / #693. Restore the production SCPF configuration-position
example at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, retaining the screen
and plate dimensions and three original native placement states. Add Rear
to cover the maintainer's use case. Existing Assembly, Component,
Parameter, at and configure APIs are unchanged. The same saved document
switches physical placement without rebuilding Python.

The pinned SolidCraft 0.57.0 configuration schema has no independent
occurrence suppression column or occurrence suppressed state; linked
occurrences share definition geometry. No synthetic feature, visibility
workaround, duplicated definition or new API is introduced. Physical
optional component configurations remain tracked by #693.

Focused 48130449688 passed 1656 unit, 160 integration, 90 selected native
and eight owner modules. The documented example passed all four positions
and return to Front in the saved design. Full current candidate,
permanent qualification and immutable archive remain required. No runtime
upgrade or sheet manufacturing scope.
