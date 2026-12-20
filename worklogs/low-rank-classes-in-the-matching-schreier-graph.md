# Counting low-rank classes in the matching Schreier graph

Take the [matching test for direct product generation](direct-product-generation-on-the-schreier-graph-of-any-matching.md).
Fix the full numerical order $U$ on $2r$ darts. For a matching
$\lambda$ let $P=U\lambda$ and let $\Gamma$ have the $P$ cycles
as vertices and the $\lambda$ pairs as edges on their respective
vertices. The test assigns vectors $v_i$ to the darts by taking
the two exponent vectors together. Thus $v_{\lambda i}=-v_i$.

**For any fixed array of vectors, at most $C^r$ matchings pass,
uniformly in dimension, multiplicities and entries.** The same
holds if one prescribes only a partition into matching classes of
bounded rank. The vectors inside the classes may depend arbitrarily
on the matching. Here are a quantitative form and an extension to
overlapping allowed sets.

## The rank used

Work over any field. Direct product generation makes the map from
the cycle space of $\Gamma$ to the vector space of the two factors,
by summing signed dart values, surjective. Both spaces have dimension
$r+1-c(P)=2g$, so the map is injective. In fact only injectivity is
needed. For every subset $E$ of edges this gives
$$
      \beta(E)\le\operatorname{rank}(v_e:e\in E),               \tag{1}
$$
choosing either orientation, where $\beta$ is cycle rank including
loops and parallel edges. One can equivalently use vectors modified by
a vertex gradient, since all cycle sums are unchanged.

Suppose a known partition of the darts into classes of sizes
$2s_1\le\cdots\le2s_l$ is preserved by the matching, with $s_i>0$.
Let $E_i$ be the set of pairs in class $i$. Suppose
$\beta(E_i\cup\cdots\cup E_l)\le b_i$. Put $s_0=1$. Then the
number of matchings is at most
$$
                    C^r \prod_{i=1}^l (s_i/s_{i-1})^{2b_i}.    \tag{2}
$$
In particular given separate vector rank bounds $h_i$ on the
classes, take $b_i=\sum_{j\ge i}h_j$, giving
$$
                            C^r \prod_i s_i^{2h_i}.             \tag{3}
$$
This is exponential whenever $\sum h_i\log s_i=O(r)$, for
example if $h_i=O(s_i/\log(2s_i))$. For a fixed array partition
by equality of vectors up to sign, discard the case of an odd size,
and use $h_i\le1$. The argument does not require any prescribed
coordinates beyond the partition and rank bounds.

## A bound for the successive joins

Starting at $U$, multiply on the right by the transpositions
of $\lambda$ in class order, with any order within each class.
Let $j_i$ count the steps in class $i$ joining two current cycles.
Every other step splits a cycle. For a suffix with $s$ remaining
pairs, $J$ remaining joins and $c'$ current cycles,
$$
                         c(P)=c'+s-2J .
$$
Let $o$ count the orbits of the current permutation together
with the remaining transpositions. These are also the orbits
using $P$ instead of the current permutation. Hence the remaining
subgraph on all $c(P)$ vertices has $o$ components. Also
$J\ge c'-o$, since the first edge between any two previously
separate components necessarily joins cycles. Thus
$$
                        \beta(E_i\cup\cdots\cup E_l)
                      =s-c(P)+o=2J-c'+o\ \ge J .              \tag{4}
$$
This bounds the joins cumulatively. A rank estimate on one
class alone need not bound its joins in a partially assembled order.

## Recording one class

The current permutation is known. For a class of $s$ pairs
taking $j$ joins, the matching can be recorded in at most
$$
                             C^s(2s)^{2j}                       \tag{5}
$$
ways. The integer $j$ is independent of the ordering of those
pairs, since it is determined by the change in cycle count.

First choose a spanning forest of the class links between
the current cycles. Store its $f$ transpositions by marking their
ends and recording their pairing, at cost at most $2^{2s}(2s)^f$.
Perform them first. The remaining pairs all lie within
individual cycles now. On each such cycle restrict to the
ordered remaining marks, ignoring empty cycles. Restriction
preserves all subsequent joins and splits by first return.

For an order $H$ on $2a$ marks of one of these cycles, let $L$
be its matching and let $b$ joins be needed. The rotation $H L$
has $a+1-2b$ vertices and edge pairing $L$. This is a connected
graph because $H$ is full. Choose a spanning tree. Record the
rooted plane tree with its cyclic orders, then put back the
$4b$ other edge ends in their positions in the tree corners.
This takes $2^{O(a)}$ choices by the balanced parentheses code
and a weak composition, including a choice of root. For a tree
of one vertex use one cyclic list of the other ends. Record
the pairing of the $4b$ ends in at most $(2a)^{2b}$ ways.
From the recovered rotation and pairing one reads $H$ itself.
Specifying which dart starts the given list, at cost $2a$,
therefore identifies every numerical mark. The numbers $b$ per
cycle can also be stored in $2^{O(s)}$ ways by composition.
Since $f+\sum b=j$, this proves (5).

Store the $j_i$ by a weak composition using $O(r)$ bits. Multiply
(5) over the classes, absorbing powers of two into $C^r$. Finally
$$
            \sum_i j_i\log s_i
              =\sum_i\Big(\sum_{k\ge i}j_k\Big)\log(s_i/s_{i-1}).
$$
Applying (4) proves (2).

## Overlapping allowed sets

One may instead specify sets $D_a$ of darts with every matched pair
contained in some $D_a$. Suppose the vector rank inside each set
is at most $h_a$ and let $d_i$ be the number of sets containing
dart $i$. The same argument bounds the count by
$$
             C^r\Big(\prod_i d_i\Big)
                    \prod_a \max(1,|D_a|)^{2h_a}.             \tag{6}
$$
Indeed specify one common containing set at both ends of every
pair. This determines a partition into possibly smaller classes
to which (3) applies. In particular a cover with $O(r)$ total
cardinality and $\sum_a h_a\log(1+|D_a|)=O(r)$ suffices for an
exponential bound, by the arithmetic-geometric mean inequality.

All these bounds tolerate a choice among $2^{O(r)}$ systems of
sets. For instance arbitrary cyclic intervals of total length
$O(r)$, taken as an unordered family, have that many possibilities.
Sort the starts in numerical order, write their multiplicities by
a weak composition, then write the positive lengths by another
composition. General unrecorded choices of the rank classes
remain outside the estimate.

[Checks of suffix ranks, forest removal and recovery of the cyclic orders](verify_low_rank_matching_classes.py)
