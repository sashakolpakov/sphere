# Reusing the tetrahedra and folded faces of an edge lune

For the number of unflagged generalized triangulations of the three-sphere,
the unrestricted growth rate satisfies

\[
                        \lim S_N^{1/N}>9.40015720.
\]

An inserted pair of tetrahedra creates attachment sites for the next
Pachner and lune moves, including when its original triangle was folded.
These sites give three simultaneous lower inequalities at every size.
They count actual isomorphism classes with their automorphism weights.

Give each unflagged one-vertex sphere weight \(24/|\operatorname{Aut}|\).
Write \(a_n\) for the count with one ordered tetrahedron, so total mass is
\(a_n/n\). Write \(\langle f\rangle_n\) for the weighted sum of a
statistic. Let \(G\) count tetrahedra with no self-paired facets, and let
\(P\) count physical faces between different tetrahedra. At \(n\ge2\),
connectedness allows at most one dual loop per tetrahedron, so
\(P=n+G\). All these faces permit a 2–3 move, recoverable from its new
degree-three edge. [Native move counts](counting-native-moves-on-all-one-vertex-spheres.md)

## Loop-free tetrahedra from two-site insertions

An edge of degree \(d\) supplies \(\binom{d+1}2\) unordered pairs of
side positions with repetition. Let \(F\) count pairs of *different*
positions on the same physical triangle of the same physical edge, summed
over the table. A distinct-face pair has one marked output. A repeated
position also has one. A pair of different positions on the same face
has two marked outputs relative to the old labelled tetrahedra.

For the last assertion, insert a temporary triangular pillow in the
old face. Perform the lune at its two exterior triangles, using one chosen
side at each. The original carrier continues through the pillow. Flatten
the still intact pillow to restore its original three-corner transport.
The two assignments of the different sides to the two exterior triangles
are both sphere-preserving. Viewed from a specified old bank, the inverse
lune erasures traverse the old face wire in order. Transporting the opposite
side of the first and the second erasure back along this wire yields the
two old side labels in that order. The other assignment reverses them, so
the outputs with the centre marked and old tetrahedra fixed differ. An
automorphism may exchange the two assignments. Orbit–stabilizer still
gives their full combined mass because the induced action on the surviving
old tetrahedra has trivial kernel. The same argument applies if the two
old banks belong to one tetrahedron. [Padded repeated-face construction](signed-native-lunes-and-the-sphere-growth-reduction.md) · [Relative chart verifier](verify_all_vertex_preserving_move_counts.py)

Let \(U=\sum_e\binom{d_e+1}2\). The mass of degree-two inverse marks
from size \(n\) is at least \(\langle U+F\rangle_n\).
Allocate one unit to each loop-free output tetrahedron, shared equally
among the legal lune centres incident to it. If a pair of tetrahedra
shares exactly two facets, a particular common-facet pair determines at
most one centre. A tetrahedron can participate in at most two such pairs.
If it shares three facets with its twin, it has at most three possible
centres and no other possible twin.

* For distinct old faces, each of the two new tetrahedra is loop-free
  with exactly two mutual facets. Together they receive at least one unit.
* For a single old face there are two outside banks in all. The other
  two outer facets either pair to one another on the same tetrahedron,
  or form a third mutual facet. The first case supplies at least half a
  unit from its loop-free tetrahedron. The second supplies at least
  two thirds from the two loop-free tetrahedra.

Thus each pair of different positions contributes at least one unit,
including the two charts when the face is the same. Each repeated position
contributes at least half a unit. There are \(6n\) repeated positions,
giving the universal lower bound

\[
                   \langle G\rangle_{n+2}\ge
                   \tfrac12\left\langle\sum_e d_e^2\right\rangle_n.
\]

Two disjoint improvements use the same allocation. A repeated position
on a nonloop face produces a loop-free tetrahedron whose other two
neighbours are distinct old tetrahedra. Its centre is unique, giving an
extra half unit at each of the three sides of that face. For a
distinct-face pair on an edge of degree \(d\), orient its link and
specify one starting gap and the directed interval to the second gap.
The corresponding new tetrahedron has the first and last old sectors of
this interval at its two outer facets. If they are in different old
tetrahedra, this centre is again unique, giving an extra half unit for
this tetrahedron. Of the \(d-1\) possible nonempty proper intervals from
one starting gap, at most two end on the same physical face. At most six
have their last sector in the same tetrahedron as the first, since one
tetrahedron has six parameter edges. Complementary directed intervals use
different new tetrahedra. Therefore

\[
 \langle G\rangle_{n+2}\ge
 \tfrac12\left\langle\sum_e[d_e^2+d_e(d_e-9)_+]\right\rangle_n
       +\tfrac32\langle P\rangle_n .                                  \tag{1}
\]

## Reusing the folded triangle and the opposite edge

A repeated position produces a private degree-one edge. Its tetrahedron
self-pairs its two supporting facets, fixing the edge pointwise since the
table is a manifold. Each of the two remaining facets therefore has two
equal side edges. Both are paired to the loop-free twin. These are two
distinct physical faces, and no face can be charged by two such leaves:
it has just one looped tetrahedron bank, which supports only one degree-one
edge. Thus if \(L\) counts the private degree-one leaves with a genuine
coincident-site inverse, then
\[
           F\ge2L,\qquad \langle L\rangle_{n+2}\ge6a_n.                 \tag{2}
\]
In particular the folded chart gain in the next degree-two count persists
under unlabelling.

There is also a mark on a high-degree edge opposite a new centre. For
\(k\ge2\) put \(g_k(D)=(D-k)(D-k-1)\). Allocate the amount \(g_k(D)/D\)
to each parameter sector on an output edge of degree \(D\ge4\). From its
specified sector the opposite parameter edge in that tetrahedron fixes
the lune centre uniquely. This allocated credit is disjoint from the
credits on degrees one, two and three. A directed interval containing
\(t\) old sectors gives a daughter with at least \(t+1\) sectors, including
the new one. Other folds can add sectors. For a repeated position its
long daughter contains all \(d\) old sectors. These statements follow by
tracking the two arcs of the carrier link, or by temporarily padding the
repeated face before its insertion. For \(t>k\) this gives at least
\(b_k(t)=(t-k)(t+1-k)/(t+1)\) credit since \(g_k(D)/D\) increases
for \(D\ge k+1\). Set \(b_k(t)=0\) for \(t\le k\). At most two other
positions on the initial face need to be omitted. Discarding the two
largest eligible lengths suffices. Consequently

\[
 \left\langle\sum_{D\ge4}g_k(D)\right\rangle_{n+2}
 \ge\left\langle\sum_e H_k(d_e)\right\rangle_n,\qquad
 H_k(d)=d\left[b_k(d)+\sum_{1\le t\le d-3}b_k(t)\right].                \tag{3}
\]

## Exact finite certificate

Use (1) for the number of additional Pachner sites in the next stock,
(2) for additional degree-two marks, and (3) in the same variance
identity as the previous one-vertex count. Each \(H_k\) is discretely
convex: \(b_k\) is increasing and convex above its zero interval
by \(b_k(t)=t+1-(2k+1)+k(k+1)/(t+1)\). Partial sums and multiplication
of an increasing, nonnegative convex sequence by its index preserve
convexity. Any secant between consecutive integers is therefore an affine
minorant at all integer degrees. The program sums finitely many such
minorants using the known totals of edges and sectors, restoring the
unused slack at the three marked small degrees. It uses (3) only for
\(k\ge2\).

The one-vertex flagged lower counts at sizes 11 through 14 are
263514010632, 2872802662461, 17640431497642 and 179276338449875.
Applying the existing eight-generation, multi-vertex substitution
certificate to the strengthened stock through size 75 gives the displayed
unrestricted bound. The four rational test points are
\(0.47346911+j(0.0000015)\) for \(j=-2,-1,1,2\). No sampled counts
enter the certificate. [Rational verifier](verify_reusable_lune_channels.py) · [Multi-vertex substitution proof](multivertex-cores-in-the-sphere-growth-certificate.md)
