# Choosing the flag tree around independent return supports

Write \(S_N\) and \(H_N\) for the unmarked generalized sphere and
rational homology sphere counts at \(N\) tetrahedra. At the native size,
\[
   \log S_N\ \le\ \log H_N\
     \le\ \frac{287}{1615}\,N\log(N+1)+O(N\log\log(N+3)).
\]
The coefficient is \(0.1777089783\ldots\). The improvement from \(1/5\)
comes from recording the mates of at least \(36N/323-O(N/\log N)\)
cotree generators inside small connected subgraphs, before applying
the one-fifth elimination to the other rows. The argument counts
conjugacy classes in the flag mother and works over any field.
[Flag return record](a-quarter-bound-in-the-flag-mother.md#the-return-matrix)
· [One-fifth elimination with its program costs](one-fifth-by-propagating-two-entry-returns.md)

## Independent returns before choosing a tree

Use \(\Gamma=A_4*_{C_3}S_3\) and its distinguished word \(p=b^{-1}t\).
Suppose both factors act freely on the \(12N\) cosets and the action is
transitive. The suppressed factor-orbit graph \(D\) has \(N\) vertices,
\(2N\) edges and cycle rank \(g=N+1\). At each vertex its four distinct
ports have the six unoriented turns of a \(K_4\). Crossing a paired
port carries the three slots bijectively to the three slots of its
mate. The turns and crossings give circuits, with a circuit and its
reverse counted once. They use exactly \(6N\) turns in all.

Orient all graph edges and choose an orientation for each circuit. Its
signed edge counts give a circulation on \(D\), including at loops.
Restriction to the cotree coordinates of any spanning tree is an
isomorphism from the cycle space. Therefore, if the filled stabilizer
has first Betti number \(b_H\) over the coefficient field, these
circulations have rank \(g-b_H\) already on \(D\). Choose that many
independent ones. No record of this basis is transmitted.

Put \(T=\lceil\log(N+3)\rceil\). After discarding basis circuits of
length greater than \(T\), at least \(m\ge g-b_H-6N/T\) remain.
Make their simple conflict graph by joining distinct circuits when
they meet the same graph vertex of \(D\). Let \(d_i\) be the conflict
degree and \(\ell_i\) the full circuit length. Then
\[
                \sum_i\ell_i\le6N,\qquad \sum_i d_i\le18N.
\]
For the latter inequality, each tetrahedron has twelve unordered pairs
of distinct turns sharing a port and three pairs on disjoint ports.
A pair of turns sharing a port has a distinct partner across the
paired port: transport its two slots and take the turns containing
the transported slots. This preserves the two circuit names and is a
fixed-point-free involution on the shared-port events. Even at a
self-gluing the two events have different common ports. Thus conflicts
witnessed at a shared port give at most \(6N\) distinct unordered
pairs. The disjoint-port events add at most \(3N\) further pairs.
Discarding events on the same circuit or repeated witnesses can only
decrease this bound.

## Selecting locally overlapping circuits

For each circuit \(i\), assign each neighbour to one visited
tetrahedron where the two meet. This partitions its \(d=d_i\)
neighbours into at most \(\ell=\ell_i\) classes, each a clique.
In a uniformly random order keep \(i\) when it has at most one earlier
neighbour, or when it has exactly two and both belong to the same
class. For \(d\ge2\), if the class sizes are \(q_j\), its probability
of being kept is
\[
  \frac{1}{d+1}\left(2+\frac{\sum_j\binom{q_j}{2}}{\binom d2}\right)
  \ \ge\ F(d,\ell)
   :=\frac{2}{d+1}+\frac{d/\ell-1}{d^2-1}.
\]
The earlier neighbours form a uniformly chosen subset conditional on
their number, and \(\sum_jq_j^2\ge d^2/\ell\). At \(d=0,1\) the
selection probability is one.

A linear lower bound valid at **every** circuit is the tangent at
\((d,\ell)=(18,6)\):
\[
    F(18,6)-\frac{3577}{625974}(d-18)-\frac{1}{646}(\ell-6)
       =\frac{23328}{104329}-\frac{3577}{625974}d-\frac{\ell}{646},
       \qquad F(18,6)=\frac{36}{323}.
\]
For \(d\ge4\) this follows from joint convexity. Indeed the part
\(2/(d+1)-1/(d^2-1)\) has second derivative
\(5/(d+1)^3-1/(d-1)^3\ge0\), and the remaining part equals
\(\tfrac12[1/(\ell(d-1))+1/(\ell(d+1))]\). Each summand is jointly
convex since \(1/(xy)\) has positive definite Hessian for positive
\(x,y\). For \(d\le3\) the selection probability is at least \(1/2\),
above the intercept of the proposed affine bound. Consequently some
order keeps at least
\[
       \frac{36}{323}N-\frac{23328}{104329}b_H-O(N/T)
\]
circuits, using the two total incidence bounds and the lower bound
on \(m\).

In the selected order each vertex has at most two earlier selected
neighbours, adjacent if there are two. Form one bag per vertex from
it and these earlier neighbours; attach each bag to that of its
latest earlier neighbour when it has one. This gives a tree
decomposition in each component with at most three vertices per bag.
Both ends of a graph edge occur in its later endpoint's bag. The
bags containing a given vertex \(v\) are connected: on the parent
chain from any such bag to \(v\)'s own bag, an intermediate parent
later than \(v\) also has \(v\) as an earlier neighbour by the clique
condition.

Remove at most \(m/T\) bags so that the remaining bag-tree components
each have fewer than \(T\) bags. Process from the leaves upward; cut
a bag as soon as its attached surviving descendant subtree reaches
\(T\) bags and count nothing from that subtree higher up. Every cut
charges at least \(T\) disjoint bag positions, and all separated child
subtrees have size below \(T\). Delete the at most \(3m/T\) selected
circuits appearing in the cut bags. Every surviving conflict component
has fewer than \(T\) circuits, since a surviving vertex and all bags
containing it stay in the same bag-tree component. We have retained
\[
        k\ \ge\ \frac{36}{323}N-\frac{23328}{104329}b_H-O(N/T)
\]
independent circuits in these small components.

## Recording local cotree mates

The union of the walks in a surviving conflict component is a
connected subgraph of \(D\) with at most \(T^2\) vertices. Distinct
components have disjoint vertex sets by the definition of conflict.
A support containing \(k_j\) retained circuits has cycle rank at
least \(k_j\), since their original circulations are independent
and supported there. This includes repeated visits to a tetrahedron,
loops and parallel edges.

Choose a tree spanning each support and extend their union to a
spanning tree of \(D\). Within each support at least \(k_j\) of
its edges now lie outside the tree. Use the ordinary rooted tree
record and mark the edges of its local spanning subtrees, flagging
singleton supports as well. These markings cost \(O(N)\) bits.
Choose \(k_j\) of the internal cotree pairs for explicit local
registration. Mark their ports and at each marked source specify
its mate by a port index within the same support and the ordinary
slot identification. Each support has at most \(4T^2\) ports.
Thus the cost of all \(k=\sum_jk_j\) registrations is
\(O(N\log(T+2))\) bits. The decoder first reads the named tree,
so it can enumerate every indicated support and its ports.

Delete these \(k\) row coordinates from the full return matrix. Its
rank is at least \(g-b_H-k\). Choose a nonsingular minor of that
size; there are at most \(b_H\) further rows to supply. The known
mates are installed before decoding. Equivalently retain every
original circuit and omit the known coordinates when forming the
minor. Every remaining row still has at most three raw occurrences,
and the total mass of original circuits after reading only cotree
crossings is at most \(3g\). The one-fifth decoder therefore needs at
most \(b_H+(g-b_H-k)/5+O(g/\log(g+2))\) freely specified pairs and
\(O(g\log\log(g+3))\) additional bits. It may cross the already
installed pairs in its strand walks. There is no division by a
number of spanning trees or cuts: each complete record reconstructs
one based action, and every eligible action admits at least one record.

For \(b_H=0\) the seed coefficient at the native size is
\((1-36/323)/5=287/1615\). Pairing the seed ports costs at most
the seed count times \(\log(N+1)+O(1)\) nats. This proves the stated
estimate; the rooted flag choice costs at most a factor \(12N\).
More generally one may add
\((4/5+23328/521645)b\log(N+1)\) to its right-hand side for
the class \(b_H\le b\), uniformly in the coefficient field.
