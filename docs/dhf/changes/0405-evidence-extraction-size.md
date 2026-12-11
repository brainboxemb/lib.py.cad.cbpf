# Change 0405 — Qualification evidence extraction size

## Existing situation

Issue [#623](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/623) requires reuse of complete qualification evidence when only PR readiness changes. S139 Draft run [48826685863](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48826685863) passed in 172.0 s. Ready run [48834998903](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48834998903) found the correct previous artifact but rejected its unpacked size, then repeated the complete qualification in 277.3 s.

The downloaded artifact 16544694018 has a verified GitHub SHA-256 digest, 50,076,390 compressed bytes, 115,017,079 unpacked bytes and 5,024 ZIP entries. JSON records account for 67,664,514 bytes, SolidCraft models for 35,393,259 bytes and PNG images for 8,478,456 bytes. The existing 100 MiB limit applies both to the compressed archive in the caller and to the total unpacked size in the shared extractor.

## Proposed change

Allow up to 256 MiB of unpacked evidence while retaining the existing 100 MiB compressed archive limit. This provides headroom for the current full primary inventory without removing any evidence. The two limits serve different purposes and remain finite.

No public CAD API, runtime, test inventory, workflow, merge authorization, reuse identity, path validation or accepted snapshot changes. No change to the modeling milestone number. The same shared extractor remains in use by build and Pages. This change addresses the observed size rejection only; other legitimate reuse refusals remain unchanged.

## Implementation and verification

| File | Change |
| --- | --- |
| `modules/common/src/forge_dev_tools/evidence_archive.py` | Keep `MAX_BYTES` for existing compressed-archive callers; define a separate 256 MiB unpacked bound and use it in the existing total-size check. |
| `modules/common/tests/test_evidence_archive.py` | Verify exact unpacked boundary acceptance and rejection above the boundary with a small compressed ZIP. Check that the existing compressed bound is unchanged. |
| `docs/dhf/changes/0405-evidence-extraction-size.md` | Record the design and actual verification evidence. |

1. Replay extraction of the real S139 artifact with the original source revision: old limit rejects; corrected limit extracts every file with identical bytes. Check archive digest and paths.
2. Run the common module regression tests and the existing affected qualification checks. Verify existing path, provenance and archive safety checks remain intact.
3. Observe an exact full Draft-to-Ready reuse on an eligible future candidate. Do not claim end-to-end reuse solely from successful extraction.
4. Integrate independently after S139 permanent qualification and archive completion, using the existing owner merge policy. No changes to the accepted S139 source or archive.

Status: internal correction requested by the maintainer on 2026-12-11; candidate pending full qualification.

## Verification evidence

Local replay of the actual S139 ZIP, SHA-256
`992551a695b61e1362700cbce5b8ddcbc963318606b003db55cc28b32b948502`,
confirmed the original extractor (Git blob 73b0c3e3) refuses the archive
without writing files. The corrected extractor accepted all 5,024 files
(115,017,079 bytes); every extracted file was compared with its ZIP entry
and matched exactly. The new small boundary test passed locally. This is
extraction evidence, not proof of complete Ready reuse or permanent adoption.
