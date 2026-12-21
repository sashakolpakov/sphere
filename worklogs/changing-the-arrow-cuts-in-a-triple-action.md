# Independence of the arrow cuts

Use the [one-mask equations](pairing-the-closed-cycles-in-the-one-mask-mother.md)
with Q made of triples, after closing all paths to give T. Let
U=Q⁻¹TQ. Assume that each orbit of (T,U) is plane with the
product convention, i.e. cT+cU+c(TU)=n+2o(T,U). Write [i]
for that orbit. Form a directed graph with these orbits as vertices
and one edge per T cycle. Use head [i] at slot i and tail [Q⁻¹i].
Both are constant on the T cycle. Indeed Q⁻¹ T i=U Q⁻¹ i.
Assume the graph connected. Its uncut equations are
\[x_{Ti}x_{Q^2 i}x_{Qi}=1.\]
Choose a spanning tree. In each corresponding T cycle delete
the first factor in exactly one such equation.

**Leaf lemma.** At the vertex O, knowing all uncut equations at
i∈O and their neighbours Qi except possibly one occurrence implies the last. A tree cut cannot occur twice at the same vertex.
The equations at i and Qi together imply
\[d_i=x_i x_{Ti}^{-1}=x_{TQi}^{-1}x_{Qi}.\]
Solving for the common x_(Q²i) gives the equivalence. Thus only
one index may have unequal expressions. Take the first expressions
at every i. Their products in T cycle order are 1 by cancellation.
Products of their inverses in U cycle order are 1 by cancellation
using the second expressions, except possibly at a single U cycle
since TQ=QU.

Use the bipartite graph with edges i in O, rotations T,U and
vertex words d_i and d_i⁻¹ respectively in these orders. Every
one vertex equation follows from the others. Root a spanning tree
at the missing vertex and eliminate from leaves inward, splicing
cyclic words at their shared pair of inverse factors. Each such
contraction preserves the number of circuits c(TU) on O, as one
sees by skipping the two contracted ends in their turn paths.
The residual one-vertex order therefore has one more circuit
than edges, treating the empty order as one circuit. In a cyclic
order with paired ends each pair must split a circuit when the
pair swaps are applied, which forces noncrossing. The remaining
word freely reduces to 1. This proves the missing vertex equation.
It implies equality of the two expressions for the exceptional
d_i, hence the missing uncut equation.

A row j is incident to the vertices [j] and [Q⁻¹ j], because it
occurs as an i or as a Qi in the leaf lemma. Thus at a leaf in
the remaining forest of cuts the hypotheses of the lemma hold.
The row marked for that leaf cannot be a loop. Restore it and
continue by induction. Every cut assignment is consequently an
uncut assignment with the marked letters equal to 1. Conversely
such an assignment satisfies the cut equations.

**Gauge.** Choose group elements g at the vertices with one fixed
root value 1. Replace x_i by
\[g_{[i]} x_i g_{[Q^{-1}i]}^{-1}.\]
Each uncut equation is conjugated. There is a unique normalization
of any uncut assignment in which the marked letters on the
chosen tree become 1, by recursion on that tree. Changing trees
and cut positions gives inverse maps on normalized assignments,
since the composed gauge has the root value 1. The maps are word
substitutions valid in every group. This proves isomorphism of the
presentations.

For T=(D,E,F) on the a,b,c banks and Q cycling them, these vertices
are the DE,EF,FD pair orbits, and the plane condition uses c(DE),
c(EF),c(FD). In the application D=A, E=B⁻¹, F=C=C⁻¹. The plane
equalities are the original difference equalities since
c(B⁻¹ C)=c(B C). This includes the raw B involution.

**Joining two pair components.** Suppose T on one bank interchanges
two outputs at slots i,j merging the corresponding cycles, where
the two edges have one common vertex and distinct other vertices
beforehand. Suppose this identifies only those two distinct
vertices and does not split any pair orbit. Assume the plane
condition before and after the change. For an uncut assignment
after the change the old equations can fail only at i,j.
At each of the old vertices to be identified there is at most
one exceptional equation, so both follow by the leaf lemma.
Comparing the two systems now gives x_(Ti)=x_(Tj). Conversely
that equality together with the old equations implies the new ones.

Choose an old spanning tree containing both edges and select
x_(Ti), x_(Tj) on them. Its image is a new spanning tree with
one merged edge, where one of those letters can be marked.
The equality just proved gives the other mark for free, hence
the normalized solution sets are identical. This applies at every
step (3) in the [universal order-three conjugator note](a-universal-order-three-conjugator-with-one-fixed-site.md). A swap on
the left of B is a swap on the right of E=B⁻¹, still interchanging
two outputs in cycles having the required incidence.

The [alternating quotient](an-alternating-quotient-for-the-triple-action-of-the-flag-mother.md)
therefore applies to all choices of joins, tree and marked slots in
this conversion.
