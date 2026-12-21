# Sparse restrictions of independently chosen cyclic orders

Use rightmost-first permutations on a fixed set of $n$ sites.
For $D$ write $|D|=n-c(D)$, with fixed points counted among the cycles.
Write $Y\le D$ for $|Y|+|Y^{-1}D|=|D|$. Equivalently $Y$ splits
each $D$ cycle into a noncrossing partition in its original order.
The restriction of a full order to a nonempty set of terminals is
its first return there, with no distinguished starting terminal.

**Bound.** Fix permutations $U,D$ with
$$
              o(U,D)=1,\qquad c(U)+c(D)+c(D^{-1}U)=n+2 .
$$
Fix $s$ terminals, $1\le s\le n$. The number of different restrictions
of full orders $L=Y^{-1}U$ with $Y\le D$ is at most
$$
                \exp\big(O(s\log(2n/s))\big).              \tag{1}
$$
The same bound holds for $L=U Y$, and the absolute implicit constant
does not depend on the lengths of the cycles. The assertion concerns
just the restricted order. In particular it does not charge the
record for naming $Y$ away from the terminals.

Two applications are as follows.

* For a fixed connected compatible pair $U,W$, meaning
  $c(U)+c(W)+c(U W^{-1})=n+2$, set $D=UW^{-1}$. This gives the
  hypotheses of the bound since $D^{-1}U=W$ and the generated groups
  agree. Every common full order $U,W\le L$ occurs in (1).
  Indeed put $Y=U L^{-1}$, $Z=W L^{-1}$. Then $D=YZ^{-1}$ and
  $|Y|+|Z|=c(U)+c(W)-2=|D|$. Thus $Y\le D$ and $L=Y^{-1}U$.
* In the [simultaneous prefix count](a-simultaneous-prefix-for-the-four-return-mother.md)
  fix $X,U$ with $X$ a perfect matching and $(X,U)$ connected
  compatible. Apply the $U Y$ version with fixed permutations
  $X,U$ in that order. This covers every full order $XB$ with
  $B\le U$, including those where $YB$ in that note is not full.

## Planar overlay

The graph on sites joining consecutive members of every $U$ and
$D$ cycle is connected and has degree at most four. To check it
is plane, take the bipartite rotation system on the cycles of $U,D$
with one edge per site and rotations $U,D^{-1}$. Its circuit count
is $c(D^{-1}U)$, giving the plane equality. Replace the vertices by
their respective polygons and contract the site edges between the
polygons. This gives the stated graph, with an available polygon
interior at every cycle. Inside the $D$ polygons the successor edges
of $Y$ can be drawn without intersections since $Y\le D$. Parallel
arcs at two-cycles may be drawn side by side. Loops and repeated
edges may be ignored when taking separators. Thus we have an
augmented plane graph of degree at most six on the sites with a
fixed connected spanning subgraph. The embedding may be forgotten.

Travel along $L$ is given by a permutation on two states per site.
For $Y^{-1}U$, use
$$
          (i,0)\longmapsto(Ui,1),\qquad
          (i,1)\longmapsto(Y^{-1}i,0).
$$
For $U Y$ use $Y$ and then $U$. The transition graph has just one
directed cycle by fullness. The marked states are $(i,0)$ at the
terminals, and the desired reading is exactly their cyclic order.

## A separator record

More generally take a fixed connected bounded-degree graph on the
sites, a plane augmentation still of bounded degree, and a single
cycle on a constant number of states per site. Allow each step to
stay at its site or use one augmented edge. Mark states at the
specified $s$ sites. We prove (1) in this generality.

Set $T=(n/s)^2$. Process the whole graph as the root region,
stopping a branch when it has at most $T$ sites. At every larger
region of size $t$ use the
[planar separator theorem](https://epubs.siam.org/doi/10.1137/0136016)
in the induced subgraph of the augmentation. This gives a separator
of at most $K\sqrt{t}$ sites with two sides of size at most
$\alpha t$ for absolute $K$ and $\alpha<1$, with no edge between
the sides. Empty sides are allowed. The two sides become child
regions. The rule uses the size alone, regardless of mark locations.

When entering a region its site set is known and every transition
across its boundary is already known. Indeed such a transition must
touch an ancestor separator. At each internal node write the
following data.

1. Give the separator sites by indices in a deterministic order of
   the region. Give all incoming and outgoing transitions of the
   states there whose other ends are in the region, with both site
   and state of the other end. This costs $O(\sqrt t\log(2t))$ bits,
   including the size of the separator. Exterior transitions known
   on entry need no record.
2. In the fixed graph restricted to the region minus the separator,
   assign every connected component a bit specifying its side.
   Such a component lies wholly on one side. If $b$ fixed graph
   edges leave the region there are $O(1+b+\sqrt t)$ components.
   In fact by connectedness of the fixed spanning graph each has
   an edge either out of the region or to the separator, except
   possibly if it is the entire graph. Thus both child site sets
   are known.

Charge each inherited boundary edge in step 2 to the ancestor
separator containing its exterior endpoint. From a separator at
size $t$ each incident edge is charged at most once per subsequent
depth and for at most $O(\log(2t))$ depths by geometric shrinkage.
Thus the cost including inherited charges is $O(\sqrt{t}\log(2t))$
per internal node. In a size band $t_0<t\le 2t_0$ each site belongs
to at most a constant number of regions. Hence there are at most
$O(n/t_0)$ nodes there. Summing over $t_0=2^j T$, $j\ge0$, gives
$$
  O\!\left(\sum_{j\ge0}\frac{n}{\sqrt{2^j T}}
                              \log(2^{j+1}T)\right)
          = O\!\left(\frac n{\sqrt T}\log(2T)\right)
          = O(s\log(2n/s)).
$$
The total number of separator sites is $O(n/\sqrt T)=O(s)$ by
the same sum without its logarithmic factor.

At a leaf of size $t\le T$ take two named lists, the incoming
boundary transitions and marked states, and the outgoing boundary
transitions and marked states. Both lists are known. Give the
bijection obtained by entering along the specified transition or
departing from the specified mark, then proceeding until the first
mark or exit. An arrival at a mark stops immediately. Reversing the
cycle gives the inverse rule. There can be no interior cycle devoid
of marks since the full transition system is one cycle and $s>0$.
Thus the decoder may shortcut the leaf by this bijection, including
the case of a single root leaf without any boundary. The cost is
$O((b'+s')\log(2T))$ bits at a leaf with $b'$ incoming transitions
and $s'$ marked states. This also covers a list of length zero, for
which no bits are needed. Every incoming transition at a leaf has
its source on a separator. There are therefore $O(s)$ in total,
and at most $O(s)$ marked states. The leaf cost is again
$O(s\log(2n/s))$. The record now gives the exact cycle on marks
without supplying the augmented adjacency list. This proves (1).

## Changing the order with the colour

In the spanning-tree interlacement count one may choose the full
order **independently for each colour**. Apply (1) on the $s_i$
terminal sites of the pairs of colour $i$. The endpoints themselves
can first be marked in the fixed site set in at most
$\prod_i {n\choose s_i}$ ways, costing
$O(\sum_i s_i\log(2n/s_i))$ bits, already absorbed below.
Once the restricted order is known the ordinary
[interlacement code](interlacement-of-a-spanning-tree-in-a-common-order-of-the-mother.md)
on those sites uses $O(s_i)+O(\log(r_i!))$ bits for the matching,
where $r_i$ is its binary interlacement rank there. Thus the
additional cost over the fixed data and ordinary exponential
records is bounded by
$$
             O\!\left(\sum_i
               \big[s_i\log(2n/s_i)+\log(r_i!)\big]\right).
$$
In particular this is linear if successive noncrossing classes take
at least a fixed fraction of the remaining pairs. Indeed in that
case $s_i/n$ decreases at least geometrically in upper bound and
$x\log(2/x)=O(\sqrt{x})$ for $0<x\le1$. The same conclusion
holds allowing ranks with $\sum_i\log(r_i!)=O(n)$.
