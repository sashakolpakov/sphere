# A binary rotation test for the commutator returns with omissions

Take a transitive action of
$\Lambda=C_2*\mathbb Z=\langle b,v\mid b^2=1\rangle$ on $2q$ names,
with $b,v$ acting by $B,V$, $B$ fixed-point-free. Put
$$
              W=BV,\qquad B'=V^{-1}BV,\qquad L=BB'.
$$
Use the [three families of returns](commutator-returns-after-deleting-the-half-turn-forest.md#a-second-mother-with-no-tree-data),
called $V,W,D$ here. The $D$ family has one return of $bv^{-1}bv$
per joint orbit of $B,B'$. Allow **any omissions** in any of the
three families. Assume the retained returns with access paths normally
generate the point stabilizer.

Here is a sufficient test for transferring this action directly to the
sphere count. It uses binary equations on the graph of $B$ pairs. In
particular it allows odd lengths, arbitrary mixing of the names and the
two specific omissions in the positive quotient. It requires no slopes,
forest data or prescribed cycle count.

## Three matchings at every pair

Collapse $B$. The directed edge $i$ runs from $[i]_B$ to $[Vi]_B$.
At a vertex with names $i,Bi$ write $O_i,O_{Bi}$ for the outgoing
ends and $I_i,I_{Bi}$ for the incoming ends indexed by **terminal**
name. There are three perfect matchings on these four ends.
$$
\begin{array}{c|cc}
 V&I_i\, O_i&I_{Bi}\, O_{Bi}\\
 W&I_i\, O_{Bi}&I_{Bi}\, O_i\\
 D&I_i\, I_{Bi}&O_i\, O_{Bi}
\end{array}
$$
Alternately following edges and one matching reads exactly the
corresponding family, using each graph edge once. For $D$ one follows
$i$ forward, $B'i$ backward, and continues from $Li$. The other $L$
cycle on this orbit reverses the walk. This includes the case $B=B'$
on the orbit. In particular the walk group, pinning a spanning tree
and taking the retained products, is trivial.

Mark all edges occurring in **three** retained walks. The simplest test
is that the graph consisting of these edges is bipartite. No parity
condition is needed on any other edge.

## Optional reductions and the general test

One can first make either or both of these reductions, in the given
order. All choices can depend on the action.

1. At a repeated visit of a retained walk to a vertex, cut at the two
   visits, closing each piece separately. Repeat as desired. Each cut
   changes the matching for that family at the vertex, replacing the
   two old turns by the two new turns. Keep the new matching even if
   one later erases a walk. Both pieces are nonempty. Their relations
   imply the old relation, so the new walk group is trivial as well.
2. If an edge occurs just once in the whole retained list, delete that
   edge and its walk. Repeat as desired. Such an edge belongs to a
   closed walk using it only once and hence is not a bridge. Pin a
   spanning tree avoiding the edge and use its single equation to
   eliminate it. Connectivity and the group are unchanged. Keep all
   vertices and all other edges, including those now unused.

After these operations mark the edges still occurring three times.
Put a bit on each of the four original ends at each vertex, including
missing ends. Impose the following binary equations.

* Across each marked edge the two end bits differ.
* Where all three matchings are distinct, the four bits agree.
* Where a matching occurs twice or three times, bits differ across
  each of its two pairs. There is no equation between these pairs.

Require consistency. Without cuts the local equations are just equality,
so the test is bipartiteness after the optional deletions.

Let $F_q$ count actions up to simultaneous renaming with the omissions
specified, satisfying normal generation and admitting **some** such
choices with consistent equations. Then for an absolute $C$,
$$
                       F_q\ \le\ C^q\sum_{1\le j\le14q} S_{4j}.      \tag{1}
$$
Finitely many small cases may be absorbed in $C$.

## Checking the rotations

At a vertex form the turn graph on its four ends using all three
matchings before restriction to the walks left. The bit picks the
order $(V,W,D)$ or its inverse at each end. The local equations
make every connected component plane.

* Three different matchings form $K_4$. With all bits equal, the
  rotation followed by turn reversal has four cycles of length three.
  Indeed three successive colours give the three nonidentity elements
  of the Klein four group on the ends, with product one.
* Two equal matchings and a third different one give a square with two
  opposite sides doubled. Opposite bits at the ends of each doubled
  side give a digon there. Removing the two extra copies leaves a
  square, so this rotation is plane.
* Three equal matchings give two disjoint triples of parallel links,
  plane by the opposite orders on each pair of ends.

Erase the unused turns and deleted ends. Each component is still plane.
An end has as many slots as its edge has surviving occurrences. The two
orders across every edge are opposite, by the edge equation at three
slots and automatically at fewer.

For completeness we connect the components at each vertex, including
isolated ends of unused edges, by trivial extra walks. At each vertex
choose one end per component, list them in any cyclic order, and make
one walk of out-and-back excursions along these ends in that order.
This has length at most eight at each vertex. If there are no edges
left then $q=1$, handled separately. Otherwise all vertices have ends.

Insert the two new occurrences of an excursion consecutively at its
chosen end and in reverse order at the other end. Even if both ends of
an edge are chosen, allocate one consecutive pair for each excursion,
in reverse block order across that edge. At the chosen ends the new
turns form a cycle joining one end in each old component. At opposite
ends the returns form loops on consecutive slots. These augmentations
are plane. For the cycle one can start with the plane cycle alone and
join each old component at its selected vertex, inserting all its slots
in one gap. For a loop the new consecutive slots add one circuit.
This also covers one or two chosen ends and graph loops. The orders
are opposite on every edge and now every edge is used.

The original three families together used $6q$ occurrences. The cuts
preserve total length and the deletions decrease it, so the augmented
walks have total length at most $14q$. Apply the
[arbitrary-walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
with cost four tetrahedra per occurrence and multiplicity at most 48.

## Recovering erased edges without recording their order

There is no need to record any permutation of the cuts or deletions.
Mark the four original end positions at each vertex locally, indicating
which positions are occupied by the surviving edges, and store the three
final matchings. For each missing end mark the family of the walk used
to delete its edge. These are bounded choices per vertex, since even
a missing position is specified locally at its own vertex.

To recover a missing edge with family mark $a$, start at its end and
follow the $a$ matching, then the graph edge, alternately, until
meeting a missing end. If this end is also marked $a$, join the two
ends. Indeed the two ends lie on the same original post-cut $a$ walk,
and only one edge could have been deleted using this walk. The
procedure can always continue while edges are missing. In a witness
deletion order take the latest edge still missing. Every other edge
of its deleting walk, present at that deletion, is now known.
Thus the two ends are found, even when the walk has length one.
Every successful join is forced and a deterministic scan suffices.

The local positions $O_i,I_i,O_{Bi},I_{Bi}$ now recover $B,V$ up
to renaming, independent of the changed matchings. Specifying which
original returns were omitted costs at most $2^{6q}$. All marks
together cost at most exponentially many choices. This proves (1).

## Relation to the original count

In the [three-copy forward construction](three-shifted-copies-with-fixed-coefficients-in-the-free-mother.md#the-coefficients-and-the-slopes)
put $q=m+1$ and use the two omissions, the $W$ cycle through $o$ and
the $D$ orbit through $o$. Normal generation holds by the positive
quotient calculation. Here $U$ has the isolated cycle $(o,j)$ with
$j=Bo$, so $B'$ acts as $B$ on this pair. The two outgoing edges of
this vertex are in the omitted $D$ walk. The two incoming edges are
in the joined $W$ cycle, which contains both $o$ and $j$. Thus no
marked edge touches this vertex. The other marked edges all exchange
the original two shores. This verifies the simplest test with no
reductions at all.

The input table can be recovered with at most exponentially many
choices from the resulting action. Mark the exceptional vertex and the
plus and minus names in each other pair. Removing the inserted names
$o,j$ from the $V$ cycles restores $(p,y)$ on the pairs. The original
shores are one further bit per pair. Thus the same
[contracted-table comparison](one-common-insertion-in-the-four-returns-of-the-free-mother.md)
gives $S_N\le C_1^N\sum_{d=1}^{12N} F_{2d+1}$. In particular
unbounded logarithmic rate for these actions and for the sphere count
are equivalent. The reverse transfer above only covers actions
admitting the binary test. It does not infer this test from normal
generation alone.

## Two checks where the reductions matter

Use names $0,\ldots,2q-1$, $B(i)=i+q$ modulo $2q$, and omit the $W$
and $D$ walks at zero. These examples both satisfy
$c(V)+c(W)+o(B,B')=q+3$ and pass by elementary free substitutions.

* For $q=5$ take $V=(0\,6\,7\,8\,5\,1\,2)(3\,4\,9)$. Initially the
  marked loop at pair 4 obstructs the binary test. Repeatedly deleting
  a uniquely occurring edge and its walk suffices.
* For $q=7$ take
  $V=(0\,8\,10\,13)(1\,11\,12\,2\,3\,4\,7)(5\,6)$, fixing 9.
  Deletion alone leaves a marked loop at pair 2. First cut the $W$
  and $D$ walks at their two visits to pair 2, and the $V$ walk at
  its two visits to pair 4. Now the equations after deletion are
  consistent.

The [checker](verify_binary_commutator_rotations.py) checks the local
orders for all 96 allowed matching and bit assignments and verifies
the examples, including normal generation, recovery from the missing
ends and the Euler tests for the augmented rotations.
