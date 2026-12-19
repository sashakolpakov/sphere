# Individual cycle thinning in the commutator mother

Use rightmost-first products. Let $P_0,\ldots,P_{k-1}$ be a cyclic
list on $n\ge2$ names, $k\ge3$. Assume the consecutive differences
$P_i^{-1}P_{i+1}$ are transitive together and their transposition
lengths sum to $2n-2$. Each cycle in each phase gives a separate
positive word in the names, in forward order. Assume the binary
exponent vectors span all $n$ coordinates, as required if the
positive presentation is trivial.

One may select **individual cycles**. At total retained length $M$
the degree is $M$ for a connected selection. Otherwise three extra
occurrences per additional component suffice. First consider these
two tests.

* The omitted cycles form a forest in the graph below.
* The selected cycles connect the names. Equivalently their supports
  form a connected hypergraph on the $n$ names.

Then the action of the free mother $F(p,q)$ on the $M$ retained
occurrences described below is transitive. The point stabilizer
modulo the first returns of $p,q,[p,q]$ with access paths is
isomorphic to the original positive presentation. Entire runs of
unchanged arrows can disappear.

## The exact forest test

For each gap $i$ between phases $i$ and $i+1$, take one vertex per
joint orbit of $P_i,P_{i+1}$. Keep vertices at different gaps distinct.
A cycle of $P_i$ is one edge joining its containing orbit at gap $i-1$
to its containing orbit at gap $i$. This graph $H$ is connected.
For each name its successive edges connect its occurrences at all
gaps, and names in any one phase cycle share that edge. The original
permutations are transitive together by the difference hypothesis.

If $D$ is the set of omitted edges, the exact retained binary rank is
$$
              n-\bigl(|D|-|V(H)|+c_D\bigr),                      \tag{1}
$$
where $c_D$ counts components of the subgraph with edges $D$ and
all vertices, including isolated ones. In particular full rank is
equivalent to $D$ being a forest, counting a parallel pair as a cycle.

Indeed the [edge-function argument for whole phases](removing-phases-from-the-positive-return-tour.md#dependencies-of-the-cycle-vectors)
says precisely that the binary dependencies among all words are
the cut space of $H$. The bits on the vertices are the functions
constant on each gap orbit. To obtain a dependency supported on
the selected words their values must agree along $D$. The resulting
dimension is $c_D-1$, which gives (1).

Under the forest condition the two sets of words have the **same
normal closure**. At a leaf of the remaining deletion forest all
incident words but one are already imposed. They are the two
phase lists on one joint orbit. The binary rank argument gives
zero defect on every such orbit, so all but one of these words
imply the last over every group. In the
[two-tree proof](removing-phases-from-the-positive-return-tour.md#products-over-arbitrary-groups)
root the second tree at the missing word. Eliminate its other
vertices from the leaves. This sets every remaining edge value
to one after the first tree normalization, so the root word
also holds. Restore that word and continue through the forest.

## The retained permutations

A site is $(s,i)$ for a name $s$ on a selected cycle of phase $i$.
Use
$$
     q(s,i)=(P_i s,i),\qquad
     p(s,i)=(s,\text{next selected phase containing }s).
$$
The next phase is cyclic, possibly the same phase. Each name occurs
by (1). The cycles of $p$ are the names, and the cycles of $q$
are exactly the selected words.

Make the bipartite graph with vertices $O_s,I_s$ and an edge for
each retained site $(s,i)$ from $O_s$ to $I_{P_i s}$. Its rotations
are $p$ at the outgoing vertices and $(q^{-1}p q)^{-1}$ at the
incoming vertices. Thus the outgoing lists are chronological,
the incoming lists reverse chronological. Its face count is
$c(p^{-1}q^{-1}p q)$.

Before deletion this graph is connected by transitivity of the
differences. The face step at phase $i$ acts by $P_{i+1}^{-1}P_i$
on the names, so the full chart has $2n$ vertices, $kn$ edges
and $kn-2n+2$ faces. Its rotations are plane. After deleting sites
the two rotations are precisely their restrictions by first
return, since entire $q$ cycles are kept or dropped. Hence each
remaining component is plane.

To see connectivity, give the vertices any bits $f$ constant on
components. Assign
$$
                  x_s=f(O_s)-f(I_s).
$$
These bits sum to zero around each selected cycle, since
$f(O_s)=f(I_{P_i s})$ on each surviving edge. Full rank forces
$x_s=0$ for every $s$. Thus the two copies of each name lie in
the same component. Connectivity of the selected cycles now
gives a single component. The action of $p,q$ is transitive
as well.

## The return words

Fill the pure $p$ returns in the Schreier graph and contract each
$p$ cycle to its name. A $q$ arrow now gives the edge from $s$ to
$P_i s$. Equivalently use the split graph just constructed with
one extra edge $g_s:I_s\to O_s$ per name. Contracting the $g_s$
recovers the graph of name vertices.

Put $b=q^{-1}p q$. A commutator excursion in traversal order
$q,p,q^{-1},p^{-1}$ starting at site $e$ uses the turn edge $e$
forward and the turn edge $be$ backward, continuing at $p^{-1}be$.
Thus its first returns are exactly the face boundaries in the
split graph, without using the extra edges. This traversal uses
the simultaneous reverse of the two indicated rotations. It gives
the same return family up to conjugating or inverting the
commutator. Filling the faces of the connected plane graph kills
its whole path group at a basepoint, by a spanning tree followed
by elimination along the complementary dual tree.

The only remaining generators are the $g_s$. A pure $q$ return
alternates turn edges and the forward extra edges at their
targets. It gives exactly its positive word up to cyclic shift.
This proves the stabilizer assertion by the forest test.

For example take the four phases
$1,(0\,1),(0\,1\,2),(1\,2)$ and keep just the first and third
phases. The selected words span, connect and give the trivial
group. The entire runs of $1\to0$ and $2\to1$ have disappeared.

## Connecting a minimum weight basis

Suppose only the forest test holds, and let $c$ be the number of
components of the retained chart. Each contains both copies of
each of its names by the bit argument. In the full chart choose
$c-1$ missing edges joining these components in a tree.
For an edge $O_j\to I_i$ introduce one new private name $z$ and
the positive cycle
$$
                              (j,\ i,\ z).
$$
In the occurrence orders at names $j$ and $i$ use the positions
of $j$ and $i$ in that edge's old phase. This is consistent
simultaneously for the chosen edges. At any old phase the
incoming and outgoing appearances of a name are on the same
cycle, so either both were omitted or neither was. Moreover
two edges of that phase incident to the same name, one as source
and one as target, need distinct positions if both are chosen.
In that case replace the omitted position by two consecutive
positions in either order. No old position is displaced across
another.

The edges $O_j\to I_i$ now form the intended connected submap
together with the retained chart. The other two edges of each
new cycle, $O_i\to I_z$ and $O_z\to I_j$, are leaves. Their
positions on the old vertices cause no obstruction. Thus the
resulting chart is connected and plane with the two orders at
each name opposite. The new relation eliminates $z$ exactly,
and the same return proof applies. The degree is
$$
                         M'=M+3(c-1)\le M+3(n-1).
$$
Consequently one can simply omit a maximum weight spanning tree
of $H$, assigning each edge the length of its cycle. Equation (1)
proves the remaining weight is least possible at full rank. There
are exactly $n$ retained words in that case.

## Counting without phase labels

Fix $V_i$ and vary $\sigma$ in $P_i=V_i\sigma$. At each source
group the cyclic time list of its arrows into maximal runs of
one constant target. Each such run is consecutive also at the
target, since every $P_i$ is bijective. No source has a constant
target throughout, by transitivity of the differences. The number
of runs is therefore
$$
        N=\sum_i |\operatorname{supp}(P_i^{-1}P_{i+1})|
                         \le 4n-4 .
$$
Name the outgoing vertex for $s$ by $\sigma s$, and keep the
incoming name $s$. The full chart of runs, including their orders
at both ends, is now fixed independently of $\sigma$.

For every run record the number of its retained arrows, including
zero. These $N$ integers sum to $M$. Replace each run by that many
consecutive edges in chronological order and in the reverse order
at the other end. This gives the entire named retained chart.
The unlabelled action also gives this chart, using the $p$ cycles
on each shore and the target $p$ cycle of $qe$ for edge $e$.
One root edge image identifies the two charts by propagation,
since the graph is connected. Each $p$ cycle pairs its outgoing
and incoming vertices, recovering $\sigma s$ opposite $s$.

Consequently if $F_M$ different permutations give the trivial group
and admit connected selections of length $M$, even with different
selections, the [two-generator transfer](origami-sphere-lifts-on-one-four-cube-base.md)
gives
$$
         F_M\ \le\ 576\,M\binom{M+N-1}{N-1}\, S_{24M}.
$$
For the connected completion mark the first occurrence of every
new three-letter word. On the full chart this identifies the two
leaves to remove and the original names to keep. Retain the
marked edge itself. Read the pairing of the old vertices from
the full action before removing the leaves. The resulting
connected submap has $L=M+c-1$ edges. Apply the same decoder with
multiplicities including the chosen connecting edges. Thus for
fixed $M,c$ the number $F_{M,c}$ of successful permutations
admitting such selections satisfies
$$
  F_{M,c}\ \le\
  576\,2^{M'} L\binom{L+N-1}{N-1}\, S_{24M'} .
$$
Since $n\le M$, both losses are at most exponential in $M$.
It would suffice to find a fixed list and sufficiently many
permutations with small minimum weight bases and trivial groups.

[Checks of deletions, chart rotations and multiplicity decoding](verify_individual_cycle_thinning.py)
