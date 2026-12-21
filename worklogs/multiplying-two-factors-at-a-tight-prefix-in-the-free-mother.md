# Multiplying two passing systems at an intermediate pair

Use the free mother $F_3$ with its six return words.
Write $\mathcal P(P,Q,W)$ for the group on one letter per site
with positive relations around every cycle of $P,Q,W$. A plane
pair has $c(P)+c(Q)+c(P^{-1}Q)=n+2o(P,Q)$ on $n$ sites, with
$c$ counting cycles. Write $|W|=n-c(W)$.

Take a connected plane pair $U,V$ and compose rightmost first.
For $W\in\{\alpha,\beta\}$ assume that the opposite pair
$U^{-1}W,V^{-1}W$ is connected plane and that
$\mathcal P(U,V,W)=1$. The pairs $U,W$ and $V,W$ can be
disconnected. Write $o$ for joint orbit counts.

For $P=U$ and $P=V$ impose separately
$$
        o(P,\alpha,\beta)=1,\qquad
        o(P,\alpha)+o(P,\beta)=c(P)+1.                          \tag{1}
$$
Equivalently the bipartite graph on the two partitions of the
$P$ cycles, with one edge per such cycle, is a tree. Then
$$
                  (\alpha,U,V,\beta)
$$
is a contracted passing table. Renaming it to
$(I,A,B,C)=(I,U\alpha^{-1},V\alpha^{-1},\beta\alpha^{-1})$
gives a tight prefix $\alpha$ of $C^{-1}$. Conversely every
contracted passing table with a tight prefix has this form.

In particular with $U,V$ and both component partitions on their
cycles on each side fixed, **every choice of passing first factor
can be used with every choice of passing second factor** whenever
the two trees hold. The assertions concern the full group.

## Forest and both mixed pairs

For each $W$ the plane and incidence-rank calculation of
[the tight-cut count](pricing-both-halves-of-a-tight-cut-in-the-free-mother.md#why-each-factor-gives-smaller-contracted-passes)
shows that $P,W$ is plane by components for both $P$ and
$$
                 |W|=r_U(W)+r_V(W),\qquad
                  r_P(W)=c(P)-o(P,W).
$$
The permutation $W$ need not move all the sites.

Take a spanning tree of each cycle of $W$ on its sites. The
difference vectors of these edges over the binary field are a
basis for vectors summing to zero round $W$ cycles. Summing
coordinates on $U$ and $V$ cycles together is injective on this
space by the positive rank test. Its projection on $P$ cycle
coordinates is the space of vectors summing to zero on each
$P,W$ part. This follows by projecting the same edge differences,
which give a connected graph on the vertices in each part.

By (1) the two projected spaces for $\alpha,\beta$ on the
$P$ coordinates have trivial intersection. A vector in the
intersection would give a circulation on the displayed tree.
Thus the $\alpha$ and $\beta$ sets of edge differences together
are independent on sites. Their union is a forest. In particular
$$
 |\alpha^{-1}\beta|=|\alpha|+|\beta|=c(U)+c(V)-2 .
$$
For the transitivity of the three arrows $P,\alpha,\beta$ in
the two-shore table, one must check the graph without the identity
arrows. The $\alpha,\beta$ subgraph has the same components as
if those identity arrows were present, since
$c(\alpha^{-1}\beta)=n-|\alpha|-|\beta|$ equals the number of
forest components on sites. This proves transitivity by (1).
The cycle sum of the three differences is
$$
 \begin{aligned}
 c(P^{-1}\alpha)+c(P^{-1}\beta)+c(\alpha^{-1}\beta)
 &=2c(P)+n-2r_P(\alpha)-2r_P(\beta)\\
 &=n+2 .
 \end{aligned}
$$
These two connected plane triples and the two given ones
give all four tests.

## Recovering the identity arrows

Put transports in an arbitrary group on the arrows
$\alpha,U,V,\beta$ and assume all bicoloured returns pure.
Inside the triple $U,\alpha,\beta$ every arrow is a difference
of potentials, by the connected plane test. The same holds
inside $V,\alpha,\beta$. Add the identity arrow at every
site with transport read along an $\alpha,\beta$ path between its
two ends. Such a path exists by the forest calculation. The
two potential systems both give precisely that same transport
and all new returns are pure.

Each of the two assumed passing subsystems gives a single
potential system on its own arrows and the new identity.
They agree after one common change of base, because the
intersection $I,U,V$ is connected. Thus all original transports
are differences of potentials. Taking the coefficient group to
be the return quotient itself shows that this group is trivial.

Conversely, start from a pass and a tight prefix $\alpha$ of
$C^{-1}$. Set $\beta=C\alpha$, $U=A\alpha$, $V=B\alpha$.
The first [tight factor](pricing-both-halves-of-a-tight-cut-in-the-free-mother.md)
has arrows $I,A,B,\alpha^{-1}$, which on changing names by right
multiplication by $\alpha$ are $\alpha,U,V,I$. The second has
$I,U,V,\beta$. Thus each has the asserted two plane tests
and group. The mixed triples $P,\alpha,\beta$ are connected plane
in the original table. The first equality of (1) follows by
adding identity arrows, and the same cycle sum calculation using
length additivity gives the second.

## Relative counts in one fixed chart

Choose the two tree-compatible systems of partitions on the cycles
of $U,V$. Let there be $a,b$ choices of the first and second
permutations respectively. The resulting $ab$ products give at
least $ab/(n4^n)$ distinct simultaneous classes. Indeed in any
fixed representative of an output one can select the prefix in
at most $4^n$ ways, since each cycle contributes a noncrossing
partition. This determines its intermediate pair. Its identification
with the fixed $U,V$ costs at most $n$ choices by transitivity.


## The cost of allowing arbitrary partitions

For a fixed $U,V$ take any finite lists of passing first and second
factors as above. Put a zero-one matrix $K$ on the two lists, with
one indicating the two tests (1). Let $d_\alpha$ be the number of
compatible second factors for $\alpha$, and $e_\beta$ the analogous
column count. Then
$$
 \#\{(\alpha,\beta):K_{\alpha\beta}=1\}
 \le 4^{c(U)+c(V)-2}
        \max_{K_{\alpha\beta}=1} d_\alpha e_\beta .              \tag{2}
$$
Use zero on an empty support. Thus one can estimate the total
number of compatible products at this chart by separate fibre
counts at **one compatible pair**, up to exponential cost.
The right-hand side is an upper bound. The neighbours of the
two endpoints need not be pairwise compatible with one another.

To prove this, for $P=U,V$ write $s=c(P)-1$. Number its cycle
vertices and fix a root. On each part of the partition induced
by $W$ choose any spanning tree. Form the oriented incidence
matrix $B_P(W)$ of all these trees with the root row deleted,
using one column per edge. Its size is $s$ by $r_P(W)$.
The two partitions satisfy (1) at $P$ precisely when their
two matrices concatenate to a square matrix of nonzero determinant.
Indeed the two forests then give a connected graph with $s$
edges on the $s+1$ vertices. Every such determinant is $1$ or
$-1$ by deleting leaves.

For $r_P(\alpha)=r$, $r_P(\beta)=s-r$, the desired indicator
is the square of this determinant. Its row expansion along the
first $r$ columns is a sum of $\binom sr$ products of a function
of $\alpha$ and a function of $\beta$. Squaring over the reals
gives at most $\binom sr^2$ products. Impose the two column
counts by indicators in the separate factors. Summing over $r$
and multiplying the two tests gives
$$
 \operatorname{rank}_{\mathbb R}K\le
 \prod_{P=U,V}\sum_{r=0}^{c(P)-1}
                     \binom{c(P)-1}{r}^{\!2}
 \le 4^{c(U)+c(V)-2}.
$$
Finally $K K^t$ is positive semidefinite with row sum
$\sum_{\beta:K_{\alpha\beta}=1} e_\beta$ at $\alpha$, at most
the maximum in (2). Every eigenvalue is at most this maximum,
by the largest coordinate of an eigenvector. Its trace is the
number of ones, which proves (2).

[Checks](verify_reversing_tight_prefix.py) compare the partition
tests to the contracted plane and $S_3$ word tests on compatible
and incompatible products through four sites. They include
products with overlapping moving sets.

The [signed determinant bound](cross-pairing-the-factors-at-a-tight-prefix.md) gives a lower estimate from even one list of prescribed compatible pairs, after removing all unused sites.
