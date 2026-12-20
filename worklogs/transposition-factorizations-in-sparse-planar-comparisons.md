# Transposition factorizations in sparse planar comparisons

Consider the [planar comparison graph](the-k4-minor-threshold-for-pairwise-schreier-comparisons.md)
$\Gamma$ with matchings $s_v:X\to Y$, $|X|=|Y|=n>1$, composing
rightmost first. Assume joint connectivity. Use the labels from
$X$ to $Y$ as the letters, impose the products on the alternating
comparison circuits and pin a tree. This is the filled group of the
table.

There is a smaller walk system, useful when successive matchings
change on few sites. This transfers **the compressed systems**.
Counting the original named tables at the smaller cost would require
a bound on the number of readings of the original data.

## Removing identical arrows

For each pair $x,y$ keep one edge between them for each connected
component of the subgraph of $\Gamma$ on the colours $v$ with
$s_v x=y$. Keep every comparison circuit of length greater than two
as a walk in these edges. At each site the original turn graph is
a copy of the embedded $\Gamma$. For each component just described
choose a spanning tree, the same at both ends. Contract the tree in
both copies and discard the remaining internal edges of the
component. These operations preserve the connected plane check:
they contract nonloops and then delete loops. All internal edges
discarded or contracted correspond to comparison digons. The
induced cyclic orders of the surviving occurrences agree at the
two ends, since the tree, the rotations and the deleted internal
edges coincide.

Every retained edge occurs in a walk. Indeed any proper nonempty
component has an edge of $\Gamma$ leading to another component,
and an arrow shared by all colours would give an isolated pair of
sites. The digon equations simply identify the copies being merged.
One may eliminate them before pinning a tree, since they identify
parallel edges with equal directions. This proves exact equality of
the groups. The [single walk transfer](a-single-walk-group-in-the-three-layer-action.md)
therefore gives cost
$$
                4\sum_{vw\in E(\Gamma)}
                    |\operatorname{supp}(s_w s_v^{-1})|
$$
on a pass, with at most 48 readings of the compressed walk system.

## One swap at each comparison

Suppose $s_w s_v^{-1}=t_e$ is a transposition on $Y$ for each edge
$e=vw$. The cost is then $8|E(\Gamma)|$. Conversely prescribe
transpositions on the edges of the plane dual $H$ of $\Gamma$.
Require their product around each vertex, in cyclic order, to be
one. This determines all the $s_v$ from a single initial bijection,
since the face words normally generate the closed walks of a
connected plane map. Equivalently one can pin a primal tree and
solve along the complementary dual tree. Connectivity is equivalent
to the graph on $Y$ of all the transpositions being connected.

At a vertex $f$ of $H$, take the incident transpositions in
cyclic order, using both occurrences of a loop. Split into
connected components on the symbols they move. Ignore isolated
symbols. For such a component write $s$ for its number of symbols
and $d$ for the number of occurrences. Its cyclic list still has
product one since different components have disjoint supports.
Then
$$
                             d\ge 2s-2.                        \tag{1}
$$
In fact at least $s-1$ steps join previously separate components of
the prefix graph. Every such step merges permutation cycles, and
the total numbers of splits and merges agree.

**Criterion.** A pass requires equality in every instance of (1).
With these equalities, use the graph $Q$ on $Y$ with one edge for
each transposition $t_e=(a,b)$, joining $a,b$. Pin a tree and
impose the products of the cycles in the star of each $f$: that
is, use the subgraph of $Q$ given by all edges incident to $f$ in
$H$. The resulting group is exactly the original filled group.
In particular, once the local equalities hold, the group depends
only on which edges belong to the same stars and on their two
symbols. Relative order at a star no longer enters this test.

### Labels and the rank obstruction

In any group give $s_v$ the labels $g_v(x)$. For $e=vw$ and
$y=s_v x$ put
$$
                 g_w(x)=g_v(x)\,u_e(y).
$$
The comparison digons give $u_e(y)=1$ away from the two moved
symbols, and the square gives $u_e(a)=u_e(b)^{-1}$.
Thus $u_e$ labels the directed edge $a\to b$ of $Q$, with the
inverse for $b\to a$. Reversing the traversal of $e$ in $\Gamma$
uses the same rule, since $u_e(t_e y)=u_e(y)^{-1}$.

On a face of $\Gamma$, for each starting symbol follow its successive
images under the incident transpositions and impose the product
of these directed labels. These equations are sufficient. After
the labels of a reference matching are set to one, the face
equations give a unique reconstruction of all $g_v(x)$, by the
plane map argument for each $x$. The remaining coordinate changes
are precisely the vertex changes on $Y$, since the reference
matching identifies the two sets of coordinates. In particular
one can now pin a tree of $Q$.

Over $\mathbb F_2$ each local component supplies $s$ rows summing
to zero: each edge occurrence is traversed by two starting symbols.
There are a further $n-1$ independent dependencies modulo these
component sums. To see this, index the starting symbols on every
face by $x\in X$ using the matching at its initial corner. The
sum over all faces for any fixed $x$ vanishes because each edge of
$\Gamma$ occurs on both sides. Omit rows from unmoved symbols.
A combination of these $n$ dependencies is a sum of the component
dependencies exactly when its coefficients on $X$ are constant
on every transported component. This equates the two source
indices involved in every swap. Those pairs connect $X$, since
after identifying one reference matching the successive source
permutations $s_v^{-1}s_w$ on edges generate the transitive
group of all relative matchings. Thus only a constant combination
lies in the intersection.

The rank is consequently at most $\sum(s-1)-n+1$. A binary pass
requires $|E(\Gamma)|-n+1$ while (1) gives
$\sum(s-1)\le |E(\Gamma)|$, proving the necessity.

### Full group at equality

For one component temporarily treat each occurrence as a separate
edge. The $s$ closed walks just used traverse every edge once in
each direction between them. The graph on walks obtained by joining
the two walks using each occurrence is connected. Its edges are
the transpositions conjugated back to the initial positions by the
successive prefix products, which generate the same transitive
group as the original transpositions.

Remove from this graph the edges of any spanning tree of the
component on the symbols. It remains connected: a cut supported
on the removed tree would give a nonempty even subgraph of that
tree, by summing the corresponding closed walks modulo two.
There are $d-s+1=s-1$ edges remaining, hence a tree on the walks.
Once the tree on symbols is pinned, each leaf walk kills its sole
remaining edge and the process continues. This proves, over any
group, that the local labels are exactly differences of potentials.
The condition is equivalently trivial products on every cycle
of the local subgraph of $Q$. Identifying repeated occurrences
of the same edge after this argument preserves the equivalence,
including for a loop of $H$. This proves the criterion.

## Why a free ordering at two hubs is insufficient

For $m\ge 3$ take two hubs $f,h$ in $H$ connected by $m$ paths
through vertices $g_i$, $0\le i<m$, doubling each edge of every
path. Use consecutive parallel pairs at the hubs and at $g_i$,
with opposite path orders at the hubs. The path order may be any
permutation. On $a_0,\ldots,a_m,b$ use
$$
       f g_i:\ (a_i,a_{i+1})\text{ twice},\qquad
       g_i h:\ (a_i,b)\text{ twice}.
$$
All face products are identity and all local factorizations are
minimal. Each star has only a doubled tree, so the local cycle
equations merely identify the parallel copies. The remaining graph
on the symbols has $2m$ edges and $m+2$ vertices. Its group is
free of rank $m-1$ for every ordering. Consequently exposing these
two orders by itself does not give a family of passing systems.

For a passing example let $\Gamma$ be a four-cycle on three sheets.
In cyclic order use the swaps $(01),(12),(01),(02)$. Their product
is one. Both dual stars contain all four edges and satisfy (1) at
equality, so either star already kills the full cycle group of $Q$.
The [checker](verify_sparse_planar_comparisons.py) verifies this
group directly after digon removal. It also checks the synchronized
rotations, a nonminimal four-cycle and two hub orders above.
