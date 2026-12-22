# Counting a matching from groups of links of a plane graph

Use the [six returns of the free mother](a-common-kernel-of-four-cycle-lists-in-the-free-mother.md)
$F_3$ with arrows $I,U,V,W$ on $2m$ sites, $I$ the identity,
with rightmost-first composition. Fix the connected plane pair
$U,V$ and suppose their cycles meet at most once per pair.
Count contracted passing partners $W$ that are perfect matchings.
The proof uses only the four connected plane tests and full
binary rank. It does not require a bound on any vertex degree of
the original pair.

**Bound.** The natural logarithm of one plus this count is at most
$$
                \frac{9}{19}m\log m+O(m\log\log(3m)).           \tag{1}
$$
It also bounds the simultaneous classes when $U,V$ vary.
The [double-merge bound](sorting-double-merges-in-the-free-mother.md)
by itself gives $m/2$ in this chart, since a double merge has to
be matched by a double split. The new estimate comes from reading
the same action on a pair of four-regular graphs.

## Two graphs and a matrix

Put $E=U^{-1}V$, $X=U^{-1}W$, $Y=V^{-1}W$.
Then $E=XY^{-1}$ and $c(E)=c(W)=m$. A fixed site of $E$ would
give $Ui=Vi$. Unless this common image is $i$ the two cycles
would have two common sites. If it is $i$, joint transitivity
fails. Thus $E$ is also a perfect matching.

On the $m$ vertices $[i]=\{i,Ei\}$ make two graphs $G,H$ with
links indexed by the sites. For each link use the following ends.
$$
 \begin{array}{c|cc}
        &\text{first}&\text{second}\\ \hline
 G&i\mapsto[i]&[U^{-1}i]=[V^{-1}i]\\
 H&i\mapsto[i]&[Xi]=[Yi]
 \end{array}
$$
Both graphs are four-regular. The first is the medial graph of
the connected plane map with vertex order $U$ and edge matching
$E$. Its face count is $c(UE)=c(V)$ by the two involutions and
cycle sums. In detail the vertex plus face count is $m+2$,
and joining consecutive edge names in each vertex order gives
the displayed links. The same description works at the second
graph with vertex order $X^{-1}$.

Every nontrivial cut of $G$ has at least four links. The number
of changes around the $U$ cycles is even, and the $V$ cycles give
the very same changes indexed by the second entry of the chart.
If only two links changed, their indices would lie in one $U$
cycle and one $V$ cycle, contrary to simplicity. Connectedness
rules out zero. Thus a proper nonempty vertex set of size $a$
has at most $2a-2$ internal links. Any set of $e$ links has
binary graphic rank at least $e/2-1$, by summing over its nonempty
components. The loss of one occurs only for a connected spanning
set.

For $W$ pairing $i,j$, the two $G$ links have ends $[i],[Xj]$
and $[j],[Xi]$. The two $H$ links instead have ends $[i],[Xi]$
and $[j],[Xj]$. In particular the sum of the two binary
incidence columns in either graph is the same vector. These
$m$ vectors have rank $m-1$. Indeed a function $f$ on the common
vertices annihilating them has differences $f([Xi])-f([i])$
equal within each $W$ pair. They sum to zero on $X,Y,W$
cycles. The positive rank test on the opposite list $X,Y,W$ makes them
all zero, and
transitivity makes $f$ constant. Consequently any $d$ of these
vectors have rank at least $d-1$.

The decoder may use the opposite pair $X,Y$ up to naming at
exponential cost, by the plane map count. This gives the graph
$H$ with its own copy of the $E$ pairs. Recovering the vertex
bijection $\phi:G\to H$ suffices with one extra bit per vertex to
lift it to sites. Indeed the named $X$ then gives $W=UX$.

## Cutting and two codes

Partition the vertices of $G$ into blocks of size at most $k$,
cutting $s=O(m/\sqrt{k})$ links. Use the
[plane separator recursion](weighted-cycle-ranks-at-separators-of-the-plane-schreier-graph.md)
on the underlying simple graph and include the incident links of
the separator vertices. For example at size $b>k$ keep each
separator vertex as a singleton block and recurse on components
of size at most $2b/3$. The $O(\sqrt b)$ links charged there
cost $O(1/\sqrt b)$ per current vertex, summing to $O(1/\sqrt k)$
along its ancestry. One can fix the partition from $G$ alone.

Mark exceptional $W$ pairs containing at least one cut link.
There are at most $s$ of them. Among the others let $\ell$ be
the number for which both links lie inside the same block, called
local pairs. Each remaining pair joins two distinct blocks. Let
$p$ count the different unordered pairs of blocks so used,
and $p_j$ the number with exactly $j$ such pairs of links.

One code costs
$$
                   p\log m+O(s\log m+m\log(2k)).                \tag{2}
$$
Disclose all exceptional pairs, and the local pairs by local link
numbers. In each block group the remaining links according to
their partner blocks, marking the earlier of the two copies of
each group in a fixed block order. This costs $O(m\log(2k))$.
Pair the two lists of groups in $p!$ ways, and specify the matched
links locally. This recovers $W$.

For the other code fix an ordering of the blocks. Inside each
block $i$ make a graph $L_i$ using the two **$H$** links of each
local pair, drawn on its $G$ vertex names. These ends are known
from the disclosed local pairs. Add the **$G$** links in $i$ whose
partner is internal to a strictly earlier block, marking these
links by a bitmap. Write $b$ for the total number of connected
components of these graphs, counting isolated vertices. The
second code costs
$$
                 b\log m+O(s\log m+m\log(2k)),                 \tag{3}
$$
provided the block order is fixed from the parameters and
the family being counted, or supplied at the same overhead.

Process blocks in order. Specify the image under $\phi$ of one
vertex per component and propagate along a spanning tree.
A local $H$ link goes to a known neighbour up to a port number.
On an added $G$ link from $[i]$ to $[Xj]$ with $j=Wi$ in an
earlier block, follow one $H$ link from the known image of $[i]$
to the image of $[Xi]$. This is a vertex of the earlier block,
whose inverse image is known. There follow its $G$ link to
$[j]$ and then follow an $H$ link from the previously known
image of $[j]$ to that of $[Xj]$. Each step has bounded choices.
The walk also works backwards. This proves (3).
To transmit an arbitrary order at low cost, choose a list of
$m^3$ orders in advance such that for every input at least one
order achieves $b\le\mathbb E b+1$ under uniform random order.
A random order succeeds with probability at least $1/(m+1)$ by
Markov's inequality since $b\le m$. Independent orders and
a union bound over at most $(2m)!$ choices of $W$ suffice for
all large $m$. No computation time estimate is needed.

## The gain from a random order

Write $F_i$ for all $G$ links in block $i$ paired across blocks.
Label each by the other block. For a set of labels $S$ let $F_i(S)$
denote the links with labels in $S$. Let $r$ denote graphic rank.
Write
$$
 \lambda_i(S)=r(F_i(S))+r(F_i(S^c))-r(F_i).
$$
Let $a=\sum_i r(L_i)$ where $L_i$ here denotes just the local
$H$ links before adding the earlier links. The common matrix
gives $a\ge\ell-1$ and
$$
             \sum_i r(L_i\cup F_i)\ge m-1-s .
$$
In a uniform random order let $S_i$ be the earlier labels.
The two choices $S_i,S_i^c$ have the same law.
The intersection dimension of the two spans of $F_i(S_i)$ and
$F_i(S_i^c)$ is $\lambda_i(S_i)$. After adjoining the span of
$L_i$ to each, it is still at least this value and at least
$r(L_i)$. Taking the dimension sum gives
$$
        \mathbb E b \le m/2-
          \tfrac12\max\{a,\ \textstyle\sum_i\mathbb E\lambda_i(S_i)\}
                                      +O(s+1).                 \tag{4}
$$
In particular any positive density of local pairs already gives
a saving.


## Projecting cycles onto the earlier blocks

For each $F_i$ write
$$
     D_i=\sum_l r(F_i(\{l\}))-r(F_i),\qquad D=\sum_i D_i.
$$
The sum on $l$ runs over its labels. Then
$$
                  \mathbb E\lambda_i(S_i)\ \ge\ D_i/5 .         \tag{5}
$$

To prove this, take any binary cycle of $F_i$. At each vertex
record the parity of its incident cycle links separately for
each label. This linear map has kernel the direct sum of the
cycle spaces of the separate labels. Its image therefore has
dimension $D_i$. Given $S_i$, sum the parities at each
vertex on the labels in $S_i$. The resulting map on cycles has
kernel the direct sum of the cycle spaces on $S_i$ and $S_i^c$.
Thus the second image has dimension exactly $\lambda_i(S_i)$.

Order the vertices arbitrarily. At each vertex look at the
possible first image values there, subject to vanishing at all
earlier vertices. Their dimension $d$ sums to $D_i$ over the
list. They form an even-parity subspace on at most four labels,
which can be padded to four coordinates by dummy labels.
If some of these values project to $1$, the second image
has a vector with first nonzero bit there. These bits contribute
independently to its rank by their distinct first coordinates.

The number of earlier labels among the four is uniform on
$\{0,1,2,3,4\}$, with a uniform subset at each cardinality.
This also holds for the dummy labels by inserting them into
the random order. For $d=1$ the unique nonzero value has
weight two or four, giving probability $1/3$ or $2/5$ of a
nonzero projection. For $d=2$ the orthogonal complement is
spanned by the all-ones vector and a vector of weight one or
two. The probability of lying in this complement is at most
$2/5+2/20=1/2$. For $d=3$ only the empty or the full subset
gives a zero projection. In every case the probability of a
nonzero projection is at least $d/5$. Summing proves (5).

## Balancing

For any two blocks joined by $j$ pairs, the ranks of their two
sets of $j$ links add to at least $2\lceil j/2\rceil$ by the cut
estimate, since each set is on a proper subset of vertices.
For $j=2$ their ranks add to at least three unless both sets
are parallel pairs. Such an exception gives two identical
columns of the common matrix, so there is at most one exception.
Hence
$$
 D\ \ge\ m-s-\ell+p_1+p_2+p_3-1-\sum_i r(F_i)
    \ \ge\ p_1+p_2+p_3-\ell-O(s+1).
$$
Since $m-\ell\ge4p-3p_1-2p_2-p_3$, this yields
$3D\ge4p-m-2\ell-O(s+1)$. Equations (4) and (5) bound the
address count in (3) by
$$
 \frac m2-\max\left\{\frac\ell2,\frac{4p-m-2\ell}{30}\right\}
      +O(s+1)
 \ \le\ \frac m2-\frac{4p-m}{34}+O(s+1).
$$
Take the smaller of this value and $p$ from (2).
They meet at $p=9m/19$. Taking
$k=\lceil\log^2(3m)\rceil$ proves (1).

[Checks](verify_registration_blocks.py) verify incidence rank,
earlier-block reconstruction and the projected cycle estimates.
