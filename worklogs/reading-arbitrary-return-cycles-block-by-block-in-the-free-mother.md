# Reading arbitrary return cycles block by block in the free mother

In the [six-return action](a-common-kernel-of-four-cycle-lists-in-the-free-mother.md)
of $F_3$ use arrows $I,U,V,W$ on $n$ names, with $I$ the identity
and rightmost-first products. Consider contracted passes. We use
only the four connected plane triples of arrows and full binary
return rank. In particular the result also applies to this relaxation
of normal generation.

Put
$$
 E=U^{-1}V,\qquad X=U^{-1}W,\qquad Y=V^{-1}W,\qquad q=c(E)=c(W).
$$
Here $c$ includes singletons. The identities used below are
$E=XY^{-1}$, $c(U)+c(V)+q=n+2$ and full rank of the cycle
indicator rows of $X,Y,W$. The last test is the positive rank
test with $W$ as base arrow, inverting the permutations.
For $P$ a permutation put
$$
                 w(P)=\sum_{C\text{ cycle of }P}\frac1{|C|}.
$$

**Theorem.** For fixed $U,V$ and prescribed cycle lengths of $W$,
the log of one plus the number of named extensions is at most
$$
       \big(q-\max\{w(W),w(E)\}\big)\log n+O(n\log\log(3n)).       \tag{1}
$$
The estimate also holds on simultaneous classes allowing $U,V$
to vary with the indicated cycle data. For the entire contracted
count $T_n$ modulo simultaneous renaming,
$$
          \log(1+T_n)\le \frac{2n}{9}\log n+O(n\log\log(3n)).     \tag{2}
$$
There is no simplicity, degree or matching hypothesis. The units
of (2) are names of the free subgroup. The reduction from the
unmarked sphere problem changes that degree.

## A column for each return

Take one vertex per $E$ cycle, denoted $[i]$ at site $i$. Use
directed links
$$
   G_i:[i]\longrightarrow[U^{-1}i],\qquad
   H_i:[i]\longrightarrow[Xi] .
$$
For a $W$ cycle $C$ the sum of the binary incidence columns of
its $G$ links equals the corresponding sum of its $H$ links,
because $Xi=U^{-1}Wi$. Denote the sum by $z_C$. The $q$ columns
$z_C$ have rank $q-1$. Indeed a function $f$ orthogonal to them
gives $d_i=f([Xi])+f([i])$ with sum zero on every $W$ cycle.
Since $[Xi]=[Yi]$, the $X,Y$ cycle sums vanish too. Full rank
gives $d=0$ and transitivity gives constant $f$.

We can supply $X,Y$ up to simultaneous naming at cost $O(n)$
bits by the connected plane pair count. On this separate copy
we know $XY^{-1}$, also denoted $\widehat E$. It remains to
transmit the identification $\phi$ taking each site to the
opposite copy, intertwining $E,\widehat E$. It then recovers
$W=U\phi^{-1}\widehat X\phi$. Knowing $\phi$ on one site gives
it on the entire $E$ cycle by following $E$ arrows. The possible
phases of each such cycle will therefore never need separate
factorial counts.

## Partitioning the sites

Put $k=\lceil\log^2(3n)\rceil$. Partition the **sites** into
blocks of at most $k$ sites, cutting $s=O(n/\sqrt k)$ links of
the two permutations $U,E$ together. Their undirected graph
has degree at most four and is plane. Indeed take the incidence
rotation with orders $U,E$ and an edge per site, whose product
cycles are those of $V$. Joining consecutive edges about each
vertex gives the stated graph on the sites. Use the
[separator recursion](weighted-cycle-ranks-at-separators-of-the-plane-schreier-graph.md)
as in the [matching case](counting-matched-links-in-blocks-of-the-free-mother.md#cutting-and-two-codes).
The partition can be fixed from the known data.

There are at most $s+1$ blocks by connectivity. Transmit an
order of the blocks with $O((s+1)\log(2n))$ bits. Also give
one $\phi$ image per $E$ cycle meeting several blocks at the
same cost. Such cycles each have a cut link. Disregard the
at most $s$ cycles $C$ of $W$ having some $i\in C$ with $i$
and $U^{-1}i$ in different blocks. No images of whole disregarded
cycles need be supplied.

For each remaining $C$ let $C_j$ be its set of sites in block $j$,
let $r_C$ count the nonempty sets, and write $z_{C,j}$ for the
sum of the $G$ columns at $C_j$. Thus $z_C=\sum_j z_{C,j}$.
Choose a set of at least $q-1-s$ independent $z_C$ from the
remaining columns. There exists one choice of $j(C)$ per chosen
column such that all the $z_{C,j(C)}$ are independent. Expand
a nonzero square minor by multilinearity in its columns.

Pick the block order uniformly for the argument. Each $j(C)$ is
the last block of its cycle with probability $1/r_C$. So some
order has a set of at least
$$
                 \sum_{C\text{ chosen}}1/r_C
                      \ \ge\ w(W)-s-1                           \tag{3}
$$
independent partial columns in their last blocks. No independence
between the events was assumed. The choices of the nonzero minor
and of $j(C)$ are only witnesses and need no transmission.

## Recovering an entire cycle segment

For each remaining $C$, take just its last block $j$. In this
block record the sites of $C_j$ with the first return $\pi$ of
$W$ on those sites and the positive lengths $l_i$ of the returns.
This costs $O(n\log(2k))$ bits for all cycles, by a bitmap and
local indices plus lengths in unary. The sum of the lengths is
at most $n$.

Use the links
$$
                   [i]\longrightarrow [U^{-1}\pi i]
                            \qquad(i\in C_j).                   \tag{4}
$$
Their incidence columns sum to $z_{C,j}$ since $\pi$ permutes
$C_j$. Their endpoints belong to the current block, allowing
already known split $E$ cycles. Knowing the identification at
either end of (4) determines it at the other end, once all earlier
blocks have been read.

Indeed, starting with $\phi i$, apply $\widehat X$ to obtain
$\phi(U^{-1}Wi)$. If $l_i>1$, the site $Wi$ and its predecessor
under $U$ lie in an earlier block. Thus one can apply the known
partial $\phi^{-1}$, take a step by $U$, and apply the known
partial $\phi$ to continue. After $l_i$ applications of $\widehat X$
one has exactly $\phi(U^{-1}\pi i)$. All intermediate steps are
invertible on already identified sites, so this procedure works
backwards too. This is why multiple visits to the current block
do not require addresses in the other blocks.

In each block take the connected components of (4), including
isolated vertices among its $E$ cycles. Where a component has
no previously supplied image, give one image for a deterministic
site of that component. This identifies the entire component by
the preceding rule. Let $R$ be the binary rank of all the columns
of (4) on the original $q$ vertices. The number of images needed
in this step is at most $q-R$. Indeed the graph of all the links
has $q-R$ components. Distinct blocks can meet only at vertices
whose images were supplied at the start. Every component disjoint
from those vertices is read in a single block.

By (3), $R\ge w(W)-s-1$ for a suitable order. This gives
$(q-w(W))\log n+O(n\log\log(3n))$ for the log count. The costs
of the initial images, ordering and lost columns are $O(n)$.

## Changing the origin of the four arrows

Every fixed plane pair $U,V$ has at most $n$ symmetries since
one site image determines the rest. There are at most exponentially
many simultaneous pair classes by the ordered spanning tree and
noncrossing pairing code. We can therefore count simultaneous
classes or named extensions of a given pair at the stated precision.

Taking $U$ as origin gives the four arrows
$I,U^{-1},U^{-1}W,U^{-1}V$ and interchanges the roles of $E,W$.
Rebasing and permuting the arrows preserve the tests. Applying the
estimate again proves (1). Finally choose the opposite pair with
smallest common cycle count $q$ among the three possibilities.
Their counts sum to $n+2$, so $q\le(n+2)/3$. Cauchy's inequality
gives $w(W)\ge q^2/n$, whence
$$
                   q-w(W)\le q-q^2/n\le 2n/9+O(1).
$$
There are at most exponentially many length inventories. This
proves (2). More precisely, before the site cuts one can use
$$
               w(W)-q^2/n
                  =\sum_C\frac{(1-|C|q/n)^2}{|C|}.
$$
Thus to approach the coefficient $2/9$ asymptotically all three
counts must be $n/3+o(n)$, and in each of the six return lists all
but $o(n)$ sites must be in triples. Indeed the other lengths
contribute at least a fixed positive multiple of their number
of sites when $q/n$ tends to $1/3$.

[Checks of partial sums, rank, rebasing and recovery in both directions](verify_blocks_arbitrary_returns.py).
