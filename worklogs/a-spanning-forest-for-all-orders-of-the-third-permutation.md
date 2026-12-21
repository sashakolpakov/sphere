# A forest with distinct deleted colours for simultaneous cycle orders

Use the [triangle presentation](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md)
for three permutations $A,B,C$ on $n$ names, composing rightmost
first. Assume joint transitivity, planarity by components of
the two pairs $A,C$ and $B,C$ in the difference convention, and
zero first homology of the triangle presentation over $\mathbb F_2$.

**Fix $A,B$ and the partition into $C$-cycles. If $A,B$ are
transitive together, there are at most $16^n$ named choices of
all the cyclic orders of $C$ together.** More generally one may
fix any list of $C$ arrows with the property that their
undirected edges connect the $\langle A,B\rangle$-orbits. The
same bound holds at every such list. In particular this covers
a [connected exterior](simultaneous-cycle-orders-on-a-fixed-sphere-partition.md)
of any set of moving cycles, even if the retained pair alone is
disconnected. No enumeration of orderings on short cycles is
required.

## A rank identity on the face cycles

Put $X=A^{-1}C$, $Y=B^{-1}C$. Let $\partial_D$ be the array
with one row per $D$-cycle, the indicator of its slots. Let $b$
count $\langle A,B\rangle$-orbits, and $u,v$ the analogous
counts for $A,C$ and $B,C$.

We claim
$$
 \ker\begin{pmatrix}\partial_X\\ \partial_Y\\ \partial_C\end{pmatrix}
   = \{\, (f(i)-f(Ci))_i : f \text{ constant on the }
                          \langle A,B\rangle\text{-orbits} \,\}.       \tag{1}
$$
In fact each vector on the right has zero sum around $C$ and around
$X,Y$, since $f(Xi)=f(Ci)=f(Yi)$. Its space has dimension $b-1$
by joint transitivity.

Write $W=\ker\partial_C$ and $P=W\cap\ker\partial_A$,
$Q=W\cap\ker\partial_B$. The incidence ranks of the two
bipartite graphs give
$$
     \dim P=n-c(A)-c(C)+u,\qquad
     \dim Q=n-c(B)-c(C)+v.
$$
The triangle presentation has $b+u+v$ vertices, $c(A)+c(B)+c(C)$
edges, and one triangle per site. Its triangle boundary matrix
stacks $\partial_A,\partial_B,\partial_C$ over $\mathbb F_2$.
Zero first homology therefore gives
$$
    \dim(P\cap Q)=n-c(A)-c(B)-c(C)+b+u+v-1.
$$
Consequently $\dim(P+Q)=n-c(C)-b+1$.

Apply the linear map $\Delta g(i)=g(i)-g(C^{-1}i)$.
It carries the $X$-constant functions onto $P$: for such a function
$g(C^{-1}i)=g(A^{-1}i)$, so the image lies in $P$, and its dimension
is $c(X)-u=\dim P$ by the plane equality. Likewise it carries
the $Y$-constant functions onto $Q$. Its kernel consists of all
$C$-constant functions. Hence the row rank on the left of (1) is
$c(C)+\dim(P+Q)=n-b+1$. This proves (1).

## The recorded arrows

Form a bipartite graph on cycles of $X$ and $Y$ with one edge
per name. Its incidence matrix stacks $\partial_X,\partial_Y$.
Extend any basis of these rows to a basis of all $n$ coordinates
using rows of $\partial_C$ and unit vectors at tails of fixed
arrows. This is possible by (1) and the prescribed connectivity.

Expand the determinant along the added rows. Some nonzero term
selects a set $L$ of names for these rows and a complementary
nonsingular incidence minor. Consequently

* the edges outside $L$ form a spanning forest of the whole graph,
* every member of $L$ is either a prescribed arrow tail or is
  selected from its own distinct $C$-cycle.

Indeed the nonzero minor on added rows admits a transversal,
and each cycle row occurs only once. In particular no $X$-cycle
lies entirely in $L$.

Record $L$ by a bitmap, followed for each $i\in L$ not already
prescribed by the rank of $Ci$ inside its known part. These ranks
use at most $\prod_{D\text{ part}}|D|\le2^n$ possibilities.
They determine $Xi=A^{-1}Ci$ for every $i\in L$.

## Recovery

Suppress all names of $L$ in the cycles of $X$, leaving each of
them fixed, and call the result $X'$. The permutation
$F=X'X^{-1}$ is known. For each maximal run $i_1,\dots,i_s$
of suppressed names followed by $j$ outside $L$, it sends $j$
to $i_s$, each $i_{q+1}$ to $i_q$, and $i_1$ to $j$.
All other names are fixed. These runs are known from the recorded
images alone.

The incidence graph of $X',Y$ is a forest: the suppressed edges
were added back as pendants at the $Y$ vertices. Thus $X'$ is a
prefix in transposition length of the known permutation
$$
                       X'Y^{-1}=F A^{-1}B .
$$
Indeed factor each $X'$-cycle into transpositions of a tree on
its incident $Y$ vertices, contracting the $X'$ vertex in the
incidence forest. Together these form a forest on the $Y$ vertices,
so every step joins two different current cycles starting from
$Y^{-1}$. This proves length additivity.

There are at most $4^n$ prefixes by the noncrossing partition
bound applied to each cycle. Knowing $X'$ gives $X=F^{-1}X'$
and $C=AX$. The three records together prove $16^n$.

With no fixed arrows, first supply $b-1$ arrows joining the
$\langle A,B\rangle$-orbits by a tree. Choosing their tails costs
at most $2^n$, and their heads at most $n^{b-1}$. In particular
the named count remains exponential for $b=O(n/\log(2n))$.

[Checks of the exact kernel, complementary forest and decoding](verify_simultaneous_forest.py).

## Varying the partition

For the [natural symmetric sum](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md)
with a transitive retained pair, the theorem bounds every summand.
One can replace the sum by the number of its **nonempty** partitions
at a loss of a factor at most $16^n$. In the other direction each
nonempty partition contributes at least one before dividing by
the common centralizer. For a pair generating $S_n$ with $n\ge3$
there is no divisor. By the
[full symmetric reduction](symmetric-generating-retained-pairs-with-sublinear-overhead.md),
a uniform exponential bound on this number of partitions is equivalent
to an exponential bound for the entire sphere inventory.

Fix a partition into sets $D$. Require the cycles of $C$ to
refine it with at most $k_D$ cycles in each $D$. The count at
transitive $A,B$ is at most
$$
                       8^n\prod_D |D|^{k_D}.
$$
Indeed the same determinant choice records at most $k_D$ arrows in
$D$, each with head in $D$. The decoder uses only these arrows and
the prefix. The argument works with different lists per tail.
In that case use the maximum, over possible cycle partitions, of
the product over cycles of the maximum head-list size on each cycle.

## Charging only independent cycles of expensive edges

Fix arbitrary probability distributions $q_i$ on possible heads
with $q_i(Ci)>0$ on the family. Put $w_i=-\log_2 q_i(Ci)$.
Let $H_s(C)$ be the graph on $X,Y$ cycles retaining only edges
$i$ for which $w_i\ge s$. Write $\beta$ for the number of edges
minus vertices plus components. Then for a uniform random $C$ in
a nonempty family $\mathcal F$ with fixed $A,B$,
$$
     \log_2|\mathcal F|\le 3n+
       \mathbb E\int_0^\infty \beta(H_s(C))\,ds .                  \tag{2}
$$
For this inequality there are no rank or planarity hypotheses.
Pick the spanning forest greedily in decreasing order of weight.
At every threshold its edges there form a spanning forest there,
so the number of deleted edges above the threshold is exactly
$\beta(H_s(C))$. Integrating gives the total cost of those
deletions. Choose the deletion mask uniformly, sample its heads
independently using $q_i$, and sample an index in a list of
$4^n$ prefixes, allowing invalid outcomes. The probabilities of
the prescribed records sum to at most one by decoding. Taking
the geometric mean gives (2).

For example if each tail has a known list of at most $k$ heads
and the graph on the exceptions has cycle rank at most $r$, there
are at most $16^n k^n n^r$ choices for $k\ge1$. Use a half mixture
of a uniform choice from the list and a uniform choice of any head
(using only the latter for empty lists). The threshold graph above
$\log_2(2k)$ has rank of its cycle space at most $r$, and it is
empty above $\log_2(2n)$. This allows linearly many exceptional
images even for $r=0$.
