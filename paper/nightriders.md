---
title: "Three and four nonattacking nightriders on an $n \\times n$ board: exact generating functions"
author: '`Bill Parker\\[2pt]\small Mind37`{=latex}'
date: "December 10, 2026"
documentclass: article
classoption: [11pt]
geometry: margin=1in
numbersections: true
colorlinks: true
linkcolor: blue
urlcolor: blue
header-includes: |
  \usepackage{amsmath,amssymb,amsthm}
  \usepackage{booktabs,longtable}
  \usepackage{needspace}
  \usepackage{tikz}
  \newtheorem{theorem}{Theorem}
  \newtheorem{lemma}{Lemma}
  \newtheorem{corollary}{Corollary}
  \theoremstyle{remark}
  \newtheorem{remark}{Remark}
abstract: |
  A nightrider is the fairy-chess piece that moves any number of knight's steps in one direction. Let $u(q; n)$ be
  the number of ways to place $q$ mutually nonattacking nightriders on an $n \times n$ board. For each $q$ it is a
  quasipolynomial in $n$, so its generating function is rational. For three nightriders, Kotěšovec found the
  generating function empirically in 2010; Chaiken, Hanusa and Zaslavsky called it "undoubtedly correct, though
  unproved". For four nightriders no formula had been found or even guessed. We compute both exactly, with a
  certified denominator bound:

  - for $q = 3$ the reduced denominator is $(1-x)^7\Phi_2^4\Phi_3\Phi_4\Phi_5^2\Phi_{10}^2$, of degree 31,
    confirming Kotěšovec's formula;
  - for $q = 4$ the reduced denominator has degree 477, so the least order of a linear recurrence is 477, and the
    period of the quasipolynomial is $14{,}559{,}745{,}200$, which settles the conjecture that the period equals
    the denominator computed by Chaiken, Hanusa and Zaslavsky.

  As corollaries, four nightriders have 576 combinatorial types of nonattacking configuration while four queens have
  574, so for four pieces with four moves the number of types depends on the slopes of the moves. The method is the
  connected-flat computation used for eight queens, adapted to the nightrider's attack lines; it reproduces the
  published queen results for up to seven pieces, and the nightrider results agree with every independent value we
  know of.

  \medskip

  \noindent\textbf{Keywords:} nonattacking chess pieces, nightrider, quasipolynomial, rational generating function,
  linear recurrence, inside-out polytope, Ehrhart series.

  \noindent\textbf{MSC 2020:} 05A15 (primary); 05B35, 52B20, 68W30 (secondary).
---

# Introduction

The eight queens puzzle, to place eight queens on a chessboard so that no two attack each other, was posed by Max
Bezzel in 1848 and has been a standard example in combinatorics ever since [13]. Chess problemists soon asked the
same questions of other pieces, real and invented. *Fairy chess*, the composition of chess problems with invented
pieces and rules, flourished in the early twentieth century, and one of its most popular pieces is the
*nightrider*, popularised by the British problemist T. R. Dawson. It is a knight that keeps going: it moves any
number of knight's steps in one direction, so it attacks along lines of slope $\pm 2$ and $\pm 1/2$
(Figure \ref{fig:board}). Counting nonattacking placements of such pieces has a tradition of its own. Kotěšovec's
book [7] collects several hundred formulas for kings, knights, bishops, nightriders and many other fairy pieces,
most of them found by computer rather than proved.

```{=latex}
\begin{figure}[t]
\centering
\input{figure_board.tex}
\caption{Four nonattacking nightriders on a $9 \times 9$ board, one of the $u(4; 9) = 655{,}852$ placements. The
lines are those along which the centre nightrider attacks, the multiples of the moves $(1, 2)$, $(2, 1)$, $(1, -2)$
and $(2, -1)$; the shaded squares are the 16 squares it attacks. No other nightrider stands on them. This paper
gives $u(3; n)$ and $u(4; n)$ for every $n$.}
\label{fig:board}
\end{figure}
```

This paper is about the variant in which the number of pieces is fixed and the board grows. For $q$
pieces that attack along lines, Chaiken, Hanusa and Zaslavsky [3] showed, using the inside-out polytopes of Beck and
Zaslavsky [1], that the count on an $n \times n$ board is a quasipolynomial in $n$ of degree $2q$. Its generating
function is therefore rational, and the least order of a linear recurrence for the counts is the degree of its
reduced denominator.

Let $u(q; n)$ be the number of ways to place $q$ mutually nonattacking nightriders on an $n \times n$ board. As for queens, attacks are not blocked by other pieces. Kotěšovec [7] found generating functions for
$q = 2$ and, empirically, for $q = 3$ (OEIS A172141 and A173429 [11]). Chaiken, Hanusa and Zaslavsky studied
nightriders in Part V of their series [5]. They proved formulas for the top three coefficients of $u(q; n)$ for
every $q$, and called Kotěšovec's three-nightrider formula "undoubtedly correct, though unproved". Of four
nightriders they wrote that no formula "has even been guessed", and that one was "not probable, judging by the
11-digit denominator". They computed that denominator, the least common multiple of the vertex denominators of the
inside-out polytope, as $14{,}559{,}745{,}200$, and conjectured that it equals the period. Kotěšovec computed 120
values of $u(4; n)$ but did not find a formula, estimating that over 300 would be needed [7].

**Main results.**

\begin{theorem}\label{thm:three}
For every $n \ge 0$, $u(3; n)$ is the coefficient of $x^n$ in $P_3(x)/D_3(x)$, where
\[
D_3 = (1-x)^7\,\Phi_2^4\,\Phi_3\,\Phi_4\,\Phi_5^2\,\Phi_{10}^2
\]
has degree 31 and $P_3$, of degree 30, is listed in Appendix B. $P_3$ and $D_3$ are coprime, so the least order of
an eventual linear recurrence satisfied by $u(3; n)$ is 31. This is Kotěšovec's generating function (A173429).
\end{theorem}

\begin{theorem}\label{thm:four}
For every $n \ge 0$, $u(4; n)$ is the coefficient of $x^n$ in $P_4(x)/D_4(x)$, where
\begin{align*}
D_4 = {}& (1-x)^9\,\Phi_2^6\,\Phi_3^3\,\Phi_4^3\,\Phi_5^4\,\Phi_6\,\Phi_7^2\,\Phi_8^3\,\Phi_{10}^4\,\Phi_{11}^2\,
\Phi_{12}\,\Phi_{13}\,\Phi_{14}^2\,\Phi_{15} \\
& \cdot \Phi_{16}^2\,\Phi_{17}\,\Phi_{20}^2\,\Phi_{22}\,\Phi_{23}\,
\Phi_{25}^2\,\Phi_{26}\,\Phi_{28}\,\Phi_{31}^2\,\Phi_{40}^2\,\Phi_{50}^2\,\Phi_{62}^2
\end{align*}
has degree 477 and $P_4$, of degree 476, is listed in Appendix C. $P_4$ and $D_4$ are coprime, so the least order
of an eventual linear recurrence satisfied by $u(4; n)$ is 477.
\end{theorem}

\begin{corollary}\label{cor:period}
$u(3; n)$ and $u(4; n)$ are quasipolynomials in $n$, for all $n \ge 0$, of degrees 6 and 8, with minimal periods
\[
60 \qquad\text{and}\qquad 14{,}559{,}745{,}200 = 2^4 \cdot 3 \cdot 5^2 \cdot 7 \cdot 11 \cdot 13 \cdot 17 \cdot 23 \cdot 31 .
\]
\end{corollary}

\begin{proof}
Since $\deg P_q < \deg D_q$, partial fractions give $u(q; n) = \sum_\zeta p_\zeta(n)\zeta^{-n}$ for all $n \ge 0$,
over the roots $\zeta$ of $D_q$ (the poles of the generating function), with every $p_\zeta \ne 0$ because
$P_q/D_q$ is in lowest terms. The functions $n^j \zeta^{-n}$ are linearly independent, so the minimal period is the
least common multiple of the multiplicative orders of the roots (the order of $\zeta^{-1}$ equals that of $\zeta$): $\operatorname{lcm}(1, 2, 3, 4, 5, 10) = 60$ and the lcm of the 26 orders in $D_4$, which is the number shown.
\end{proof}

For four nightriders this confirms the conjecture of [5] that the period equals their denominator
$14{,}559{,}745{,}200$.

The numerator is the new object for $q = 4$. A recurrence of order 477 needs 477 initial values, and only 120 have
been computed before [7]. The rational function gives every value; Table \ref{tab:first} lists the first.

\begin{table}[h]
\centering
\small
\begin{tabular}{rr@{\hspace{3em}}rr}
\toprule
$n$ & $u(4; n)$ & $n$ & $u(4; n)$ \\
\midrule
2 & 1 & 7 & 68{,}540 \\
3 & 18 & 8 & 232{,}164 \\
4 & 412 & 9 & 655{,}852 \\
5 & 3{,}046 & 10 & 1{,}680{,}033 \\
6 & 17{,}365 & 100 & 377{,}304{,}175{,}866{,}020 \\
\bottomrule
\end{tabular}
\caption{The first values of $u(4; n)$, and $u(4; 100)$. All agree with Kotěšovec's enumeration [7].}
\label{tab:first}
\end{table}

**Combinatorial types.** Chaiken, Hanusa and Zaslavsky [3] attach a combinatorial type to every nonattacking
configuration. For labelled pieces it records, for each attack line through each piece, on which side of that line
each other piece lies; equivalently, it is the region of the attack arrangement in $\mathbb{R}^{2q}$ (Section 2)
that contains the configuration. Relabelling the pieces permutes the regions, and the unlabelled types are the
orbits. Types are not placements up to rotations and reflections of the board, and they do not depend on the board
size. By Ehrhart reciprocity the number of unlabelled types is $(-1)^{2q}$ times the counting quasipolynomial
evaluated at $n = -1$ [1, 3]. Chaiken, Hanusa and Zaslavsky
observed that three queens and three nightriders have the same number of types and asked whether the number depends
only on the number of moves [3]; Hanusa and Zaslavsky proved that for three pieces it does [6]. Jensen [8] bounded
the number for four pieces and raised the possibility that riders with the same number of moves but different
slopes have different numbers of types.

\begin{corollary}\label{cor:types}
Four nightriders have 576 combinatorial types of nonattacking configuration on the square board. Four queens have
574. So for four pieces with four moves the number of types depends on the slopes of the moves, not only on the
number of moves.
\end{corollary}

\begin{proof}
When $\deg P = \deg D - 1$, the reciprocity $\sum_{n \ge 1} u(-n) x^n = -A(1/x)$ for the rational generating
function $A = P/D$ [12, Prop. 4.2.3] gives $u(-1) = -\operatorname{lc}(P)/\operatorname{lc}(D)$, where $\operatorname{lc}$ is the
leading coefficient. For four nightriders this is 576; for four queens, from the generating function in [9, 10], it
is 574 (OEIS A238844 [11]). The same computation gives 4 and 36 types for two and three nightriders, the values
$r$ and $r(r^2 + 3r - 1)/3$ of the two- and three-piece formulas of [6] at $r = 4$ moves, as for queens.
\end{proof}

The value 576 can also be checked without the Ehrhart series or the generating function. By Zaslavsky's theorem
[14] the number of regions of a central arrangement is $\sum_F |\mu(\hat 0, F)|$ over its flats. From the class
table of four nightriders (Section 3), the orbit-weighted sums of $\mu$ by rank are
$1, -24, 242, -1296, 3807, -5592, 2862$, so the arrangement has $13{,}824$ regions. Relabelling acts freely on them
(a region fixed by a relabelling would contain, by averaging, a point with two pieces on one square, which lies on
every hyperplane of that pair), so there are $13{,}824/4! = 576$ unlabelled types. The same count gives $8/2! = 4$
and $216/3! = 36$ for two and three nightriders. This check shares the enumeration of flats and Möbius values with
the main computation, but none of the later steps.

# The nightrider arrangement

Label the pieces $1, \dots, q$ and give piece $i$ the position $(x_i, y_i)$. For $i \ne j$ write
$\Delta x = x_i - x_j$ and $\Delta y = y_i - y_j$. The four *attack hyperplanes* of the pair are
$$2\Delta x - \Delta y = 0, \qquad 2\Delta x + \Delta y = 0, \qquad \Delta x - 2\Delta y = 0, \qquad
\Delta x + 2\Delta y = 0,$$
the lines of the moves $(1, 2)$, $(1, -2)$, $(2, 1)$, $(2, -1)$; there are $4\binom{q}{2}$ in all.

\begin{lemma}\label{lem:arrangement}
A point of $\{1, \dots, n\}^{2q}$ lies on none of the attack hyperplanes if and only if it places $q$ nightriders on
distinct squares, no two attacking each other.
\end{lemma}

\begin{proof}
If two pieces share a square then $\Delta x = \Delta y = 0$, which lies on all four hyperplanes of the pair. For
distinct squares, $2\Delta x = \Delta y$ holds exactly when $(\Delta x, \Delta y) = t(1, 2)$ for a nonzero integer
$t$, which is an attack along that line; the other three hyperplanes are the same with the other moves.
\end{proof}

So inclusion--exclusion over the flats of this arrangement counts nonattacking placements, exactly as for queens.
No separate treatment of coincident pieces is needed: a physical move needs a nonzero displacement, but each
hyperplane deliberately contains the zero displacement.

# The computation

We use the method of the eight-queens paper [9], whose lemmas are stated for queens but use only the following
properties of the arrangement: it is central, each hyperplane involves two pieces, the forms are integral, and the
symmetries of the square act on it. We summarise it and give the changes for nightriders.

1. **Flats and connected contributions.** A *flat* is an intersection of attack hyperplanes; the flats, ordered by
   reverse inclusion, form the intersection lattice, with Möbius function $\mu$. With $L_F(n)$ the number of points
   of $F$ in $\{1, \dots, n\}^{2q}$, inclusion--exclusion gives $q!\,u(q; n) = \sum_F \mu(\hat 0, F) L_F(n)$
   (Beck and Zaslavsky [1]; Chaiken, Hanusa and Zaslavsky [3]). For a flat $F$ on pieces $[k]$, join $i$ and $j$
   when $F$ lies in a hyperplane of that pair; $F$ is *connected* if this graph is. The connected contribution
   $C_k(n) = \sum_{F \text{ connected on } [k]} \mu(\hat 0, F) L_F(n)$ is a signed inclusion--exclusion term, not a
   count. Every equation of a flat involves two pieces of one component, so a flat whose graph has components
   $B_1, \dots, B_s$ is a product of connected flats on the coordinates of the $B_j$. These use disjoint
   coordinates, so the lattice-point counts multiply, and the interval below $F$ is the product of the intervals
   below its factors, so the Möbius values multiply too. Grouping the flats by their components gives the
   exponential formula [9]; here, with $C_1(n) = n^2$,
   $$3!\,u(3; n) = C_1^3 + 3C_1C_2 + C_3, \qquad 4!\,u(4; n) = C_1^4 + 6C_1^2C_2 + 3C_2^2 + 4C_1C_3 + C_4.$$
2. **Symmetry.** The group $S_q \times D_4$ acts on the flats; the half-turn acts trivially. A symmetry of the
   square permutes the four families of attack lines. For nightriders, numbering the forms
   $2x - y, 2x + y, x - 2y, x + 2y$ as $0, 1, 2, 3$, the transpose acts as $(0\,2)(1\,3)$ and the reflection
   $x \mapsto -x$ as $(0\,1)(2\,3)$, a group of order 4, as for queens. The program derives this action from the
   forms rather than assuming it.
3. **Möbius values** come from Weisner's theorem averaged over the atoms below each flat, with cover counts
   computed for symmetry classes; this is valid in any geometric lattice.
4. **Lattice points: the one real change from queens.** Translating every piece by $(-1, -1)$ preserves every
   attack equation and maps $\{1, \dots, n\}^2$ to $\{0, \dots, n-1\}^2$, so
   $L_F(n) = \#\bigl(F \cap \{0, \dots, n-1\}^{2k}\bigr)$. Let the columns of an integer matrix $K$ be a basis of
   the lattice $F \cap \mathbb{Z}^{2k}$. Then $\lambda \mapsto K\lambda$ is a bijection from $\mathbb{Z}^d$ onto
   $F \cap \mathbb{Z}^{2k}$, and
   $$L_F(n) = \#\bigl((n-1)Q \cap \mathbb{Z}^d\bigr), \qquad Q = \{\lambda \in \mathbb{R}^d : 0 \le K\lambda \le \mathbf{1}\},$$
   the Ehrhart function of $Q$ at $n - 1$. The basis must span all of $F \cap \mathbb{Z}^{2k}$: a basis of a proper
   sublattice would miss board points. The queens program used one coordinate per block of equal $x$ and per block
   of equal $y$, which works because two of the queen's forms are the coordinates themselves. For nightriders we
   keep all $2k$ original coordinates, write the attack equations as integer rows, and compute their kernel by
   unimodular column operations, which gives a saturated basis. The directional forms could serve as coordinates
   only with an extra congruence: from $u = 2x - y$ and $v = x - 2y$, $x = (2u - v)/3$ and $y = (u - 2v)/3$, so a
   pair $(u, v)$ comes from a square exactly when $u + v \equiv 0 \pmod 3$, and counting every integer pair would
   count points that are not on the board. Pieces on the same square are detected by equality in two independent
   forms. The Ehrhart series of $Q$ is computed exactly by double description, a
   pulling triangulation, the half-open decomposition of Köppe and Verdoolaege [4], and fundamental
   parallelepipeds.
5. **A denominator proved in advance.** This step turns finitely many computed values into a formula for every
   $n$. Let $\mathcal{M}_k$ be the set of vertex denominators of the connected $k$-piece polytopes, and
   $\mathcal{R}$ the set of divisors of the numbers $\operatorname{lcm}(m_1, \dots, m_s)$ over partitions
   $k_1 + \dots + k_s = q$ with $m_r \in \mathcal{M}_{k_r}$.

   *Claim [9].* $\sum_{n \ge 0} q!\,u(q; n)\,x^n = P_{\mathrm{full}}/D_{\mathrm{bound}}$ with
   $D_{\mathrm{bound}} = \prod_{m \in \mathcal{R}} \Phi_m^{2q+1}$ and
   $\deg P_{\mathrm{full}} \le \deg D_{\mathrm{bound}}$.

   *Reasons.*
   (a) A polytope whose vertices have denominators dividing $m$ has an Ehrhart series with poles only at roots of
   unity whose order divides $m$ [9]. So for $n \ge 1$, $C_k(n)$ is a sum of terms
   $n^j \zeta^{n}$ with $\zeta^m = 1$ for some $m \in \mathcal{M}_k$.
   (b) By step 1, $q!\,u(q; n)$ is a sum of products of such terms, one factor per component. If
   $\zeta_r^{m_r} = 1$ for each factor, then $\prod_r \zeta_r$ is a root of unity whose order divides
   $\operatorname{lcm}(m_1, \dots, m_s)$, so it lies in $\mathcal{R}$.
   (c) $q!\,u(q; n)$ has degree at most $2q$ in $n$, so each root appears with a polynomial factor of degree at most
   $2q$, a pole of order at most $2q + 1$; this gives $D_{\mathrm{bound}}$.
   (d) A quasipolynomial gives a numerator of degree below that of its denominator. The value at $n = 0$ may differ
   from the quasipolynomial's; correcting it adds a constant times $D_{\mathrm{bound}}$ to the numerator, so
   $\deg P_{\mathrm{full}} \le \deg D_{\mathrm{bound}}$.

   Since $D_{\mathrm{bound}}$ is known and $\deg P_{\mathrm{full}} \le \deg D_{\mathrm{bound}}$,
   $P_{\mathrm{full}}$ is $D_{\mathrm{bound}}$ times the series of $q!\,u(q; n)$, truncated after degree
   $\deg D_{\mathrm{bound}}$. So the exact values for $n \le \deg D_{\mathrm{bound}}$ determine the generating
   function for every $n$. The program computes about twice as many values and checks that the product vanishes
   beyond degree $\deg D_{\mathrm{bound}}$; that is a consistency check, not part of the proof.
6. **Exact values and reduction.** $q!\,u(q; n)$ is computed modulo primes near $2^{61}$ and recovered by the
   Chinese remainder theorem. Since $0 \le q!\,u(q; n) \le (n^2)^q$, the primes suffice when their product exceeds
   $2 n^{2q}$. Cyclotomic factors common to $P_{\mathrm{full}}$ and $D_{\mathrm{bound}}$ are divided out by exact
   division. Cyclotomic polynomials are irreducible over $\mathbb{Q}$, so the result is in lowest terms once no
   $\Phi_m$ of $D_q$ divides $P_q$; one modular witness per factor certifies this (Appendix A).

**What establishes what.** The evidence comes at three levels.
(i) *The counting algorithm:* steps 1--5 are proved, and the program that carries them out is the eight-queens
program with the changes above, validated as described below.
(ii) *The rational function:* the archived residues determine $P_q/D_q$, and a short script checks, from the
archived files alone, that $q!$ times the series of $P_q/D_q$ agrees with every residue and that $D_q$ is the stated
product.
(iii) *Coprimality:* the witnesses of Appendix A.
The script checks (ii) and (iii); it does not by itself establish that the residues are the true counts. That rests
on (i) and on the independent checks of Section 4.

**Validation on queens.** With the queen's forms in place of the nightrider's, the generalised program reproduces
the queen results for up to seven pieces from the eight-queens codebase: the class tables for $k \le 7$ are identical
byte for byte, the connected contributions for $k \le 7$ agree with those of [9] in their first 400 power-series
coefficients, and the assembled generating functions for $q = 2, \dots, 7$ are identical, as rational functions, to
those of [9, 10]. The eight-piece computation was not repeated.

# Results and checks

Table \ref{tab:runs} summarises the computation. The vertex denominators were
$\mathcal{M}_1 = \{1\}$, $\mathcal{M}_2 = \{1, 2\}$, $\mathcal{M}_3 = \{1, 2, 3, 4, 5, 10\}$ and
$$\mathcal{M}_4 = \{1, 2, 3, 4, 5, 6, 8, 10, 11, 12, 13, 14, 15, 16, 17, 20, 22, 23, 25, 26, 28, 40, 50, 62\}.$$
Only one component of a flat on four pieces can have a large denominator, so $\mathcal{R}$ contains no large
products: for $q = 4$ it is the 26 divisors of the elements of $\mathcal{M}_4 \cup \mathcal{M}_3$, from 1 to 62.

\begin{table}[h]
\centering
\small
\begin{tabular}{lrr}
\toprule
 & $q = 3$ & $q = 4$ \\
\midrule
classes of flats (connected) & 10 (7) & 65 (49) \\
distinct polytopes & 7 & 43 \\
simplicial cones & 137 & 2{,}754 \\
largest vertex denominator & 10 & 62 \\
$\deg D_{\mathrm{bound}}$ & 98 & 2{,}430 \\
exact values computed & $n \le 198$ & $n \le 4{,}862$ \\
primes (product) & 2 ($> 2^{121}$) & 3 ($> 2^{182}$) \\
$\deg D_q$ (least recurrence order) & 31 & 477 \\
\bottomrule
\end{tabular}
\caption{The two computations. Each took under two seconds.}
\label{tab:runs}
\end{table}

For $q = 4$ the three primes are $2^{61} - 1$, $2^{61} - 31$ and $2^{61} - 45$, and
$4{,}862^8 < 2^{98}$, far below half their product. In both cases $D_{\mathrm{bound}}$ times the computed series
vanishes in every degree from $\deg D_{\mathrm{bound}} + 1$ to the last computed value, a consistency check of the
whole computation.

**Checks against independent results.**

- **Kotěšovec's three-nightrider formula.** $P_3/D_3$ is identical, coefficient by coefficient, to the generating
  function in A173429 [11] (his factor $x^8 + x^6 + x^4 + x^2 + 1$ is $\Phi_5\Phi_{10}$), and reproduces all 1,000
  terms of its b-file.
- **Kotěšovec's four-nightrider values.** His book [7, pp. 316--317] lists $u(4; n)$ for $n \le 100$ from his own
  enumeration. All 99 nonzero values agree with $P_4/D_4$.
- **Direct counting.** A brute-force count, checking every placement pairwise, agrees for $n \le 20$ ($q = 3$) and
  $n \le 9$ ($q = 4$).
- **The denominator of [5].** The least common multiple of all our vertex denominators for $k \le 4$ is
  $14{,}559{,}745{,}200$, the value Chaiken, Hanusa and Zaslavsky obtained in Mathematica from all vertices of the
  inside-out polytope [5, Table 7.1].
- **Leading coefficients.** Writing $u(q; n) = \gamma_0 n^{2q} + \gamma_1 n^{2q-1} + \gamma_2 n^{2q-2} + \cdots$,
  the coefficients from our generating functions are $\gamma_0 = 1/q!$, $\gamma_1 = -5/6$ and $-5/12$, and
  $\gamma_2 = 4031/1440$ and $3451/1440$ for $q = 3, 4$. The value of $\gamma_2$ agrees with the general formula of
  [5, Theorem 7.3] (with $k = 4$ and $\lambda_1 = \lambda_2 = \lambda_3 = 2$) for $q = 2, 3, 4$; for $q = 4$ this is
  an independent check, since that formula was proved without our computation.

# Discussion

**Nature of the proof.** Theorems \ref{thm:three} and \ref{thm:four} are computer-assisted in the same sense as
the queens results [9, 10]: every step is a lemma, and the program carries out the steps whose inputs are too large
for hand calculation. The program is the one used for eight queens, generalised to other riders and validated by
reproducing the published queen results for up to seven pieces; its nightrider results agree with Kotěšovec's independent enumeration, with
direct counts, with the denominator of [5], and with the proved coefficient formula of [5].

**Why four nightriders is easy here.** Chaiken, Hanusa and Zaslavsky judged a four-nightrider formula improbable
because of the 11-digit denominator. That denominator is the period, not the degree of the generating function's
denominator. For $D = \prod_m \Phi_m^{e_m}$ the minimal period is the least common multiple of the multiplicative
orders of the roots of unity at which there are poles, $\operatorname{lcm}\{m : e_m > 0\}$, while the degree is
$\sum_m e_m \varphi(m)$, here 477. A
computation that certifies a denominator bound from the vertex denominators, rather than fitting a recurrence to
values, never has to reach the period.

**Further questions.** Five nightriders, partial nightriders, and other riders are within reach of the same program.
The coincidence of the degree 477 with the least recurrence order for eight queens [9] appears to be accidental.

# Code and data availability

The programs, class tables, engine outputs, CRT residues, run logs and result files are archived at Zenodo,
DOI [10.5281/zenodo.25069434](https://doi.org/10.5281/zenodo.25069434), and are on GitHub at
<https://github.com/Mind37/nightriders>. The script `checks/verify_result.py` (Python 3 only) checks in under a
second that each $D$ is the stated product of cyclotomic polynomials, that $q!$ times the series of $P/D$ agrees
with every CRT residue of the counting run, that the series agrees with the independent values of Section 4, and
that the coprimality witnesses of Appendix A are valid. It checks the stated result against the archived residues;
it does not repeat the enumeration, which requires rerunning the programs. `checks/leading_coefficients.py` repeats the comparison with
Part V's formula for $\gamma_2$. Rerunning the pipeline from the sources reproduces every result file byte for byte;
the whole nightrider computation takes a few seconds. The file `CHANGES.md` lists each change from the eight-queens
code [9], and `results/queens_regression/` holds the queens runs that reproduce the published results for
$q \le 7$. The code is released under the MIT license and the data under CC BY 4.0. The runs reported here are
those archived in version 1.0.0, DOI [10.5281/zenodo.25069435](https://doi.org/10.5281/zenodo.25069435); later
versions add this paper and change only the paper and the documentation.

# Acknowledgments {.unnumbered}

The four-nightrider values of Václav Kotěšovec were essential checks, and the theory is that of Seth Chaiken,
Christopher Hanusa and Thomas Zaslavsky. The software, computations and drafting of this paper were carried out with
some assistance from Anthropic Claude Opus 5.5 and OpenAI GPT 6 Astra. The author reviewed the work and takes full
responsibility for its content.

```{=latex}
\Needspace{10\baselineskip}
```

# References {.unnumbered}

\small

[1] M. Beck and T. Zaslavsky, Inside-out polytopes, *Adv. Math.* 205 (2006), 134--162.

[2] S. Chaiken, C. R. H. Hanusa and T. Zaslavsky, A $q$-queens problem. II. The square board, *J. Algebraic
Combin.* 41 (2015), 619--642. arXiv:1402.4880.

[3] S. Chaiken, C. R. H. Hanusa and T. Zaslavsky, A $q$-queens problem. I. General theory, *Electron. J. Combin.*
21(3) (2014), P3.33. arXiv:1303.1879.

[4] M. Köppe and S. Verdoolaege, Computing parametric rational generating functions with a primal Barvinok
algorithm, *Electron. J. Combin.* 15 (2008), R16. arXiv:0705.3651.

[5] S. Chaiken, C. R. H. Hanusa and T. Zaslavsky, A $q$-queens problem. V. Some of our favorite pieces: queens,
bishops, rooks, and nightriders, *J. Korean Math. Soc.* 57(6) (2020), 1407--1433. arXiv:1609.00853.

[6] C. R. H. Hanusa and T. Zaslavsky, A $q$-queens problem. VII. Combinatorial types of nonattacking chess riders,
*Australas. J. Combin.* 77(3) (2020), 326--335. arXiv:1906.08981.

[7] V. Kotěšovec, *Non-attacking chess pieces (chess and mathematics)*, 6th ed., 2013. Available at
<https://oeis.org/wiki/User:Vaclav_Kotesovec>.

[8] G. Jensen, Bounds for combinatorial types of non-attacking riders, 2020. arXiv:2006.12689.

[9] B. Parker, Eight nonattacking queens on an $n \times n$ board: the exact generating function and a minimal
recurrence of order 477, 2026. doi:10.5281/zenodo.24991427.

[10] B. Parker, Seven nonattacking queens on an $n \times n$ board: the exact generating function and a minimal
recurrence of order 197, 2026. doi:10.5281/zenodo.24911089.

[11] OEIS Foundation Inc., *The On-Line Encyclopedia of Integer Sequences*, <https://oeis.org>: A172141 (two
nightriders), A173429 (three nightriders) and A238844 (combinatorial types of queens).

[12] R. P. Stanley, *Enumerative Combinatorics*, vol. 1, 2nd ed., Cambridge University Press, 2012.

[13] J. Bell and B. Stevens, A survey of known results and research areas for $n$-queens, *Discrete Math.* 309(1)
(2009), 1--31.

[14] T. Zaslavsky, Facing up to arrangements: face-count formulas for partitions of space by hyperplanes, *Mem.
Amer. Math. Soc.* 1 (1975), no. 154.

\normalsize

\appendix
\clearpage

<<APPENDICES>>
