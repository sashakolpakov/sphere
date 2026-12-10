# Counting sphere lifts by registrations between two plane trees

Fix the rank-two four-cube Johansson base and the sheet permutation
\(u=(0\,1\,\ldots\,d-1)\). Every sphere-producing lift with this \(u\)
can be counted by registering vertices of equal degree in two plane trees
with \(d\) edges. For any one registration there is an exact group test
with one generator per registered white vertex and one triangular relation
per edge. The count is a sum of nonnegative integers. The number of pairs
of trees is at most \(\operatorname{Cat}_d^2\), so an unbounded exponential
rate in this family is equivalent to an unbounded exponential rate for the
largest number of successful registrations on one fixed pair.

## Why sphere outputs in this family have planar normalization

The target graph has free group \(F=\langle u,y\rangle\). Let \(K\) be the
stabilizer of sheet zero. It has rank \(d+1\). The four base faces give
two inverse pairs of conjugacy classes in \(F\), represented by \(C\) and
\(Cu\), where \(C\) is conjugate to \(y\). For each word \(w\), its lifted
faces give one relator for each sheet cycle, namely a transported power
of \(w\) with exponent the cycle length. Conjugating \(w\) transports
these cycles bijectively and changes each resulting relator only by
conjugacy in \(K\). Inversion reverses the corresponding loops. Hence
the face quotient of \(K\) needs at most \(c(C)+c(Cu)\) relators, with
\(c\) counting all cycles. If the output is a sphere, this quotient is
trivial, so abelianization requires \(c(C)+c(Cu)\ge d+1\).
[Base face classes](branched-lifts-of-the-four-proper-johansson-sphere-bases.md#the-rank-two-base) ·
[Face quotient in arbitrary genus](high-genus-normalizations-in-sphere-dipoles.md#which-group-to-count-in-positive-genus)

The subgroup \(H\) of the corner graph contains \(u\), so the lifted
normalization is connected. Its Euler characteristic, obtained by lifting
the base sphere and capping the face cycles, is
\(2(c(C)+c(Cu)-d)\). This is at most two. Thus equality
\(c(C)+c(Cu)=d+1\) is necessary for a sphere output. In the equality
case the normalization is a sphere, and its face boundaries normally
generate the whole fundamental group of its corner graph. The remaining
sphere test is precisely \(K/\langle\!\langle K\cap H\rangle\!\rangle_K=1\).
[Lift and filling criterion](branched-lifts-of-the-four-proper-johansson-sphere-bases.md#the-two-groups-in-a-lift)

## The registrations and their group

Use left permutations, composed from right to left. Put
\[
 z=u^{-1}yu,\quad C=yzy^{-1},\quad E=z^{-1}yz,\quad
 V=uC,\quad W=uE .
\]
In the base notation \(E=u^{-2}Du^2\), so \(H=\langle u,C,E\rangle\).
The following two equations give a presentation of the free group
\(\langle u,y\rangle\) on the four generators \(u,y,C,E\).
\[
                  yW=Vy,\qquad yCy=CyE.                         \tag{1}
\]
Indeed \(yu=uz\) and \(yz=Cy=zE\) give both identities. Conversely,
the first gives \(z=CyE^{-1}\), and the second then gives \(yz=Cy=zE\).
Solving recovers both displayed definitions of \(C,E\). Thus (1)
suffices even when tested in a nonabelian group.

For every legal \(y\), the cycles of \(C,E\) have identical lengths,
as do the cycles of \(V,W\). Associate to \(C\) the bipartite ribbon
graph with rotations \(C^{-1},V\) on its two colours. With edges named
by sheets, its white-black product is \(VC^{-1}=u\). It is connected
with one face. The sphere equality gives \(d+1\) vertices, so this is
a plane tree. The same construction gives the \(E\)-tree using \(E^{-1},W\).
Rooting at sheet zero fixes all edge names by reading the contour \(u\).
There are \(\operatorname{Cat}_d\) possibilities for each tree, by the
usual balanced-parenthesis encoding of rooted ordered trees with \(d\)
edges, with the root edge directed from black to white.

Choose the two trees. The first equation of (1) says to match the
\(W\)-cycles bijectively with \(V\)-cycles of the same length, respecting
their cyclic orders. This sets the image under \(y\) of every sheet.
When the common white degree profile has \(m_\ell\) vertices of degree
\(\ell\), there are exactly
\(\prod_\ell m_\ell!\,\ell^{m_\ell}\) registrations before the second
equation. Unequal white profiles give none. Discard a registration if
the second equation fails. For each remaining \(y\), write \([j]\) for
the \(W\)-cycle of sheet \(j\). Its filled group has the presentation
\[
  \left\langle\,g_b\ (b\text{ a cycle of }W)\ \middle|\
           g_{[j]}g_{[C(y(j))]}=g_{[E(j)]}\quad(0\le j<d)\,\right\rangle .
                                                                    \tag{2}
\]

To prove this, lift the presentation complex of (1) to the sheets. Use
powers of \(u\) as paths from the base sheet to each sheet, choosing the
first \(d-1\) edges along \(u\) as the spanning tree. In the stabilizer
presentation, kill the transported steps of \(u,C,E\) from every sheet.
Each is in \(K\cap H\), and every based loop for a word in \(K\cap H\)
is a product of these steps and their inverses, by cancellation of the
intermediate base paths. This gives exactly the required normal quotient.
Read step labels in traversal order, acting with the rightmost letter
first. The first equation at sheet \(j\) identifies the \(y\)-step out
of \(W(j)\) with that out of \(j\). The second reads the three remaining
labels in (2). These are all lifts of the defining relators. With this
path convention loop labels give the group or its opposite according to
the convention for composition of loops. Inversion identifies the two.

## Counting successful registrations

Let \(B(C,E)\) count the registrations satisfying (1) and having trivial
group (2). Put \(b_d=\max B(C,E)\) over the ordered pairs of trees.
If \(T_d\) counts distinct unlabelled sphere triangulations produced
with this full-cycle \(u\), then
\[
 \frac{1}{576d}\sum_{C,E}B(C,E)\ \le\ T_d\ \le\
 \sum_{C,E}B(C,E)\ \le\ \operatorname{Cat}_d^2 b_d .
\]
Every named \(y\) occurs in exactly one summand because it determines
\(C,E\). Cyclic renumbering costs at most \(d\), and a given unmarked
triangulation admits at most 576 of the prescribed maps to this base.
Each output has \(24d\) original tetrahedra. In particular,
\(\limsup T_d^{1/d}=\infty\) if and only if \(\limsup b_d^{1/d}=\infty\).
The rotations of the registered vertices contribute at most \(e^d\),
since \(\sum m_\ell\log\ell\le\sum m_\ell\ell=d\). An unbounded rate
must therefore retain unbounded multiplicity from matching equal-degree
vertices. A constructed pair already gives
\(b_d\ge 2^{\lfloor d/8\rfloor}\) for \(d\ge8\).
[Unmarking proof](noncyclic-sphere-lifts-from-disjoint-partial-matchings.md#forgetting-the-names-and-the-map) ·
[Fixed pair with independent choices](fixed-peripheral-permutations-with-distinct-sphere-registrations.md)

Equivalently, for a pair with matching white degrees let \(q_d\) be the
fraction of its registrations that pass both tests. Put
\(L_d=\sum_\ell\log(m_\ell!)\). The precise lower-bound target on any
sequence of such pairs with \(q_d>0\) is
\[
                    \limsup_d (L_d+\log q_d)/d=+\infty .
\]
For example, \(q_d\ge e^{-L_d}(\log\log d)^d\) along an infinite
sequence would suffice. This permits a tiny success fraction. The
degree-eight construction establishes a bounded positive rate.

## Census with the cover map forgotten

The table exhausts the full-cycle lifts of this base through degree nine.
A named action uses the prescribed \(u\). A cover class identifies
actions by its cyclic centralizer. The last column counts isomorphism
signatures of the original \(24d\)-tetrahedron face tables after native
sphere recognition. At degree eight different conjugacy classes of
subgroups first give the same unmarked sphere triangulation.

| Sheets | Named planar actions | Named sphere actions | Sphere cover classes | Unmarked sphere triangulations |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 1 | 1 | 1 |
| 3 | 5 | 1 | 1 | 1 |
| 4 | 14 | 3 | 2 | 2 |
| 5 | 37 | 11 | 3 | 3 |
| 6 | 108 | 18 | 5 | 5 |
| 7 | 317 | 43 | 7 | 7 |
| 8 | 1,014 | 159 | 23 | 18 |
| 9 | 3,161 | 463 | 53 | 36 |

For example, the degree-eight permutations \(y_1=(2\,5)(3\,7)\)
and \(y_2=(2\,6)(4\,7)\) give different rotation orbits and have
identical isomorphism signatures on 192 tetrahedra. Conjugacy of
the subgroups distinguishes the covers with their map to the base.
Forgetting the map identifies these two source triangulations.

The verifier also reconstructs all 167 planar registrations through
degree six by first choosing a plane tree and solving (1). In those
degrees the direct Schreier presentation and (2) both decide every
case and agree with Regina's native sphere test, including a nontrivial
group with trivial abelianization. Use the verifier's default mode for
the group comparison and its `--census` option for the table.
[Group test and census](verify_two_tree_sphere_registrations.py)

## An integral character at two cut sites

Suppose \(y\) fixes distinct sites \(s,t\) of one \(W\)-cycle. They are
also in one \(V\)-cycle by (1). If (2) is trivial, \(y\) preserves each
of the two cyclic intervals \([s,t)\), \([t,s)\). This rules out a
specific way of multiplying the preceding construction. In \(r\) copies
one could permute the incoming rim edges at all \(2r\) sites. The first
returns of \(u\) and \(W\) to those sites are the same product of \(r\)
transpositions. Exactly \((2r-1)!\) rewiring permutations make both
returns one long cycle. But a sphere template cannot use \(y\) to
distinguish which two intervals came from the same original copy.

For the proof, left-multiply \(u\) by \(\tau=(s\,t)\) and write
\(u'=\tau u\). Its two cycles are the stated intervals.
The bipartite graph with rotations \(E^{-1},\tau W\) has \(d\) edges
and \(d+2\) vertices since \(\tau\) splits one \(W\)-cycle. It has at
least two components. Its rotation group contains \((\tau W)E^{-1}=u'\),
so it has at most two. Thus \(E\) preserves both intervals, and the
same proof with \(C,V\) shows that \(C\) does too.

Write \(f\) for the indicator of \([s,t)\), and put
\(a_j=f(yj)-f(j)\). The function \(h(q)=f(q)-f(u^{-1}q)\) is supported on
\(\{s,t\}\), so \(h(yq)=h(q)\). Consequently
\[
 f(Wj)-f(j)=h(Wj)=h(Vyj)=f(Vyj)-f(yj).
\]
This gives \(a_{Wj}=a_j\). Also
\(a_j+a_{Cyj}=f(yCyj)-f(j)=f(yEj)-f(Ej)=a_{Ej}\),
using (1) and the invariance of \(f\) under \(C,E\). Thus
\(g_{[j]}\mapsto a_j\) defines a homomorphism from (2) to \(\mathbb Z\).
If \(y\) crosses between the intervals, some value is \(1\) or \(-1\),
and the homomorphism is onto. The factorial number of named rewirings
in this construction consequently has a concrete source of overcounting.
For identical copies of a sphere template the reconnected cyclic action
is determined, up to relabelling, by a cyclic word specifying which of
the two interval types occurs at each position. Each type carries its
own unchanged restriction of \(y\). There are at most
\(\binom{2r}{r}\) such words even with a prescribed starting position.
