# Free labels and short exceptions in the commutator mother

Use the [commutator comparison](generation-and-folding-in-the-commutator-mother.md)
in $F(T,B)$ on $n$ sites, with right actions. Fix $p,v$ transitive
together. Require $(p,D)$ and $(v,D)$ separately transitive. Set
$\ell=c(v^{-1}p)$.

For a passing $D$, take a set $F$ of cycles containing a choice of
tree label in $\Gamma$. Require that the other labels, outside $F$,
freely generate their subgroup in the walk quotient $H_\Gamma$.
Define
$$
               u(F)=\sum_{Z\in F}(|Z|-1).
$$
The number of passing $D$ admitting such a set with $u(F)\le r$
is at most
$$
                              C^n n^r.                         \tag{1}
$$
In particular there is an exponential bound for $r=O(n/\log(2n))$.
A sufficient condition is that the $\ell+1$ longest cycles together
have that total transposition length (use all cycles if fewer exist).
Indeed there is always a choice of at most $\ell+1$ labels, by
[Romanovskii's theorem](https://www.sciencedirect.com/science/article/pii/S0021869306005278)
on the presentation with one tree edge pinned and $\ell$ walk
relators. Thus the estimate includes bounded cycle lengths with
$\ell=O(n/\log(2n))$. It also allows unbounded cycle lengths.
When the cost of the exceptional labels is large,
[local names](local-names-for-the-return-quotient-of-the-commutator-mother.md)
give a separate bound.

## Identifying the exceptional labels

For each label of $F$, identify the first endpoints of its lifts
in $X$ together and the second endpoints together. Keep one copy
of the resulting edge. Thereafter fold lifts of the same label
sharing a first or a second endpoint, identifying the other
endpoints and the two edges. Exhausting the folds gives $\Gamma$.

To see this, use the [affine action on independent vertex potentials](local-names-for-the-return-quotient-of-the-commutator-mother.md#suppressing-the-large-labels)
with the representation induced to $H_\Gamma$ itself. Here there
are no identifications across the two banks. Give final vertex
classes distinct basis vectors. For a free label choose an invertible
linear map taking the differences of second endpoints relative to
one lift to the corresponding differences of first endpoints. This
is possible because the remaining endpoint lists are separately
without repeats. Extend these maps by induction from the free
subgroup. For labels in $F$, the resulting operators work because
each label has just one endpoint pair. The translation for each
reverse edge is then well-defined. Every imposed walk acts with
identity linear part and fixes a lift potential, hence acts trivially.
Surjectivity of $H_X\to H_\Gamma$ now makes the potential constant
on each bank. This proves the folding assertion.

Record the sites in $F$ and their permutation. This costs at most
$C_0^n n^r$ choices by inserting sites in increasing order, spending
one earlier site name per nonsingleton insertion. On each bank form
its incidence graph with the cycles of $D$ and the sites as edges.
The two rotation lists are plane by the comparison equalities.
Contract a spanning forest of the edges incident with $F$, deleting
the remaining edges at $F$. Thus each component of this subgraph
becomes one bank vertex. For each label in $F$ put back one pendant
edge to a fresh singleton label at its contracted vertex, using
the same representative site on the two banks. The resulting
rotations $P,V$ on the banks can be computed from the record and
$p,v$ alone. Indeed the contractions just concatenate cyclic lists
at their selected darts, and all the rotations used at labels
belong to $F$. Use deterministic choices of forests and corners.

Write $T$ for the remaining cycles of $D$ together with the
representatives as fixed points. Both incidence charts $(P,T)$
and $(V,T)$ are plane. The source graph on the cycles of $P,V$
with a directed edge per surviving site is exactly the graph
after identifying $F$. It is connected. Its map to $\Gamma$ is
onto on free path groups since the subsequent folds give $\Gamma$.
A fold induces a surjection since one can insert a path through
the two folded edges to change lifts at identified endpoints,
with image reducing to the empty path.

## Continuing after a split on both banks

Here is the needed extension of the [equal-rank fold argument](coding-shortest-paths-of-constant-defect-in-the-mother.md#an-elementary-sufficient-condition-for-factorization).
The two plane equalities are retained. The source graph may
now have higher rank than the target.

In the current triple $P,V,T$, let the target have vertices
the $(P,T)$ and $(V,T)$ orbits and an edge per cycle of $T$.
Use the following property. For any two source vertices, every
target path between their images can be lifted between them
up to free reduction of the image. Initially this follows from
connectedness and surjectivity on based loops, using any path
between the chosen vertices to turn the assertion into one on
loops. The property allows disconnection later.

If $T$ is nonidentity, two edges $i,j$ of the same label must
share an endpoint. Otherwise the map is locally injective, so
a reduced path has reduced image. Two vertices over the same
vertex then coincide by lifting the empty path. This forces
edge injectivity too. Use any such pair, put $t=(i\,j)$, and take
$$
                P'=tP,\qquad V'=tV,\qquad T'=Tt .
$$
This shortens $T$ by one. At least one bank splits. Each plane
equality persists. Indeed the product $TP$ is preserved and
$c(T)$ increases by one. When $P$ splits, adjoining $i\sim j$
to the new joint partition restores the old one, so the orbit
count increases by at most one. The cycle inequality forces
an increase of exactly one, separating the two new labels there.
When $P$ merges, the new $P'$ cycle already joins $i,j$,
and the joint partition is unchanged. The other bank works
identically.

First suppose the step is mixed. Fold $i,j$ in the old source to
one edge. The map to the old target factors through this graph,
so the path property holds for the factored map. The new source
folds to the same graph at the merged endpoint. The new target
folds to the old target at the corresponding endpoint of the two
new labels. Both latter folds identify edges sharing just one end.
Such folds are bijections on reduced paths between specified
endpoints, after reducing images. For instance, include the two
edges in a spanning forest, whose image is again a spanning forest
with the same free generators off it. The square commutes.
This proves the property for the new map.

If both banks split, add one auxiliary edge between the first
endpoints of $i,j$ in the new source, and one between the first
endpoints of the two new labels in the new target. Map the former
to the latter. Contract these two auxiliary edges in their
respective graphs. The same argument now works. The two edges
in each contracted graph share just their first endpoint, so
the folds are bijections on reduced paths. The common quotient
of the sources is the old source with its parallel copies $i,j$
identified. The target quotient is the old target. Since contracting
one nonloop edge preserves the path bijections, the property
holds with the auxiliary edges present.

It survives deleting both auxiliary edges. Indeed take any target
path avoiding the auxiliary edge and lift it up to reduction.
Every occurrence of that edge in the image cancels. Choose a
cancelling pair, including the intervening segment that reduces
to the empty path. The corresponding source segment starts and
ends at the same vertex because the auxiliary edge has exactly
one lift. Delete the segment and repeat. This also works if the
deletion disconnects a graph.

Thus the iteration ends at the identity using only mixed steps
and double splits. Move all double splits last by the
[transposition exchanges](sorting-double-merges-in-the-free-mother.md#three-consecutive-blocks).
Explicitly, read the transpositions in chronological order, so
$T=t_s\cdots t_1$ in right actions. Replace consecutive $t,u$
by $u,utu$ when $t$ splits twice and $u$ is mixed. The split
changed neither coarse partition, defined by the initial cycles
and preceding transpositions on its bank. For any reduced order
a merge is exactly a join of distinct coarse blocks, since all
coarse joins merge and the final plane equalities force equality
of the two counts. Hence $u$ retains its types and the second
step splits twice by the net changes. The mixed product has
exponential inventory by the [chain bound](tight-chains-of-prefixes-in-the-free-mother.md)
for arbitrary initial permutations. The final splits on the first
bank form a noncrossing choice on each current cycle and also
have exponential inventory. This proves (1).

[Checks](verify_free_label_chains.py) test the fold continuation,
including double splits and disconnected intermediate graphs.
