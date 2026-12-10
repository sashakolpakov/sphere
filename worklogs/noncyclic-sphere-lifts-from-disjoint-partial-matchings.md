# Noncyclic sphere lifts from partial matchings

For each even degree \(d=2k\), the four-cube rank-two Johansson base has at least
\[
                \frac{M_k-1}{576d}
\]
unlabelled generalized triangulations of \(S^3\) on exactly \(24d\) tetrahedra
arising from lifts with noncyclic monodromy on the normalized surface.
Here \(M_k\) counts noncrossing partial matchings of \(k\) points in cyclic
order. The unrounded lower bound is convenient even for small \(k\).

## The matchings and the sphere normalization

Use the target free group \(F=\langle x,y\rangle\) and the subgroup of the
corner graph
\[
       H=\langle C,u,D\rangle,\qquad
       C=x^{-1}yx,\quad u=xy,\quad D=x^2yx^{-2}.
\]
The base sphere has four facial conjugacy classes represented, up to
orientation, by two copies each of \(C\) and \(Cu\). Also \(Du\) is conjugate
to \(Cu\). [Rank-two base and lift criterion](branched-lifts-of-the-four-proper-johansson-sphere-bases.md#the-rank-two-base)

Fix \(u\) as the forward cycle on \(\mathbb Z/d\). On its \(k\) even sites
choose a noncrossing partial matching \(y\). Each chord is a transposition,
and all unused sites are fixed. Put \(x=u y\) and \(z=u^{-1}y u\) in the
sheet action, composing permutations right to left. The supports of
\(y,z\) are disjoint. Since \(y^2=1\), the permutation \(C=yzy=z\) is a
rotated noncrossing partial matching. If it has \(t\) chords, then
\(c(C)=d-t\) and \(c(Cu)=t+1\), where \(c\) counts all cycles.
Indeed each disjoint noncrossing chord splits a region of the disk into
two. The successor of a boundary interval in the resulting region
traversal is given by \(Cu\), since at each chord endpoint the traversal
continues at its mate. Thus \(c(C)+c(Cu)=d+1\), the sphere Euler condition
for the normalized cover. Since \(u\in H\) is transitive, this
normalization is connected and the extreme links are copies of the
base spheres.

## Killing the full fundamental group

Let \(K\le F\) stabilize one sheet. For this connected sphere normalization
the output group is \(P=K/\langle\!\langle K\cap H\rangle\!\rangle_K\).
For each sheet choose a path along the \(u\)-cycle from the base sheet.
Label an oriented step by the element of \(P\) obtained by going out on
the chosen path, taking the step, and returning on the inverse path from
its endpoint. Concatenating steps multiplies their labels in path order.
For every word of \(H\), its path from any sheet has label 1. Both chosen
paths used for that label are words in \(u\), so the based loop belongs
to \(K\cap H\). In particular every \(u\)-step has label 1.

Because \(C\) acts as an involution, its square returns to its starting
sheet with label 1. Conjugation by \(x\) gives the same property for
\(y^2\). We can therefore simplify all path words using \(y^2=1\), keeping
both the endpoint and the label. The formulas for the two subgroup
generators give
\[
                   C=y z y,\qquad u^{-2}D u^2=z y z.
\]
Every alternating three-step walk in the \(y,z\) matchings consequently
has label 1. A fixed point of either generator supplies a loop step,
whose label squares to 1.

Consider a component of the union of the two matchings. The disjoint
supports make it either a singleton or a pair of sites exchanged by
only one generator. Starting at either site, keep alternating the two
generators. On a singleton this gives a periodic walk of length 2.
On a pair it gives a walk of length 4 using both directions of the
exchange and one fixed loop at each endpoint. Write \(e_i\) for the
successive labels on that walk. The identities
\(e_i e_{i+1} e_{i+2}=1\) give \(e_i=e_{i+3}\). Both periods 2 and 4
are coprime to 3, so all these labels are equal to some \(q\) satisfying
\(q^3=1\). A fixed loop on the same walk supplies \(q^2=1\), hence \(q=1\).
This kills every \(y\)-step on every sheet. Since \(u,y\) generate \(F\)
and all their step labels vanish, every based loop has trivial image in
\(P\). The lifted cubical filling is therefore \(S^3\).

## Forgetting the names and the map

For \(y\ne 1\), the nonidentity element \(C\in H\) fixes at least \(d/2\)
sheets. It cannot commute with the full cycle \(u\), whose centralizer
consists of its powers. Thus the restricted and full monodromy groups
are both noncyclic. Each isomorphism of actions in the chosen numbering
must commute with \(u\), leaving at most \(d\) numbered choices per class.

An unmarked output triangulation has at most \(24\cdot 24=576\) possible
maps of the prescribed type to the fixed 24-tetrahedron base. Choose
one particular source tetrahedron. Its target and a bijection of its
four corners determine its map. Across an incident face the labelled
base face table forces the neighbouring target and its full corner
bijection. All source tetrahedra are reached by this propagation.
The maps in this construction cover across the interiors of triangular
faces, including the faces inside a cubical chamber. Ramification on
lower-dimensional cells causes no ambiguity in this argument. Each map
recovers its graph covering by restricting to the inverse image of the
base graph of long diagonals, so it recovers its action up to sheet
relabelling. Removing the identity matching now gives the stated lower
bound on different triangulations.

Choosing the chord endpoints and matching them gives
\(M_k=\sum_j {k\choose 2j}\operatorname{Cat}_j\).
Using \(\operatorname{Cat}_j={2j\choose j}/(j+1)\) and the largest term
in the binomial sum of order \(2j\) gives
\((3^k-1)/(2(k+1)^2)\le M_k\le 3^k\). The construction therefore
has an exponential rate in the tetrahedron count.

## Where further choices could enter

Keep \(u\) a full cycle and now allow \(y\) to be any involution with a
sphere normalization. The same Euler condition implies that its
conjugate partial matching \(C\) is noncrossing. To see necessity, start
with the single cycle \(u\) and multiply by the \(t\) commuting chord
transpositions in any order. Each must increase the cycle count by one
to reach \(t+1\). If two chords interlace, using them first gives one
split followed by one merge. Conjugacy of \(Cu,Du\) and of \(C,D\) shows
that \(D\) is noncrossing as well. With the cyclic sheet names fixed
there are at most \(M_d^2\) such pairs.

Write \(R=yz\). The full permutation data satisfy
\[
           R^3=C(u^{-2} D u^2),\qquad y=R^{-1}C .
\]
If \(R\) has order coprime to 3, it is a power of \(R^3\) and has the
same order. Taking the inverse of 3 modulo that order gives the unique
cube root of coprime order. Any extra root freedom comes from forming a
single cycle of \(R\) by interlacing three equal-length cycles of \(R^3\).
This follows by cubing each disjoint cycle of \(R\). For a prescribed
grouping of three length-\(j\) cycles, their relative order and cyclic
offsets allow at most \(2j^2\) interlacings. Their product over all
triples is at most exponential in \(d\), since each uses \(3j\) sheets.
An ungrouped cycle has the unique root within its support. A candidate root
must still yield an involution \(y\) satisfying \(z=u^{-1}yu\), and the
lift must pass the fundamental-group test. The disjoint-support family
uses only roots of order one or two. A superexponential family in this
partial-matching approach would need the choices among the triple
groupings to survive those tests.

When \(R^3=1\), fix a noncrossing partial matching \(C\) and put \(V=uC\).
The possible input permutations are exactly the involutions \(y\) satisfying
\[
                       yV=Vy,\qquad (yC)^3=1 .
\]
Indeed \(C=yzy\) gives \(yC=zy=R^{-1}\) and
\(CyC=R^2y=z\). Since \(z=u^{-1}yu\), this is the commutation with \(V\).
Conversely commutation gives \(z=u^{-1}yu=CyC\), and \((yC)^3=1\)
gives \(yzy=yCyCy=C\), hence \((yz)^3=1\).

The cycles of \(V\) are the vertex rotations of a plane tree with one
half-edge for each fixed point of \(C\). Pair darts across the chords of
\(C\), leaving its fixed darts as free ends. The face walk \(VC=u\)
is transitive, and the \(t\) chords connect \(c(V)=t+1\) vertices.
Capping each free end with a leaf makes this an ordinary plane tree.
On the original darts, an involution commuting with \(V\) exchanges
equal-degree vertex cycles with reciprocal cyclic offsets. On a cycle
that it fixes setwise it acts by the identity or, at even degree, by
a half-turn. The remaining equation tests whether all cycles of \(yC\)
have length one or three. This description leaves open how many such
registrations pass the sphere group test.

Regina recognized the actual triangulations from nonidentity matchings
in degrees 4, 8, 10 and 12 on 96, 192, 240 and 288 tetrahedra.
The fixtures include nested chords, separated chords and unused even
sites. [Lifted face tables and recognition](verify_johansson_partial_matching_lifts.py)
