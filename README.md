# Solving Sushkov's KP coefficient problem beyond the one-row family of Chmutov, Kazarian and Lando

**Authors:** Haobo Ma, Wenlin Zhang

We answer Sushkov’s open problem 1 (arXiv:2611.02795v1, §6, p. 29) by extending the one-row result of Chmutov, Kazarian and Lando (2018, Proposition 4.3) to a criterion for arbitrary class coefficients. Multiplicativity is unnecessary, as 1+t₁ shows. For normalized inputs with H(0) ≠ 0, the first content zero in each direction sets a bound on the diagram, infinite if no zero occurs. Inside the resulting rectangle, hook coordinates of the character transform determine all other coordinates by Giambelli determinants. Outside it there are no constraints. Plücker relations give a test even when the constant term vanishes.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25561034](https://doi.org/10.5281/zenodo.25561034)
- Concept DOI: [https://doi.org/10.5281/zenodo.25561033](https://doi.org/10.5281/zenodo.25561033)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [sushkov-2026-kp-multiplicativity-necessity](https://mathesis-omega-research.apps.chrono-ai.fun/papers/sushkov-2026-kp-multiplicativity-necessity?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Solving Sushkov's KP coefficient problem beyond the one-row family of Chmutov, Kazarian and Lando. Mathesis, version 1. https://doi.org/10.5281/zenodo.25561034

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08c4ab6859286ebbfd9c7da5ae2a860fbf4b0b36/D5/S3/Combinatorics/PerfectMatchings/SushkovKPMultiplicativityRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08c4ab6859286ebbfd9c7da5ae2a860fbf4b0b36/D5/S3/Combinatorics/PerfectMatchings/SushkovKPMultiplicativityRefutation.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08c4ab6859286ebbfd9c7da5ae2a860fbf4b0b36/D5/S3/Combinatorics/PerfectMatchings/SushkovKPMultiplicativityRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
