"""Write figure_board.tex: four nonattacking nightriders on a 9 x 9 board, with the attack lines and attacked squares
of the one in the centre. The placement is checked to be nonattacking."""
import itertools
import os

n = 9
centre = (4, 4)
pieces = [centre, (2, 4), (4, 1), (7, 6)]  # (row, column), row 0 at the top


def attacks(a, b):
    dr, dc = abs(a[0] - b[0]), abs(a[1] - b[1])
    return (dr, dc) != (0, 0) and (dc == 2 * dr or dr == 2 * dc)


assert not any(attacks(a, b) for a, b in itertools.combinations(pieces, 2))
attacked, segments = [], []
for d in [(1, 2), (2, 1), (1, -2), (2, -1)]:
    ends = []
    for s in (1, -1):
        t = 0
        while 0 <= centre[0] + s * (t + 1) * d[0] < n and 0 <= centre[1] + s * (t + 1) * d[1] < n:
            t += 1
            attacked.append((centre[0] + s * t * d[0], centre[1] + s * t * d[1]))
        ends.append((centre[0] + s * t * d[0], centre[1] + s * t * d[1]))
    segments.append(ends)
assert not set(attacked) & set(pieces)

xy = lambda r, c: (c + 0.5, n - 1 - r + 0.5)  # noqa: E731
out = ['\\begin{tikzpicture}[scale=0.42]']
for r, c in attacked:
    out.append(f'\\fill[gray!30] ({c},{n - 1 - r}) rectangle +(1,1);')
out.append(f'\\draw[gray!70, line width=0.3pt] (0,0) grid ({n},{n});')
out.append(f'\\draw[line width=0.8pt] (0,0) rectangle ({n},{n});')
for a, b in segments:
    (x1, y1), (x2, y2) = xy(*a), xy(*b)
    out.append(f'\\draw[line width=0.6pt, gray!60!black] ({x1},{y1}) -- ({x2},{y2});')
for p in pieces:
    x, y = xy(*p)
    out.append(f'\\fill ({x},{y}) circle (0.32);')
    out.append(f'\\node[white, font=\\scriptsize\\bfseries] at ({x},{y}) {{N}};')
out.append('\\end{tikzpicture}')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figure_board.tex'), 'w').write('\n'.join(out) + '\n')
print(len(attacked), 'attacked squares')
