# Three and four nonattacking nightriders on an n × n board

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25069434.svg)](https://doi.org/10.5281/zenodo.25069434)

Archived at Zenodo: [10.5281/zenodo.25069434](https://doi.org/10.5281/zenodo.25069434) always resolves to the latest
version. Version 1.0.3, [10.5281/zenodo.25073543](https://doi.org/10.5281/zenodo.25073543), revises the paper after review (the computational proof explained in full, combinatorial types
defined and checked by a region count, corrected wording); code and data are unchanged. Version 1.0.2,
[10.5281/zenodo.25072643](https://doi.org/10.5281/zenodo.25072643), revises the paper (a history and background opening, and a board figure); code and data are
unchanged. Version 1.0.1, [10.5281/zenodo.25069548](https://doi.org/10.5281/zenodo.25069548), adds the paper; code and
data are unchanged. Version 1.0.0, the one holding the runs
reported in the paper, is [10.5281/zenodo.25069435](https://doi.org/10.5281/zenodo.25069435).

A nightrider moves any number of knight's steps in one fixed direction. Let u(q; n) be the number of ways to place
q mutually nonattacking nightriders on an n × n board (attacks are not blocked by other pieces). For each q it is a
quasipolynomial in n, so Σ u(q; n) xⁿ = P(x)/D(x) is rational. This repository computes P/D exactly for q = 2, 3, 4,
with a denominator bound proved in advance, and reduces it to lowest terms.

| q | Reduced denominator D | deg D (least recurrence order) | Minimal period | Types | OEIS |
|---|---|---|---|---|---|
| 2 | (1 − x)⁵ Φ₂² | 7 | 2 | 4 | A172141 (proved formula reproduced) |
| 3 | (1 − x)⁷ Φ₂⁴ Φ₃ Φ₄ Φ₅² Φ₁₀² | 31 | 60 | 36 | A173429 (Kotěšovec's empirical formula, now proved) |
| 4 | (1 − x)⁹ Φ₂⁶ Φ₃³ Φ₄³ Φ₅⁴ Φ₆ Φ₇² Φ₈³ Φ₁₀⁴ Φ₁₁² Φ₁₂ Φ₁₃ Φ₁₄² Φ₁₅ Φ₁₆² Φ₁₇ Φ₂₀² Φ₂₂ Φ₂₃ Φ₂₅² Φ₂₆ Φ₂₈ Φ₃₁² Φ₄₀² Φ₅₀² Φ₆₂² | 477 | 14,559,745,200 | 576 | new |

For four nightriders no formula was previously known. The period 14,559,745,200 equals the denominator that
Chaiken, Hanusa and Zaslavsky computed in Part V of their series, which they conjectured to be the period. The 576
combinatorial types (−lc(P)/lc(D)) compare with 574 for four queens.

The method and code are those of [Mind37/eight-queens](https://github.com/Mind37/eight-queens), generalised from the
queen's four attack lines to any piece with four line families (see [`CHANGES.md`](CHANGES.md)). The generalised code
reproduces the queens results exactly.

The paper is in [`paper/nightriders.pdf`](paper/nightriders.pdf).

## Check the result in a second

```
python3 checks/verify_result.py
```

This needs only Python 3. It checks, from the data files alone, that:
- each D is the stated product of cyclotomic polynomials;
- q! times the series of P/D agrees with every CRT residue of the counting run, for n = 0..4862 when q = 4;
- q = 2 equals the OEIS A172141 formula; q = 3 agrees with the A173429 b-file (n ≤ 1000) and brute force (n ≤ 20);
  q = 4 agrees with Kotěšovec's published values (n = 2..100) and brute force (n ≤ 9);
- each cyclotomic factor of D has a modular witness that it does not divide P, so P/D is in lowest terms and deg D
  is the least order of a linear recurrence.

It also prints the minimal period and the number of types. The script does not check that the residues are the true
counts. That is what the method establishes.

There are two more checks, run from `checks/`:
- `python3 leading_coefficients.py` computes the top three coefficients γ₀, γ₁, γ₂ of u(q; n) from P/D and compares
  γ₂ with the formula proved in Part V (Theorem 7.3). They agree for q = 2, 3, 4 (for q = 4, γ₂ = 3451/1440).
- `python3 certificates.py` regenerates `results/certificates.json` (witnesses, period, types, first terms).

## Contents

| Path | What it is |
|---|---|
| `cpp/canon_flats.cpp` | Classes of flats of the attack arrangement under S_q × (symmetries of the square), and their Möbius values by averaged Weisner and class-level cover counts. Writes `classes_q<k>.tsv`. |
| `cpp/ehrhart_engine.cpp` | Exact Ehrhart series of every connected class: integer kernel in the original coordinates, double description, pulling triangulation, half-open cones, parallelepipeds. Writes the per-key numerators of C_k. |
| `cpp/assemble_gf.cpp`, `python/assemble_gf.py` | Assembly: the denominator bound, N_q(n) modulo several primes, CRT, the tail check, and reduction to lowest terms. Writes `result_q<q>.json`. |
| `python/brute_riders.py` | Independent brute-force count of q nonattacking riders (no generating functions). |
| `python/compare_series.py` | Compares two engine outputs as power series. |
| `paper/` | The paper (PDF, LaTeX, and the Markdown it is built from). `build.sh` generates the appendices from `results/` with `make_appendices.py`, then runs pandoc and tectonic. |
| `checks/` | `verify_result.py`, `leading_coefficients.py`, `certificates.py`. |
| `results/result_q2.json`, `result_q3.json`, `result_q4.json` | P, D and the cyclotomic exponents of D. |
| `results/certificates.json` | The coprimality witnesses (m; p, r, P(r) mod p), periods, types and first terms. |
| `results/classes/` | The class tables for k = 1..4 (65 classes for k = 4, 49 connected). |
| `results/engine_numerators/` | The engine's output for C₁ … C₄ (43 polytopes for k = 4, largest vertex denominator 62). |
| `results/residues/` | N_q(n) = q! u(q; n) modulo each prime, as written by `assemble_gf`. |
| `results/logs/` | The logs of the runs. |
| `results/reference/` | Independent values: the OEIS A173429 b-file, Kotěšovec's four-nightrider values for n = 2..100 (from his book *Non-attacking chess pieces*, 6th ed., pp. 316–317), and brute-force counts. |
| `results/queens_regression/` | The same code run with `RIDER=queens`: logs and generating functions for q = 2..7, identical to the published ones. |

## Build and run

Tested on macOS (Apple M4), Apple clang 17, Python 3.10. Only the C++ and Python standard libraries are needed. The
whole nightrider computation takes a few seconds.

```
mkdir run && cd run
for p in canon_flats ehrhart_engine assemble_gf; do clang++ -O2 -std=c++17 -o $p ../cpp/$p.cpp; done
cp ../python/assemble_gf.py .
export RIDER=nightriders            # or queens (the default)

for k in 1 2 3 4; do ./canon_flats $k 4 dump; done                          # classes_q<k>.tsv
for k in 1 2 3 4; do ./ehrhart_engine classes_q$k.tsv 4 engine_k$k.txt; done  # Ehrhart series
for q in 2 3 4; do python3 assemble_gf.py $q; done                          # result_q<q>.json
```

Rerunning these steps reproduces the class tables, engine outputs, residues and generating functions in `results/`
byte for byte.

Brute force: `python3 python/brute_riders.py nightriders 4 9`.

## Notes on these files

- **Edits made for publication.** Comments only: a few header comments referred to internal planning notes and were
  changed to refer to the eight-queens paper or repository. No code logic was changed.
- **The reference values.** The A173429 b-file is from the OEIS (CC BY-SA 4.0). Kotěšovec's values were transcribed
  from his book and are used only as a check.

## License and citation

Code: MIT License (see `LICENSE`). Data files: CC BY 4.0, except the OEIS b-file (CC BY-SA 4.0). The paper in
`paper/` is © 2026 Bill Parker; it is included so the archive is self-contained.

If you use this, please cite the paper and this archive (see `CITATION.cff`).

The software was developed with substantial assistance from Claude, an AI system by Anthropic. The author reviewed
the work and takes responsibility for it.
