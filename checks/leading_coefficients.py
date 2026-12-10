"""Top three coefficients gamma_0, gamma_1, gamma_2 of the nightrider counting quasipolynomials (constant in n for
q <= 4), from the pole of P/D at x = 1, compared with Chaiken-Hanusa-Zaslavsky Part V: gamma_0 = 1/q!, and
Theorem 7.3: gamma_2 = [(5k/24)^2 (q-2)_2 + (k/8 + 11 l1/32 + 53 l2/144 + 27 l3/80)(q-2) + (k-1)] / (2! (q-2)!),
with k = 4, l1 = l2 = l3 = 2 for the full nightrider (Table 7.2)."""
import json
from fractions import Fraction as Fr
from math import factorial, comb

RUN = '../results/'


def pdiv_exact(a, b):
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = Fr(a[i + len(b) - 1], b[-1]); q[i] = c
        for j, bj in enumerate(b): a[i + j] -= c * bj
    assert not any(a[:len(b) - 1]); return q


def taylor_at_1(c, m):  # coefficients of c(1 - t) in t, up to t^m
    return [Fr((-1) ** j * sum(comb(i, j) * ci for i, ci in enumerate(c))) for j in range(m + 1)]


def poly_in_n_of_binom(j):  # C(n + j - 1, j - 1) as a polynomial in n (coefficients low to high)
    p = [Fr(1)]
    for s in range(1, j):  # product (n + s) / (j - 1)!
        p = [Fr(0)] + p
        for i in range(len(p) - 1): p[i] += s * p[i + 1]
    return [x / factorial(j - 1) for x in p]


def gammas(q):
    R = json.load(open(f'{RUN}result_q{q}.json'))
    P = [int(c) for c in R['P']]; D = [int(c) for c in R['D']]
    e1 = R['exponents']['1']
    E = D[:]
    for _ in range(e1): E = pdiv_exact(E, [1, -1])  # divide by (1 - x)
    m = 3
    Pt, Et = taylor_at_1(P, m), taylor_at_1(E, m)
    b = []  # P/E = sum b_i t^i
    for i in range(m):
        b.append((Pt[i] - sum(b[j] * Et[i - j] for j in range(i))) / Et[0])
    poly = [Fr(0)] * (2 * q + 1)
    for i in range(m):
        for d, c in enumerate(poly_in_n_of_binom(e1 - i)): poly[d] += b[i] * c
    return poly[2 * q], poly[2 * q - 1], poly[2 * q - 2]


def chz_gamma2(q, k=4, l=(2, 2, 2)):
    ff2 = (q - 2) * (q - 3)
    lin = Fr(k, 8) + Fr(11 * l[0], 32) + Fr(53 * l[1], 144) + Fr(27 * l[2], 80)
    return (Fr(5 * k, 24) ** 2 * ff2 + lin * (q - 2) + (k - 1)) / (2 * factorial(q - 2))


for q in (2, 3, 4):
    g0, g1, g2 = gammas(q)
    print(f'q={q}: gamma0={g0} (1/q! = {Fr(1, factorial(q))}), gamma1={g1}, gamma2={g2}; '
          f'Part V Thm 7.3 gamma2 = {chz_gamma2(q)}  {"MATCH" if g2 == chz_gamma2(q) else "DIFFER"}')
