# Reproducibility

## Requirements

- Python 3.10 or newer
- `mpmath`
- `pdflatex` for rebuilding the paper

Install the Python dependency with:

```bash
python -m pip install mpmath
```

## Run the numerical verification

From the repository root:

```bash
python scripts/verify_ellipse_scaling_law.py --precision 80 --outdir output
```

Expected verdict:

```text
cases_passed: 4/4
verification_passed: True
```

The command writes:

```text
output/ellipse_scaling_verification.csv
output/ellipse_scaling_summary.txt
```

## Run the v1.4 enclosure validation (E6)

```bash
python -m pip install mpmath
python scripts/e6/e6.py 80 120
python scripts/e6/thin_ellipse_check.py
python scripts/e6/chord_check.py
python scripts/e6/even_n_check.py
```

See `scripts/e6/README.md` for run times and options. The results are
floating-point (mpmath), not interval-certified.

## Rebuild the paper

From the repository root:

```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory paper paper/universal_scaling_law_ellipse_perimeters.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory paper paper/universal_scaling_law_ellipse_perimeters.tex
```

## Numerical reference

The exact ellipse perimeter is evaluated as

\[
P=4a\,E\!\left(1-\frac{b^2}{a^2}\right),
\]

using `mpmath.ellipe` in its parameter convention. Polygonal perimeters are
computed independently by summing Euclidean chord lengths between successive
equal-parameter ellipse vertices; the sinc factorization is then checked
against that direct chord sum.
