
# Erdős Problem 366 — conditional proof

**Author:** anonymous  
**Date:** December 17, 2026  
**Status:** Conditional proof

## Revised manuscript (20 December 2026)

[Revision 2: revised manuscript and complete verification package](revision-2/README.md). This version responds to the partial review of December 18, strengthens the explicit cutoff to log10 B < 33.88349, and includes one fresh full replay. The previous version is preserved below for reference. The conclusion remains conditional.

## Overview

This work presents a conditional solution to Erdős Problem #366 using OpenAI's absolute spectral height inequalities and exhaustive computational verification.

The problem asks whether there exists a positive integer \(n\) such that \(n\) is square-full and \(n+1\) is cube-full.

## Main Results

- An explicit upper bound of \(10^{34}\) for any hypothetical solution.
- Further reduction to 17 cube-twist families below \(10^{32.7}\), after excluding pure cubes.
- Complete computational elimination of all remaining candidates above \(10^{31}\).

## Computational Verification

| Description | Count |
|---|---:|
| Raw search indices | 15,795,185,399 |
| Admissible candidates | 1,476,056,830 |
| Sieve survivors | 221,787,711 |
| Solutions found | **0** |

Three computational runs produced identical counts.

## Manuscript and Source Code

- [Full paper (PDF)](paper.pdf)
- [Download the source and computational verification package (ZIP)](erdos366_github.zip) — includes `main.tex`, verification code, and computational records.

## Dependencies and Limitations

The proof relies on OpenAI's spectral height inequalities published on December 14, 2026, and the previously reported exhaustive search through \(10^{31}\).

The underlying spectral results have not been independently verified in this work. Therefore, the conclusion remains conditional on these inputs.

## AI Disclosure

This research was conducted with substantial assistance from ChatGPT, including mathematical reasoning, manuscript preparation, and computational verification.

Independent mathematical review is welcome.
