"""Check the nightrider generating functions from the data files alone (Python 3 standard library only).

For q = 2, 3, 4 nonattacking nightriders, with sum_n a_q(n) x^n = P(x)/D(x) in results/result_q<q>.json:
  1. D is the stated product of cyclotomic polynomials (degree 7, 31, 477);
  2. q! times the series of P/D agrees with every CRT residue of the counting run (results/residues/), i.e. with
     the engine's values of N_q(n) = q! a_q(n) modulo each prime, for n = 0..M (M = 4862 for q = 4);
  3. q = 2 equals the formula of OEIS A172141;
     q = 3 agrees with the OEIS A173429 b-file (n = 1..1000) and with brute force (n = 1..20);
     q = 4 agrees with Kotesovec's values (n = 2..100) and with brute force (n = 1..9);
  4. each cyclotomic factor of D has a witness (p, r) with Phi_m(r) = 0 and P(r) != 0 mod p, so P/D is in lowest
     terms and deg D is the least order of a linear recurrence;
  5. the minimal period (lcm of the orders) and the number of combinatorial types -lc(P)/lc(D).
Run from the repository root or from checks/."""
import json
import math
import os
from fractions import Fraction

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
RES = os.path.join(ROOT, 'results')


def load(path):
    return open(os.path.join(RES, path)).read()


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def divexact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c, r = divmod(a[i + len(b) - 1], b[-1])
        assert r == 0
        q[i] = c
        for j, y in enumerate(b):
            a[i + j] -= c * y
    assert not any(a[:len(b) - 1])
    return q


_cyc = {}


def cyclo(m):
    if m not in _cyc:
        num = [-1] + [0] * (m - 1) + [1]
        for d in range(1, m):
            if m % d == 0:
                num = divexact(num, cyclo(d))
        _cyc[m] = num
    return _cyc[m]


def series(P, D, T):
    s = []
    for n in range(T):
        v = P[n] if n < len(P) else 0
        v -= sum(D[i] * s[n - i] for i in range(1, min(n, len(D) - 1) + 1))
        assert v % D[0] == 0
        s.append(v // D[0])
    return s


def peval(c, r, p):
    v = 0
    for x in reversed(c):
        v = (v * r + x) % p
    return v


def ok(cond, msg):
    print(('  ok    ' if cond else '  FAIL  ') + msg)
    if not cond:
        raise SystemExit(1)


def table(text):
    return {int(n): int(v) for n, v in (line.split()[:2] for line in text.split('\n') if line.strip() and not line.startswith('#'))}


cert = json.loads(load('certificates.json'))
for q in (2, 3, 4):
    R = json.loads(load(f'result_q{q}.json'))
    P = [int(c) for c in R['P']]
    D = [int(c) for c in R['D']]
    ex = {int(m): e for m, e in R['exponents'].items()}
    print(f'q = {q}: deg D = {len(D) - 1}, deg P = {len(P) - 1}')

    prod = [1]
    for m, e in sorted(ex.items()):
        for _ in range(e):
            prod = mul(prod, cyclo(m))
    ok(prod == D or [-c for c in prod] == D, f'D = product of Phi_m^e over {len(ex)} orders, degree {len(D) - 1}')

    lines = load(f'residues/residues_q{q}.txt').split('\n')
    primes = [int(x) for x in lines[0].split()]
    rows = [[int(x) for x in line.split()] for line in lines[1:] if line.strip()]
    a = series(P, D, max(len(rows), 1001))
    f = math.factorial(q)
    good = all(row[0] == n and all((f * a[n] - r) % p == 0 for p, r in zip(primes, row[1:]))
               for n, row in enumerate(rows))
    ok(good, f'q! * [x^n] P/D matches the counting run modulo {len(primes)} primes for n = 0..{len(rows) - 1}')

    if q == 2:
        # A172141: 2x^2(3 + 2x + x^2)(1 + x + 2x^2) / ((1 - x)^5 (1 + x)^2)
        num = mul([0, 0, 2], mul([3, 2, 1], [1, 1, 2]))
        den = mul(mul(mul([1, -1], [1, -1]), mul([1, -1], [1, -1])), mul([1, -1], mul([1, 1], [1, 1])))
        ok(series(num, den, 200) == a[:200], 'equals the OEIS A172141 formula (200 terms)')
    if q == 3:
        b = table(load('reference/b173429.txt'))
        ok(all(a[n] == v for n, v in b.items()), f'matches the A173429 b-file, n = {min(b)}..{max(b)}')
        br = table(load('reference/brute_q3.txt'))
        ok(all(a[n] == v for n, v in br.items()), f'matches brute force, n = {min(br)}..{max(br)}')
    if q == 4:
        k = {int(n): int(v) for n, v in json.loads(load('reference/kotesovec_book_q4.json')).items()}
        ok(all(a[n] == v for n, v in k.items()), f"matches Kotesovec's values, n = {min(k)}..{max(k)}")
        br = table(load('reference/brute_q4.txt'))
        ok(all(a[n] == v for n, v in br.items()), f'matches brute force, n = {min(br)}..{max(br)}')

    if str(q) in cert:
        wits = cert[str(q)]['witnesses']
        good = sorted(w[0] for w in wits) == sorted(ex) and all(
            peval(cyclo(m), r, p) == 0 and peval(P, r, p) == v != 0 for m, p, r, v in wits)
        ok(good, f'{len(wits)} coprimality witnesses: P/D is in lowest terms, least recurrence order {len(D) - 1}')
    else:
        g = P[:]
        for m in ex:
            try:
                divexact(g, cyclo(m))
                ok(False, f'Phi_{m} divides P')
            except AssertionError:
                pass
        ok(True, 'no Phi_m of D divides P: lowest terms')

    period = math.lcm(*ex)
    types = Fraction(-P[-1], D[-1]) if len(P) == len(D) - 1 else None
    print(f'  minimal period {period:,}; combinatorial types {types}')
print('ALL CHECKS PASSED')
