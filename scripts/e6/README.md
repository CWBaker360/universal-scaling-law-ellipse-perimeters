# E6 validation scripts (v1.4)

Requires Python 3 and `mpmath`. Run from the repository root.

| Script | Purpose | Output |
|---|---|---|
| `e6.py` | Odd-N enclosure (8.4) and Corollary 8.7 for b/a from 1 to 1e-4 and 1e-6, eps = 1e-8 to 1e-30; signed alias series with exact coefficients, direct Euclidean chord sums where N <= 3001, tripling and matched-grid comparisons | `output/e6/e6_80.csv`, `output/e6/e6_120.csv` |
| `thin_ellipse_check.py` | b/a = 1e-6 cells by direct midpoint summation (up to 1.8e7 terms, 45 digits; about 10 minutes in total) | `output/e6/thin_ellipse_1e-6.txt` |
| `chord_check.py` | Two b/a = 1e-6 cells recomputed from Euclidean chord lengths | `output/e6/chord_check_1e-6.txt` |
| `even_n_check.py` | Even-N enclosure (8.5) spot checks | `output/e6/even_n_check.txt` |

`e6.py`: `python scripts/e6/e6.py 80 120`. Completed (ratio, digits) rows already present in the CSV are skipped, so delete a CSV to recompute it. Select ratios with the `E6_RATIOS` environment variable, for example `E6_RATIOS=0.5,0.1`. The b/a = 1e-6 cells are not practical with `e6.py` because the alias series converges slowly there; use `thin_ellipse_check.py`.

`e6.py` was written in a ChatGPT-assisted session and independently re-run and extended in a Claude-assisted session. Its only change from that run is the output directory. All computations use mpmath floating point, not interval arithmetic.
