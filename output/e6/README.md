# E6 validation outputs (v1.4)

- `e6_80.csv`, `e6_120.csv`: 35 cells each (b/a from 1 to 1e-4; 5 tolerances). Every noncircular cell passes; the circular cells confirm exactness to working precision. Counts agree between 80 and 120 digits.
- `thin_ellipse_1e-6.txt`: the five b/a = 1e-6 cells (45 digits, direct midpoint summation).
- `chord_check_1e-6.txt`: two of those cells recomputed from Euclidean chord lengths.
- `even_n_check.txt`: even-N enclosure spot checks.

See Section 11.3 of the paper for the summary and limitations.
