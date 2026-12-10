"""Compare two engine outputs (sum_F |[F]| mu(F) E_F(z) as numerators over prod(1 - z^m)) as power series.
Usage: python3 compare_series.py a.txt b.txt [terms]"""
import sys


def series(fn, T):
    s = [0] * T
    for line in open(fn):
        if line[0] == '#' or not line.strip():
            continue
        key, nums = line.rstrip('\n').split('\t')
        ms = [int(x) for x in key.split(',')]
        c = [0] * T
        for e in nums.split():
            d, v = e.split(':')
            d = int(d)
            if d < T:
                c[d] += int(v)
        for m in ms:  # divide by (1 - z^m): running sum with stride m
            for i in range(m, T):
                c[i] += c[i - m]
        for i in range(T):
            s[i] += c[i]
    return s


T = int(sys.argv[3]) if len(sys.argv) > 3 else 400
a, b = series(sys.argv[1], T), series(sys.argv[2], T)
bad = [i for i in range(T) if a[i] != b[i]]
print(f"{sys.argv[1]} vs {sys.argv[2]}: {T} terms, {'IDENTICAL' if not bad else f'DIFFER at {bad[:5]}'}")
