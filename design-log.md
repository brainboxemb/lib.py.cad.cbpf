# Step0121 — Fixed scalar expressions in automatic sheet switches

Change 0288, #620. Baseline S120 fe922819, permanent run 47866438559,
immutable snapshot be0183bf. SolidCraft 0.57.0; production SCPF comparison
pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

Preserve the accepted CBPF sheet switch syntax and editable-Parameter
identity, native history, and fixed numeric path. Correct the existing
input contract for parameter-free length expressions using existing unit
and dependency handling. This is a CBPF correction, not a legacy SCPF
API restoration; all unrelated production parity gaps are unchanged.
Derived editable expressions, ordinary-solid fixed switches, new public
syntax, backend redesign, and zero-count patterns remain outside scope.

Actual catalog source and independent geometry are the consumer oracle.
Start with red source regressions before product modification. Keep native
qualification and consumer closure separate. No passing result yet claimed.
