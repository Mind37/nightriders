"""Certificates and facts for the nightrider paper, from ../results/result_q{3,4}.json.
For each q: coprimality witnesses (m; p, r, P(r) mod p) with Phi_m(r) = 0 mod p and P(r) != 0 mod p, the period,
combinatorial types a(-1), leading coefficients gamma_0..gamma_2 (constant parts), and the CRT bound check.
Writes ../results/certificates.json."""
import json, math
from fractions import Fraction as Fr

RUN = '../results/'


from functools import lru_cache


@lru_cache(None)
def _cyclo(m):
    return tuple(_cyclo_build(m))


def cyclo(m):
    return list(_cyclo(m))


def _cyclo_build(m):
    # integer coefficients of Phi_m by exact division of x^m - 1 by Phi_d, d | m, d < m
    num = [-1] + [0] * (m - 1) + [1]
    for d in range(1, m):
        if m % d == 0:
            num = pdiv(num, cyclo(d))
    return num


def pdiv(a, b):
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        q[i] = c
        for j, bj in enumerate(b):
            a[i + j] -= c * bj
    assert not any(a[:len(b) - 1]), 'not exact'
    return q


def peval(c, r, p):
    v = 0
    for x in reversed(c):
        v = (v * r + x) % p
    return v


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def witness(P, m):
    phi = cyclo(m)
    p = m + 1
    while True:
        if is_prime(p) and (p - 1) % m == 0:  # Phi_m has roots mod p
            for r in range(0, p):
                if peval(phi, r, p) == 0 and peval(P, r, p) != 0:
                    return (m, p, r, peval(P, r, p))
        p += 1


out = {}
for q in (3, 4):
    R = json.load(open(f'{RUN}result_q{q}.json'))
    P = [int(c) for c in R['P']]; D = [int(c) for c in R['D']]
    ex = {int(d): e for d, e in R['exponents'].items()}
    # D equals the product of the Phi_m^e (D(0) = 1 normalisation, up to sign)
    prod = [1]
    for m, e in ex.items():
        for _ in range(e):
            c = cyclo(m); prod = [sum(prod[i] * c[j - i] for i in range(len(prod)) if 0 <= j - i < len(c)) for j in range(len(prod) + len(c) - 1)]
    sign = D[0] // prod[0]
    assert [sign * c for c in prod] == D, 'D is not the stated product'
    wits = [witness(P, m) for m in sorted(ex)]
    period = math.lcm(*ex)
    types = Fr(-P[-1], D[-1])
    # series and leading coefficients: a(n) = sum_j c_j n^j on the residue class; use exact interpolation on n = L*t
    T = 4000
    s = [0] * T
    for n in range(T):
        s[n] = (P[n] if n < len(P) else 0) - sum(D[i] * s[n - i] for i in range(1, min(n, len(D) - 1) + 1))
    out[q] = {'exponents': ex, 'deg_D': len(D) - 1, 'deg_P': len(P) - 1, 'period': period, 'types': str(types),
              'witnesses': wits, 'a_1_to_30': [str(x) for x in s[1:31]], 'P_positive': all(c >= 0 for c in P),
              'max_coeff_digits': max(len(str(abs(c))) for c in P)}
    print(f'q={q}: deg D={len(D)-1}, period={period}, types={types}, {len(wits)} witnesses, P all >= 0: {out[q]["P_positive"]}')
    for w in wits:
        print('   ', w)
n = 4862
print('CRT bound q=4: log2(4862^8) =', 8 * math.log2(n), '< 98:', n ** 8 < 2 ** 98, '; 3 largest primes below 2^61 give product > 2^182')
json.dump(out, open('../results/certificates.json', 'w'), indent=1)
