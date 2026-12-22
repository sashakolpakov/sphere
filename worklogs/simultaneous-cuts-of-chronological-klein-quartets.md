# Three tracks and simultaneous interval cuts

Use the basic chronological model of [the Klein quartets](chronological-klein-quartets.md). All permutations
compose rightmost first. On $n$ names there are $n-1$ ordered packets.
A packet on $a,b,c,d$ has
$$
 P_i=(a\,b)(c\,d),\quad H_i=(a\,d)(b\,c),\quad
 A_i=P_iH_i=(a\,c)(b\,d).
$$
The two products in chronological listing order are one.
Assume only independence over $\mathbf F_2$ of the $n-1$ columns
$d_i$ supported on the four names of packet $i$. This follows from
the group test by using the additive group of the field. Write
$c(u)$ for number of cycles, $|u|=n-c(u)$ and $o(u_1,\ldots,u_j)$
for joint orbit count. Include every unused name as a singleton.

## The third track

Put $L_i=P_1\cdots P_{i-1}$ and $B_i=L_i A_iL_i^{-1}$.
Then all three tracks $P,H,B$ are transitive products equal to
one. Transitivity here is of all the individual permutations
on a track. For $P$ and $H$, an invariant function kills all
the columns, hence is constant. The $B$ product through a prefix
is its $H$ product times the inverse of its $P$ product, by
telescoping. More generally for a segment starting at $i$ with
products $p,h$, the $B$ product is $L_i h p^{-1}L_i^{-1}$.

In fact the transported binary columns $L_i d_i$ are independent.
If $f$ kills these columns, let $f_i=f\circ L_i$. The four
values of $f_i$ in the packet have sum zero, so the two
differences on the $P_i$ pairs agree in the binary field.
Thus $f_{i+1}-f_i=\alpha_i d_i$. Summing gives zero and every
$\alpha_i=0$. Hence $f$ is invariant under all $P_i$, as needed.
An invariant of the $B$ track kills the transported columns.

Every track consists of $2(n-1)$ transpositions after resolving
each packet into its two disjoint swaps. During any sweep, the
joins of permutation cycles are precisely the joins of components
of the graph of swaps seen so far. Indeed the product starts
and ends at the identity, there are $n-1$ joins, and joining
distinct graph components already requires $n-1$ of them.
This works for any cyclic rotation and any order of the two swaps
at each packet.

## Arbitrarily many simultaneous cuts

Split the cyclic list into $k$ consecutive segments. Start at a cut
when defining $L_i$. For segment $j$, use the following data.

* $m_j$ is its packet count and $p_j,h_j,b_j$ its track products.
* $r_j,s_j$ count the components of its individual $P,H$ swaps
  respectively. $c_j$ counts its joint components, equivalently
  those of its hypergraph with one edge per packet.
* $t_j=o(p_j,h_j)$. In the whole list use $t=o(p_1,h_1,\ldots,p_k,h_k)$
  and $t_P=o(p_1,\ldots,p_k)$, with $t_H,t_B$ defined in the
  same way on their own products.

Form a graph on the $t$ central orbits and all $\sum_j c_j$ segment
components. For every orbit counted by $t_j$ put one edge from
its central orbit to its segment component. **This graph is a tree.**
In particular
$$
                   \sum_j(t_j-c_j)=t-1.                         \tag{1}
$$
It is connected because names in a common packet are connected
through the corresponding segment vertex and the full packet
hypergraph is connected.

For the proof, the sweep join count gives
$$
 2m_j=2(n-r_j)-|p_j|=2(n-s_j)-|h_j|.
$$
For each of the three tracks,
$$
               \sum_j |p_j|=2(n-t_P)                            \tag{2}
$$
and likewise for the other two. To see this, replace each segment
product by a shortest transposition factorization, which generates
the cycles of that product. This gives the lower bound in (2).
For the reverse inequality note that $m_j-|p_j|/2$ is the cycle
rank of the segment's swap graph. The sum of these ranks is at
least $t_P-1$. With $q_j$ the prefix
product before segment $j$, every difference of vectors
$f\circ q_{j+1}-f\circ q_j$ for $f$ invariant under all $p_j$
is zero. Resolve the same differences at the individual swaps.
Their sum over the swaps of each segment is zero on the names,
so this produces an element of the direct sum of the segment
cycle spaces. Its kernel on $f$ consists of the global constants.
This gives $t_P-1\le\sum_j(m_j-|p_j|/2)$, hence (2).

Let $D_j$ be the span of the segment's binary columns. Write
$V_j$ for the space with zero sums on the cycles of both $p_j,h_j$.
Both lie in the space with zero sums on each individual $P$
component and each individual $H$ component in the segment.
Its dimension is $n-r_j-s_j+c_j$, by bipartite incidence with
one edge per name. Similarly $\dim V_j=n-c(p_j)-c(h_j)+t_j$.
Using the dimension of $D_j$, this gives
$$
 \dim(V_j\cap D_j)\ \ge (|p_j|+|h_j|)/2-m_j+t_j-c_j .
$$
The intersections sum directly by rank. All are contained in
the space with zero sums on each whole-list product orbit on
$P$ and on $H$, of dimension $n-t_P-t_H+t$. Summing the bounds
and using (2) proves $\sum_j(t_j-c_j)\le t-1$, as required.
All these inequalities are equalities. In particular the $V_j$
together span the last zero-sum space.

For two segments both $t_j$ equal $t$, recovering the two-side
identity. For three segments, each track gives a plane triple on
its own orbits by (2). Put
$$
 g_j=(|p_j|+|h_j|+|h_jp_j^{-1}|)/2-n+t_j\ge0.
$$
Then
$$
             \sum_{j=1}^3 g_j=\sum_j t_j-t_P-t_H-t_B .
$$
This holds orbitwise on each central orbit as well, with every
count and degree restricted to that orbit. Indeed $b_j$ preserves
it, since the conjugator there is a prefix of the segment products.
Equality (2) restricts to each central orbit by the orbitwise lower
bound. In particular, when each segment product pair is transitive
on the central orbit, each of the three pairs is plane there.
If all three $t_j=1$ globally, every segment has $m_j=(n-1)/3$
and its incidence graph of names against packets is a tree. Indeed
each is connected, so $4m_j\ge n+m_j-1$, and their counts sum to
$n-1$.

## Costs at a recursive merge

Use a binary tree of consecutive segments, with leaves equal to
the individual packets. Write $E(I)=3m_I+c_I-n$ for the incidence
cycle rank in a segment. At a node $J=L\cup R$, let $S$ be the
names visited on both sides. Then
$$
 E(J)-E(L)-E(R)=n-c_L-c_R+c_J.
$$
This is the cycle rank of the bipartite incidence between the
two lists of components, one edge per common name and isolated
vertices omitted. Equivalently cut into $L,R$ and the complement
of $J$. On each central orbit $X$ let $t_L(X),t_R(X)$ count the
respective product orbits in it. The same increment equals
$$
          \sum_X (|X|-t_L(X)-t_R(X)+1).                         \tag{3}
$$
Here $|X|$ denotes cardinality. In (3) use (1) for the three
segments and $t_J=c_J+c_{\bar J}-1$ for two segments, noting
$t_J=t_{\bar J}$. The empty complement is allowed. Each term
is nonnegative, since $p_L,h_L,p_R,h_R$ generate the central
orbits.

On the $P$ track put $e_P=(|p_L|+|p_R|-|p_J|)/2$. It counts
the nonforest edges in the bipartite incidence of the two cycle
lists $p_L,p_R$ joined at common names. The two products are
plane on their joint orbits by (2) for three segments. The
analogous assertions hold for $H,B$. For $B$ the two lists use
the transported coordinates. At the beginning of $J$ remove
the common conjugator, then the second list is transported by
$p_L$, which preserves the left support. Thus the number of
common slots is the same, when unused positions of the two
segments are suppressed.

Summed over the internal nodes,
$$
       \sum |S|=3n-4,\qquad \sum e_P=\sum e_H=\sum e_B=n-1 .
$$
The first count charges a name with $d$ visits exactly $d-1$
times, and the second telescopes. These counts by themselves
do not decode simultaneous matchings of the three charts.

## Logging the short side of a split

At a sweep step call a packet edge strong if its endpoints are
in the same cycle of the appropriate product **before either swap
of the packet**. Use $P,H$ products for the corresponding edges,
and $p^{-1}h$ for the two opposite edges, where $p,h$ are the
current prefix products. Indeed $p^{-1}h$ is the current $B$
product in coordinates transported back by $p$.

For every strong edge, given one end and these prefix products,
the other end can be specified by a direction and a cyclic
distance to it. Over the entire sweep the total bit cost of
these specifications, for both possible ends, is $O(n)$.
Perform the edge first within its packet. If the split yields
cycles of sizes $a,b$, the shorter distance is $\min(a,b)$.
In the reverse sweep this transposition is a join of distinct
components. Their sizes are at least $a,b$ respectively since
the reverse prefix is the inverse of the corresponding forward
product after the split. For any binary merger tree the sum of
$1+\log\min(a',b')$ over joins of components of sizes $a',b'$
is linear in the leaf count. Charge each term equally to the
smaller side. Its sizes at least double for each successive
charge on a fixed leaf, giving a bounded total per leaf.
Use two sweeps per track to put each possible edge first.
This proves the cost with ordinary self-delimiting distances.

For example, this proves an exponential bound when there is an
order in which successive packets have a name in common and,
at every step after the first, the old names in the packet are
connected by strong edges. Name the initial packet canonically.
Specify the new positions, one common position in the previous
packet and its present role, then a rooted tree of strong edges
among the old positions. These data cost constant bits per step
before adding the distance codes. Follow that tree using the
known prefix products. Give new names consecutive numbers and
update the products. This gives an inverse without absolute name
addresses. In general one still needs a rule supplying seeds for
the different strong components and synchronizing the sweeps.

[Checks of simultaneous cuts, independence and merging](verify_v4_mergers.py).
