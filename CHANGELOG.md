# Changelog

## v1.4 — 2026-11-25

- New Section 8: explicit two-sided finite-N enclosures of the midpoint error
  (Fourier coefficients in Laplace-coefficient form, Euler-integral/Jensen
  coefficient bounds, polylogarithmic alias tail), valid for every N >= 2 and
  0 < b < a.
- Theorem 8.5 proves the sharp midpoint asymptotic conjectured in v1.3
  (constant 4*sqrt(2*pi*a*b), exponential rates and parity-dependent signs).
- Corollary 8.7: computable sufficient and necessary odd subdivision counts.
- Section 11.2 and `scripts/e6/`, `output/e6/`: E6 numerical validation.
- Updated abstract, claim boundary, open questions, AI disclosure and references.
- All v1.3 results are unchanged.

## v1.3 — 2026-10-24

- Replaced reviewed manuscript TeX and compiled PDF.
- Distinguished the conjectural sharper Darboux-type remainder from proved ellipse sinc factorization and universal algebraic asymptotics.
- Removed unfinished author contact placeholder.
- Preserved prior v1.2 repository state under `pre-v1.3-backup`.
- Prior Zenodo deposits remain unchanged.


## revised-preprint-v1.2 — 2026-09-29

- Corrected the 1927 deferred-approach reference to credit both
  L. F. Richardson and J. A. Gaunt and restored the full two-part title.
- Retained the v1.1 independent direct-chord verification update unchanged.

## revised-preprint-v1.1 — 2026-09-29

- Made the numerical factorization check independent: polygonal perimeters are
  now computed directly from successive ellipse-vertex chord lengths rather
  than reconstructed from the sinc factorization being tested.
- Regenerated the canonical verification outputs; all four cases still pass.
- Updated the reproducibility note to describe the direct chord-sum check.

## revised-preprint-v1 — 2026-07-14

- Replaced the earlier empirical universal-curve claim with a rigorous
  ellipse-specific theorem.
- Proved the exact polygon-midpoint sinc factorization.
- Derived the universal algebraic relative-error coefficients.
- Proved the tripling correction and its leading fourth-order coefficient.
- Located the eccentricity dependence in the analytic strip width
  `artanh(b/a)`.
- Removed placeholder chart data and unsupported finite-N threshold claims.
- Added a high-precision verification script and canonical output ledgers.

## original concept note — 2026-02

- Recorded the initial empirical ellipse scaling-law formulation.
