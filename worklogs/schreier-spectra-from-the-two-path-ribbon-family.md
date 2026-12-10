# Factorially many spectra for one fixed Schreier degree

For every \(m\ge1\), a fixed free group of rank \(26\) has transitive
actions on \(4m\) points whose directed Schreier adjacency matrices
have at least

\[
                         \frac{m!}{2^{4m}}
 \tag{1}
\]

different characteristic polynomials. Loops and parallel directed edges
are allowed. All graphs have indegree and outdegree \(26\). The word
list defining the generators is independent of \(m\).

If the underlying permutation has an actual registered two-bank port
of size \(T\), these graphs have sphere hosts of size \(O(T+m)\).
The standard row-sum ribbon construction then gives at least the count
in (1) of distinct knot Alexander polynomials at the same size scale.
The geometric cost still includes \(T\).
[Two-path ribbon construction](sparse-ribbon-polynomials-and-sphere-fillings.md).

## The weighted two-path source

For \(\pi\in S_m\), put a clock on
\(L_1,\ldots,L_m,R_1,\ldots,R_m\). Define the nonnegative matrix
\(W_\pi\) by the following outgoing edges. For \(i<m\), \(L_i\)
has one edge to \(L_{i+1}\) and one to \(R_{\pi(i)}\). The vertex
\(L_m\) has two edges to \(R_{\pi(m)}\). Each \(R_j\), \(j<m\),
has two edges to \(R_{j+1}\), and \(R_m\) has two to \(L_1\).
Every row sums to two. The graph is strongly connected.

Every directed cycle uses the return edge and exactly one matching
edge. Writing \(p_\pi(x)=\det(xI-W_\pi)\), the directed-cycle
determinant expansion therefore gives

\[
 p_\pi(x)=x^{2m}
 -\sum_{i<m}2^{m-\pi(i)+1}x^{m-i+\pi(i)-1}
 -2^{m-\pi(m)+2}x^{\pi(m)-1}.
 \tag{2}
\]

These \(m!\) polynomials are distinct. Rescale (2) by setting
\(F_\pi(y)=((2y)^{2m}-p_\pi(2y))/2^{m+1}\). This gives

\[
 F_\pi(y)=\sum_{i<m}2^{m-1-i}y^{m-i+\pi(i)-1}
                          +y^{\pi(m)-1}.
 \tag{3}
\]

Suppose two permutations first differ at position \(i<m\), with
different exponents \(A,B\) in (3). The weight at that position
equals the total weight of its entire remaining suffix. Equality of
the two polynomials would force every later exponent of the first
permutation to be \(B\), and every later exponent of the second to
be \(A\). If \(A>B\), all remaining targets of the first are at
most \(A\), while the second has final target \(A+1\). Their unused
target sets cannot agree. The case \(B>A\) is symmetric. If the
first \(m-1\) targets agree, the last is already forced.

## One integral group-ring operator

Use row actions throughout: \(e_vg=e_{v\cdot g}\), and apply a word
from left to right. On the \(4m\) points \((v,\varepsilon)\), with
\(\varepsilon\in\{+,-\}\), let \(a\) advance the clock and retain
the sign. Let \(b\) interchange \(L_i\) with \(R_{\pi(i)}\) and
retain the sign. Let \(c\) reverse the sign precisely at the left
vertices. These give a transitive action of the fixed group
\(\mathbb Z*C_2*C_2=\langle a,b,c\mid b^2=c^2=1\rangle\).
Its point stabilizers have index \(4m\).

The row spaces spanned by \(e_{v,+}+e_{v,-}\) and by
\(e_{v,+}-e_{v,-}\) are invariant. On the antisymmetric space put

\[
 L=(1-c)/2,\qquad R=bLb,\qquad E=LaRa^{-1}.
\]

Here \(L,R\) project onto the left and right vertices. The projector
\(E\) selects \(L_m\), whose clock successor is right. Consequently

\[
 U=4\bigl[L(a+b)+2Ra+E(b-a)\bigr]
 \tag{4}
\]

acts by \(4W_\pi\) on the antisymmetric space and by zero on the
symmetric space. Although the projectors have denominators, \(U\)
belongs to the integral group ring. Its collected expansion is

\[
\begin{aligned}
 U={}&5a+3b-ca-3cb-4bcba\\
    &-abcb a^{-1}b+abcb+cabcb a^{-1}b-cabcb.
\end{aligned}
 \tag{5}
\]

The positive coefficients sum to ten, and the absolute negative
coefficients also sum to ten.

## A positive adjacency operator

In every action above, \(\delta=cbcb\) reverses the sign at every
vertex. It acts by \(-I\) on the antisymmetric space. Replace each
term \(-kg\) in (5) by \(+k\delta g\), retaining the positive
terms. Add the six terms

\[
                      a+\delta a+b+\delta b+c+\delta c.
 \tag{6}
\]

The result is a fixed positive list of \(26\) group elements,
counting repetitions. Give each list position its own generator of
the free group \(F_{26}\). Its adjacency matrix \(C_\pi\) is an
ordinary sum of permutation matrices. The added pairs vanish on the
antisymmetric space, so this invariant block remains \(4W_\pi\).
The symmetric block changes. Because \(a,b,c\) themselves occur in
the list, the new action is transitive and its directed graph is
strongly connected.

Thus \(\chi_{4W_\pi}\) is a monic integral divisor of
\(\chi_{C_\pi}\). A monic integral polynomial of degree \(4m\)
has at most \(2^{4m}\) monic integral divisors: if its irreducible
factor multiplicities are \(e_i\), their number is
\(\prod_i(e_i+1)\le2^{\sum_i e_i}\le2^{4m}\).
The \(m!\) distinct divisors supplied by (2) prove (1).
Different adjacency spectra also distinguish unbased coset actions.
The assertion concerns directed graphs, with edge multiplicities
retained in adjacency.

## Relative geometry and the ribbon readout

The original clock and matching have a material sphere host of size
\(O(T+m)\). Take two parallel copies in its prepared edge tubes and
split each vertex into its two sign sites. Local templates install
the left sign-flip edges and the right fixed-point loops. This gives
the actual \(a,b,c\) graph with only a constant mesh factor.

Every word in (5)--(6), including a possible leading \(\delta\), has
bounded length. Draw each new generator edge along its corresponding
old word path, using private parallel tracks. For a fixed word prefix,
the starting vertices map bijectively to the current vertices. Hence
the total load in every old edge tube and vertex ball is bounded by
the sum of the lengths of this fixed word list. Finite local routing
templates separate all tracks, including repeated visits and loops.
The old outside chart is retained, and the new graph still costs
\(O(T+m)\). This argument prices actual paths and their junctions.

Apply the row-sum star ribbon construction to \(C=C_\pi\), with
\(s=26\), \(d=4m\), and \(B=C-sI\). Its half Alexander polynomial
is

\[
                 f_C(t)=\det\bigl(I-(1-t)B\bigr).
 \tag{7}
\]

The disk-band words use \(s\) target/self crossing pairs per leaf.
They have at most \(2sd=208m\) ribbon singularities. The preceding
material graph supplies their excursions at \(O(T+m)\) total sphere
cost, by the relative construction in the linked note.

The reciprocal norm of (7) retains the full adjacency spectrum.
Every eigenvalue of \(C\) has absolute value at most \(s\), and
strong connectivity makes the Perron eigenvalue \(s\) simple.
Every nonzero eigenvalue \(\lambda\) of \(B\) consequently has
\(\operatorname{Re}\lambda<0\). Each root of (7) is
\(1-1/\lambda\), with real part greater than one. The roots of the
reciprocal factor are strictly inside the unit circle. This separates
the factors uniquely, and \(f_C(1)=1\) fixes the scalar. The degree
is \(d-1\). Finally

\[
 f_C(t)=(1-t)^d\chi_C\!\left(s+\frac1{1-t}\right)
\]

recovers \(\chi_C\). Thus (1) also counts distinct Alexander
polynomials from these actual ribbon constructions. The general
permutation port gives \(O(m\log(m+1))\) size. A superexponential
sphere consequence still requires a smaller port cost on a rich
subfamily.

## Independent check

A temporary standard-library calculation checked all permutations
through \(m=4\), followed by eight deterministic samples each at
\(m=5,6,8\), for 57 cases in total. It expanded the literal signed
permutations in (5), checked the global flip, both invariant blocks,
degree \(26\), and directed connectivity. Exact characteristic
polynomials were computed by traces and Newton identities, independently
on the full matrix and on the two blocks. Every case satisfied
\(\chi_C=\chi_{4W}\chi_{\mathrm{sym}}\) over the integers.
The exhaustive sizes had respectively \(1,2,6,24\) different spectra.
This tests the finite actions and polynomial factorization. The relative
sphere mesh and ribbon claims use the geometric construction above.
