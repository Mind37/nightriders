"""Generate the appendices of nightriders.md from the result files and write nightriders_full.md (the file pandoc
builds). Appendix A: coprimality witnesses; B: P_3; C: P_4."""
import json
import os

# Works in math/q-queens/nightriders (mind37) and in the Mind37/nightriders repository.
RUN = next(p for p in ('../../engine/runs/nightriders/', '../results/') if os.path.exists(p + 'result_q4.json'))
cert = json.load(open(next(p for p in ('../certificates.json', '../results/certificates.json') if os.path.exists(p))))


def thin(v):
    s = str(v)
    neg = s.startswith('-')
    s = s.lstrip('-')
    parts = []
    while len(s) > 3:
        parts.insert(0, s[-3:]); s = s[:-3]
    parts.insert(0, s)
    return ('-' if neg else '') + '\\,'.join(parts)


def witness_table(q):
    w = cert[str(q)]['witnesses']
    half = (len(w) + 1) // 2
    rows = []
    for i in range(half):
        a = w[i]
        b = w[i + half] if i + half < len(w) else None
        left = f"{a[0]} & {a[1]} & {a[2]} & {a[3]}"
        right = f"{b[0]} & {b[1]} & {b[2]} & {b[3]}" if b else "& & &"
        rows.append(left + " & " + right + r" \\")
    return ("\\begin{center}\n\\small\n\\begin{tabular}{rrrr@{\\hspace{2.5em}}rrrr}\n\\toprule\n"
            "$m$ & $p$ & $r$ & $P_" + str(q) + "(r) \\bmod p$ & $m$ & $p$ & $r$ & $P_" + str(q) + "(r) \\bmod p$ \\\\\n"
            "\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n\\end{center}")


def coeff_table(q, cols):
    R = json.load(open(f'{RUN}result_q{q}.json'))
    P = [int(c) for c in R['P']]
    D = [int(c) for c in R['D']]
    assert D[0] == 1
    items = [(k, c) for k, c in enumerate(P) if c != 0]
    rows = (len(items) + cols - 1) // cols
    lines = []
    for r in range(rows):
        cells = []
        for c in range(cols):
            i = c * rows + r
            cells.append(f"{items[i][0]} & {thin(items[i][1])}" if i < len(items) else "&")
        lines.append(" & ".join(cells) + r" \\")
    spec = ("rr@{\\hspace{1.5em}}" * cols)[:-len("@{\\hspace{1.5em}}")]
    head = " & ".join(["$k$ & $p_k$"] * cols) + r" \\"
    ncol = 2 * cols
    lo = items[0][0]
    return lo, len(P) - 1, ("\\begin{small}\n\\begin{longtable}{" + spec + "}\n\\toprule\n" + head + "\n\\midrule\n\\endfirsthead\n"
                            + f"\\multicolumn{{{ncol}}}{{l}}{{\\emph{{(continued)}}}} \\\\\n\\toprule\n" + head + "\n\\midrule\n\\endhead\n"
                            + f"\\midrule\n\\multicolumn{{{ncol}}}{{r}}{{\\emph{{continued on the next page}}}} \\\\\n\\endfoot\n"
                            + "\\bottomrule\n\\endlastfoot\n"
                            + "\n".join(lines) + "\n\\end{longtable}\n\\end{small}")


lo3, hi3, t3 = coeff_table(3, 2)
lo4, hi4, t4 = coeff_table(4, 2)
app = f"""# Appendix A: the coprimality witnesses {{.unnumbered}}

For each cyclotomic factor $\\Phi_m$ of $D_q$, a prime $p$ and an integer $r$ with $\\Phi_m(r) \\equiv 0$ and
$P_q(r) \\not\\equiv 0 \\pmod p$. If $\\Phi_m$ divided $P_q$, then $P_q = \\Phi_m S$ with $S$ an integer polynomial
(since $\\Phi_m$ is monic), and $P_q(r) = \\Phi_m(r) S(r) \\equiv 0$; so each witness shows $\\Phi_m \\nmid P_q$
[9]. Since every irreducible factor of $D_q$ over $\\mathbb{{Q}}$ is one of these $\\Phi_m$ (cyclotomic polynomials are
irreducible over $\\mathbb{{Q}}$), excluding each of them proves that $P_q$ and $D_q$ are coprime.

For example, the row $m = 5$ of the table for four nightriders reads $p = 11$, $r = 3$:
$\\Phi_5(3) = 3^4 + 3^3 + 3^2 + 3 + 1 = 121 \\equiv 0 \\pmod{{11}}$, while $P_4(3) \\equiv 2 \\pmod{{11}}$, so
$\\Phi_5 \\nmid P_4$.

**Three nightriders.**

```{{=latex}}
{witness_table(3)}
```

**Four nightriders.**

```{{=latex}}
{witness_table(4)}
```

# Appendix B: the numerator for three nightriders {{.unnumbered}}

$P_3(x) = \\sum_{{k={lo3}}}^{{{hi3}}} p_k x^k$, with $D_3(0) = 1$; every coefficient is positive.

```{{=latex}}
{t3}
```

# Appendix C: the numerator for four nightriders {{.unnumbered}}

$P_4(x) = \\sum_{{k={lo4}}}^{{{hi4}}} p_k x^k$, with $D_4(0) = 1$; every coefficient is positive. Together with $D_4$ it
determines $u(4; n)$ for every $n$.

```{{=latex}}
{t4}
```
"""
s = open('nightriders.md').read()
assert '<<APPENDICES>>' in s
open('nightriders_full.md', 'w').write(s.replace('<<APPENDICES>>', app))
print('wrote nightriders_full.md;', f'P_3 terms {lo3}..{hi3}, P_4 terms {lo4}..{hi4}')
