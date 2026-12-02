# Step0052 design log

Change 0075; production pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5. Restore production + Hole semantics and defer actual geometry resolution to the backend. Extend round constructor parity to the Hole family. Preserve exact owner identity, native through-all and associative face history. Local orientation through frame-preserving history is the bounded first slice; stepped/multiple faces, generalized rotated/composite frame selection, attachment/align and broader composition remain tracked in #210. Do not copy production's analytic TOP history reconstruction or max-area heuristic. Deliberate breaking change in S52: reject - Hole, historical snapshots unchanged. Native qualification pending.

Frontend source ownership follows the public primitive category: the complete Hole family lives in `frontend/primitives3d/hole.py`, with public `forge` imports preserved. This is a package correction, not an additional modeling capability.
