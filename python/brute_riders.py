"""Independent brute-force count of q nonattacking riders on an n x n board (no generating functions involved).
Two pieces attack iff their displacement is a nonzero integer multiple of one of the rider's moves (lines are not
blocked by other pieces, the convention of the OEIS / Kotesovec / Chaiken-Hanusa-Zaslavsky counts).
Usage: python3 brute_riders.py <rider> <q> <nmax>"""
import sys
from itertools import combinations

MOVES = {'queens': [(1, 0), (0, 1), (1, 1), (1, -1)], 'nightriders': [(1, 2), (2, 1), (1, -2), (2, -1)]}


def attacks(a, b, moves):
    dx, dy = b[0] - a[0], b[1] - a[1]
    for mx, my in moves:
        if dx * my == dy * mx:  # (dx, dy) on the line of (mx, my); squares distinct, so a nonzero multiple
            t = dx // mx if mx else dy // my
            if t * mx == dx and t * my == dy:
                return True
    return False


rider, q, nmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
moves = MOVES[rider]
for n in range(1, nmax + 1):
    sq = [(i, j) for i in range(n) for j in range(n)]
    att = {(a, b) for a, b in combinations(sq, 2) if attacks(a, b, moves)}
    cnt = sum(1 for c in combinations(sq, q) if not any((a, b) in att for a, b in combinations(c, 2)))
    print(n, cnt, flush=True)
