# Erdős Problem 366 — revision 2 (20 December 2026)

**A conditional negative answer to Erdős problem 366.**

Follow-up to [submission qdxd23](https://erdosproblemaday.com/submission/qdxd23)
and the partial review of 18 December 2026. Please review the revised
analytic reduction, not just the finite computation. The spectral input
from OpenAI and the earlier enumeration of Jain remain external premises;
this is not a claim of independently verified unconditional resolution.

## Changes responding to the review

- Section 3 names the exact numbered statements in the December 14, 2026
  spectral height and Beal preprints (pinned versions), and checks
  nonrationality, the Galois field, flag bases, metric, profile, weights,
  normalization, and first-order coefficient conventions. The local
  differentiation, contact estimates, and tame-subfield bounds are
  spelled out.
- Sections 4–6 expand the local estimates, especially at 2 and 3, and
  the archimedean integral bounds. The global cutoff is derived from the
  exact coefficient alpha = 191933/12000000 and exact maximal losses
  W2 = 66/175, W3 = 1629/1400. The outward rational calculation gives
  C_total < 1.247878157 and log10 B < 33.88349 < 34. The positive
  certified margin at 34 is greater than 0.004291026.
- The finite-family reduction retains the original, slightly weaker
  certified constant so that the exact previously verified endpoints
  remain valid. The manuscript distinguishes unconditional exclusion of
  the listed finite ranges from the conditional exhaustiveness of those
  ranges.
- A complete fresh computational replay, not just a test or audit,
  was executed on 20 December 2026 using the existing alternative sieve
  engine with seven workers and segment size 6,000,017. All 2,642
  segments were recomputed in an empty directory. The pure cube search
  and the engine self-test also passed.

| Count | Fresh replay |
|---|---:|
| Raw indices | 15,795,185,399 |
| Admissible indices | 1,476,056,830 |
| Sieve survivors | 221,787,711 |
| Hits | 0 |

Every per-D count matches the original computation.
The fresh replay is a repetition of an existing implementation, not a
fourth distinct algorithm. It does not reproduce Jain's search through
10^31 or independently verify the external spectral theorem.

## Files and reproducibility

- [Revised manuscript](paper.pdf) and [LaTeX source](main.tex)
- [Complete source and verification supplement](erdos366_revision2.zip)
- In the extracted supplement, run `python3 verification/check_revision.py`
  (exact rational bounds) and `python3 verification/audit_revision_replay.py`
  (coverage, hash and count audit). See verification/README.md for full
  replay commands, which re-execute the arithmetic rather than check records.

Substantial AI assistance was used for the derivation, writing, code,
review response, and computational replay. The unresolved independent
review question is whether the external analytic statements are valid
and are correctly applied in Sections 3–6.
