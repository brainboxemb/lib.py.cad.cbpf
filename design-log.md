# Step0117 — Native host path policy and backend audit

Change 0277, #611 and #597. S116 source 7d4ecf50, accepted snapshot
516e7a0a and permanent qualification 47802869980. SolidCraft 0.57.0
and the S115 font scope remain unchanged. Production SCPF reference
538faa7e999b5b40c111d1a7c105bbceb15c7ce5; all authoring behavior,
geometry, ownership, parameter edit and configuration semantics are
preserved. Native host configuration explicitly owns directory grants;
the connector only composes trusted startup arguments. Direct native
Python hosts using the old implicit environment opt-in must migrate
to explicit connector configuration; the standalone CLI retains host
environment compatibility. Embedded execution does not read it.
Broader backend audit and native workaround removal (#597) remain
independent; sheet-metal semantic selection (#595) is deferred.
No new model API or neutral IR changes.
