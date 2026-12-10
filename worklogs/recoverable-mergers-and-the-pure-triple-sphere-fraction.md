# Recoverable circuit mergers and the sphere fraction for a single permutation

For \(m\ge1\), fix \(\gamma=(0\,1\,\dots\,3m-1)\). Choose a permutation
\(y\) consisting of \(m\) disjoint oriented triples, set \(x=\gamma y^{-1}\)
in left-composition notation, and let \(p_m\) be the fraction for which
the returns of \(x,y,[x,y]\) normally generate the sheet stabilizer.
The denominator is
\[
                           D_m=\frac{(3m)!}{3^m m!}.
\]
For \(S_N\) the number of unlabelled generalized \(N\)-tetrahedron
triangulations of \(S^3\), the following finite inequalities hold.
\[
 \frac{D_m p_m}{48m}\ \le\ S_{2m},\qquad
 S_N\ \le\ \sum_{12N\le m\le19N-1} D_m p_m .                         \tag{1}
\]
In the second inequality one can replace each summand by its number of
orbits under cyclic rotation. Thus this **single** sampling law sees
the full growth question with a polynomial loss from successful named
permutations to unmarked spheres and an intrinsic inverse starting
from arbitrary sphere triangulations. A bound
\(p_m\ge (\log\log m)^m/D_m\) along an infinite sequence would suffice.
The proofs below also give counted choices of encodings of each input.

## The exact fraction in two independent permutations

For every successful input the sum of exponents of \(y\) modulo three
vanishes on the sheet stabilizer. Indeed it vanishes on every lifted
\(x\)-cycle, every \(y^3\)-return and every commutator return, hence on
their normal closure in the stabilizer. Therefore the sheet reached
from zero by a word has a well-defined residue. The move \(x\) preserves
it and \(y\) adds one. Reading the full circuit from zero fixes the
residue of sheet \(j\) as \(j\bmod3\).

Consequently all successful inputs lie among the \((m!)^2\) choices in
which \(y\) advances the residue class. Choose arbitrary bijections
from class zero to one and from one to two. The third is the inverse
of their product. If \(f_m\) is the success fraction in these two
independent uniform bijections, then exactly
\[
                     D_m p_m=(m!)^2 f_m .                             \tag{2}
\]
Equations (1) and (2) show that superexponential sphere growth is
equivalent to \(\limsup_m \log((m!)^2 f_m)/m=\infty\). In particular,
even \(f_m\ge(\log\log m)^m/(m!)^2\) on a subsequence would prove it.

There is a direct \(2m\)-tetrahedron construction at these residues.
Collapse each \(y\)-triple to an index \(i\), retaining its three
residue layers \(j=0,1,2\). The restriction of \(x\) on layer \(j\)
is a permutation \(P_j\) of the indices. On \(m\) black and \(m\)
white tetrahedra take four matchings \(1,P_0,P_1,P_2\). A colour
matches the faces opposite that rank, respecting all three vertex
ranks. The graph is connected and bipartite. Its closed orientable
face table is a manifold away from vertices since the links of its
edges are the bicoloured circuits and an edge cannot reverse its ranks.
Truncating vertices gives a compact orientable manifold homotopy
equivalent to the dual two-skeleton.

After filling and contracting the \(y\)-triangles, each \(x\)-return
is a bicoloured circuit using the identity matching. A commutator
first return uses the other two matchings of one layer pair in opposite
directions. The three layers give all three nonreference colour pairs.
Thus these six species of returns attach exactly the dual two-cells,
including a two-edge circuit when matchings coincide. Their quotient
is the group of the truncated manifold. If it is trivial,
\(H_2(M,\partial M)=H^1(M)=0\) gives \(H_1(\partial M)=0\) by the pair
sequence. All vertex links are spheres and capping gives \(S^3\).
Conversely truncating an \(S^3\) table preserves its trivial group.

At most 24 vertex rank assignments are available on an unmarked
triangulation, by propagation from one tetrahedron. Choose one of its
\(2m\) tetrahedra as the black root. The ordered matchings reconstruct
the pair with sheet zero at layer zero of that root, and the sole
\(xy\)-circuit recovers the entire numbering. This gives the divisor
\(48m\) in (1). The \(24(3m)\)-tetrahedron Johansson construction is a
second realization of these same actions and generally has different
unmarked multiplicities.

## Joining circuits without forgetting the sites

Use left permutations. Begin with any transitive positive origami
\((x,y)\) on \(d\) sheets with \(x\) fixed-point-free and all cycles of
\(y\) of length two or three. Write \(R=xy\), with \(r+1\) cycles.
The following elementary stabilization retains the represented
manifold. Choose an old sheet \(s\), let \(t=y(s)\), and introduce
fresh sheets \(a,b,c\). Insert \(b\) immediately after \(s\) and \(c\)
immediately after \(t\) in \(x\), add \(a\) as an \(x\)-fixed point,
and add \((a\,b\,c)\) as a disjoint \(y\)-cycle. Geometrically the two
successive crossings on the \(y\)-curve bound an arc with no intervening
crossing. A parallel arc supplies the boundary-parallel tube, its new
meridian and the two new intersections. This is the product-circuit
stabilization with the two curve systems exchanged. [Geometric construction and local diagrams](../positive-origami-sphere-transfer.md#joining-all-cycles-of-the-product)

In the old \(R\), the changed successors start at \(u=y^{-1}s\) and
\(s\). In the new \(R\), the paths are \(u\to b\to R(s)\) and
\(s\to c\to a\to R(u)\). They merge two different old circuits when
\(u,s\) were on different circuits. Form a multigraph on the original
circuits, with edge labelled \(s\) joining the circuits of \(y^{-1}s,s\).
It is connected since \(R,y\) generate a transitive action.
Select a spanning tree **before making any modification**. Use its
\(r\) original sites in any order. The old \(y\)-cycles stay intact, and
each move joins exactly the components connected by its tree edge.
The result has one circuit on \(M=d+3r\) sheets.

All final \(x\)-fixed points are the new \(a\)'s. The entire newly
added population is therefore the union of the \(y\)-triples meeting
these fixed points. Delete their symbols, skipping over them in the
successor lists, to recover the original \(x,y\). In a deleted triple
start at \(a\), so its next two sites are the distinguished \(b,c\).
Following \(x\) backwards from those sites until the first retained
symbol gives \(s,t\), even if two insertions used the same endpoint.
This recovers the labelled tree up to automorphisms of the input.
The input automorphism group has order at most \(d\) by transitivity.

There are at least \(3^{r/2}\) site-labelled spanning trees. Indeed
each \(y\)-cycle supplies a closed walk of length two or three on the
merger graph. Grow a connected set by adding the vertices of a walk
that meets it and leaves it. A walk introducing one vertex has at least
two choices of labelled edge to attach it. One introducing two vertices
is a triangle and offers three choices of spanning tree. The walks are
distinct, so these choices multiply. Thus one unrooted input gives at
least \(\max(1,3^{r/2}/d)\) inequivalent outputs with the same \(M\).
[Verifier with scrambled sheet names, shared endpoints and native fillings](verify_lossless_origami_mergers.py)

## Encoding all sphere triangulations with triples only

The [three-layer flag construction](pure-triple-origamis-encode-sphere-triangulations.md)
sends an \(N\)-tetrahedron table to \(d=36N\) sheets with \(c(x)=16N\),
\(c(y)=12N\), and every \(y\)-cycle a triple. It preserves the filled
group. The length-three \(x\)-cycles distinguish one entire layer,
the other two consist of transpositions, and \(y\) names the successor
layer. Hence the pair recovers the original face-pairing table. Choose
an orientation for each unoriented input so that its flag shore has
the smaller number of fixed flags of the three-layer return. There
are at most \(2N\) such flags across both shores for \(N>1\), and
at most four for \(N=1\), by the directed self-paired facet count.
The return permutes \(12N\) flags on the chosen shore, and each
nontrivial cycle uses at least two. Hence \(c(xy)\le 7N\) for all
\(N\), and even \(c(xy)\le\lfloor 13N/2\rfloor\) for \(N>1\).
After the spanning-tree construction \(m=M/3=12N+c(xy)-1\), and all
\(y\)-cycles are still triples. Number the sheets along the sole \(xy\)
circuit. Its cyclic origin is the only naming choice. The above inverse
recovers the input, proving the second part of (1).
[Flag construction](pure-triple-origamis-encode-sphere-triangulations.md) ·
[Four-cube realization](origami-sphere-lifts-on-one-four-cube-base.md)

There is an unconditional contribution to \(D_m p_m\) from the
partitions of the contour into noncrossing triples, oriented in the
contour order. In these inputs \(c(x)+c(y)=3m+1\). The incidence graph
with one vertex for each cycle of \(x\) or \(y\) and one edge per sheet
is connected, hence a tree. Filling the \(x\)- and \(y\)-cycles alone
leaves its fundamental group, already trivial. Splitting at the triple
of the first site leaves three independent noncrossing intervals. The
generating function is \(F=1+zF^3\), giving
\[
                 D_m p_m\ \ge\ \frac{1}{2m+1}\binom{3m}{m}.
\]
For positive ribbon genus \(g\), filling just those two cycle families
instead leaves a free group of rank \(2g\) by the same incidence graph.
The commutator returns must normally generate that group. An unbounded
rate requires a further contribution from this positive-genus part.

## Census after forgetting the sheet names

The second column counts all residue-compatible permutations. The
third counts those giving spheres. Dividing into rotation orbits and
then forgetting the four colours gives the two successive counts on
the right. The last column uses Regina isomorphism signatures on
\(2m\) tetrahedra, taking the union across ribbon genera.

| Triples \(m\) | Eligible \((m!)^2\) | Named spheres | Rotation orbits of spheres | Unmarked sphere triangulations in the construction |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 1 | 1 |
| 2 | 4 | 4 | 2 | 1 |
| 3 | 36 | 33 | 5 | 4 |
| 4 | 576 | 356 | 36 | 10 |
| 5 | 14,400 | 5,082 | 342 | 81 |
| 6 | 518,400 | 81,108 | 4,556 | 730 |

Run `python3 worklogs/verify_lossless_origami_mergers.py --pure-census 6 --unmarked-small --check-crossing-factors`
in a Python environment with Regina. The
[factorization by crossing components](noncrossing-factorization-of-pure-triple-sphere-records.md)
turns these finite counts into a lower bound at arbitrarily large sizes.

## A shorter intrinsic encoding with two- and three-cycles

Here is another way to keep the entire input when mixed vertical cycle
lengths are allowed. Start with the [native signed Heegaard diagram](../positive-origami-sphere-transfer.md#a-filling-diagram-with-one-triple-per-paired-face)
of the triangulation, with one vertical meridian per paired face.
Take two disjoint parallel copies of every vertical meridian with the
same orientation. Use the majority orientation on each original face.
The doubled diagram represents the same manifold, and remains filling.
Each annulus between copies is cut by the three old horizontal passages
into rectangles. The other complementary regions remain disks.

There are \(12N\) crossings and at most \(k=4N\) negative crossings,
where here \(k\) counts negatives **after** doubling. Replace each
negative crossing by its positive stabilization. This gives
\(d=12N+2k\le20N\). The old verticals all have length three and each
new vertical has length two. The old horizontal for an edge of degree
\(v\) has length \(2v\), and every new horizontal has length two.
For each new vertical, its new horizontal is the unique length-two
horizontal incident to it whose other crossing lies on a length-three
vertical. In fact an old length-two horizontal comes from an original
degree-one edge. Its two old signed crossings have identical signs
because they meet copies of one oriented curve. It therefore meets
either two new verticals or none. This distinguishes every patch from
the permutation pair, also for degree-one edges and face self-gluings.

Undo all the sign patches. Cutting along the doubled vertical circles
now gives the four-holed sphere of each parameter tetrahedron and one
annulus between each parallel pair. Every annulus is intrinsic. Its
three disjoint horizontal arcs give the transport of the face sides.
Removing the annuli restores the original signed diagram with all
affine face identifications. Thus the forward map has an inverse on
unlabelled outputs without a list of choices for the sign patches.

After stabilization \(x\) has \(E+k\) cycles and \(y\) has \(4N+k\),
where \(E=N+V\) and \(V\) is the original vertex count. The same Euler
estimate gives \(r\le 7N+1-V\le7N\). There are no horizontal fixed
points. The intrinsic merger construction now gives a single circuit
at \(M\le41N\), with all vertical lengths two or three, and retains
both the triangulation and the chosen merger sites.
