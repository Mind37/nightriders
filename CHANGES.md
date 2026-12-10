# Changes from the eight-queens code

The three C++ programs and `assemble_gf.py` are copies of those in
[Mind37/eight-queens](https://github.com/Mind37/eight-queens) (`cpp/`, `python/`), generalised to any piece whose
attacks run along four line families. The piece is chosen with the environment variable `RIDER=queens|nightriders`;
the default is queens.

A rider is described by four linear forms ℓ_t = a_t x + b_t y. Two pieces i, j attack along family t when
ℓ_t(piece i) = ℓ_t(piece j). Queens use x, y, x − y, x + y. Nightriders use 2x − y, 2x + y, x − 2y, x + 2y.

| Where | Queens version | Rider version |
|---|---|---|
| `canon_flats.cpp`, `lform` | The four queen forms, fixed. | ℓ_t = a_t x + b_t y from the rider description (`init_rider`). |
| `canon_flats.cpp`, symmetry | The transpose swaps families 0 ↔ 1 and a mirror swaps 2 ↔ 3. | The action of each of the 8 symmetries of the square on the families is derived from the forms (ℓ_s ∘ g = ±ℓ_t). For nightriders the transpose gives (0 2)(1 3) and a mirror (0 1)(2 3). In both cases the half-turn acts trivially, so the group order is 4·k!. |
| `ehrhart_engine.cpp`, `make_poly` | One coordinate per x-block and per y-block; only the diagonal families become equations. This relies on families 0 and 1 being the coordinates themselves. | **Rewritten.** All 2k original coordinates (x_i, y_i); one equation a_t(x_i − x_j) + b_t(y_i − y_j) = 0 per family and linked pair; the integer kernel by unimodular column operations, so it is saturated; repeated box rows removed. The directional forms are never used as coordinates: from u = 2x − y and v = x − 2y, x = (2u − v)/3, so integer u, v need not give a square of the board. |
| `ehrhart_engine.cpp`, coincident pieces | Same square ⇔ same x-block and same y-block. | Same square ⇔ same block in two families with independent forms. For nightriders any two of the four forms are independent. |
| `assemble_gf.py`, step 5 | Compares with Kotěšovec's queens denominator. | Runs only for `RIDER=queens`. |
| `canon_flats.cpp`, rank comment | Minors bounded for entries in {0, ±1}. | Nightrider rows have entries in {0, ±1, ±2}; Hadamard's bound is still far below the prime 2³¹ − 1, so ranks mod p are exact. |

Coincident pieces need no separate treatment for nightriders: two pieces on the same square satisfy every attack
equation, so that configuration lies on every hyperplane of the arrangement, as for queens.

Everything else is unchanged: partitions and closures computed from the flat itself, connectivity, the averaged
Weisner formula, double description, triangulation, half-open decomposition, parallelepipeds, the denominator bound,
CRT and the reduction.

## Regression on queens

With `RIDER=queens` (the default) the rider version reproduces the eight-queens code's results:

- the class tables for k = 1..7 are byte-identical;
- the engine outputs for k = 1..7 are identical as power series (400 terms). For k ≤ 3 they are byte-identical; for
  k ≥ 4 the per-key form differs, because the new coordinates give a different but equally valid triangulation. For
  k = 7 the counts of polytopes (113,001), simplices (75,197,653) and parallelepiped points (405,960,852) are the same;
- the assembled generating functions for q = 2..7 are identical to the published ones (q ≤ 6 in the OEIS, q = 7 in
  [Mind37/seven-queens](https://github.com/Mind37/seven-queens)).

The logs and results are in `results/queens_regression/`.
