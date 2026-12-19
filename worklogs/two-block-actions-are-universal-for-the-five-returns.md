# Two-block actions are universal for the five returns

In the [free mother](five-returns-for-directed-walks-in-the-free-mother.md)
$\Phi=F(x,y,t)$ fill all first returns of
$$
                    x,\ y,\ t,\ xy^{-1},\ xty^{-1}t^{-1}.
$$
Write $I_{2m}$ for the number of passing index-$2m$ subgroup conjugacy
classes admitting the following block system. Both $x$ and $y$ exchange
the two blocks, $y$ is an involution and $t$ preserves the blocks.
The blocks have size $m$. Then
$$
               S_N\le I_{24N},\qquad I_{2m}\le96 S_{8m}.           \tag{1}
$$
For the first inequality we can even require that $t$ fixes one block
pointwise and is a perfect matching on the other. In that case
$x,y$ can be fixed in advance, with $x$ of order four. The general
case, moving both blocks, has a precise decomposition over a tree.

## Two independent actions of the last generator

Identify the blocks by $y$. Call them 0 and 1. Write $E,F$ for
the transports of $x$ from 0 to 1 and 1 to 0. Let $T,U$ be the
permutations of $t$ on 0 and 1. Products of permutations act rightmost
first. Set
$$
 H=T^{-1}U,\qquad A=(FE)^{-1},\qquad B=E^{-1},\qquad D=B H^{-1}.
$$
Regard $A,B,D$ as the last three matchings of a table $1,A,B,D$.
Make a bipartite graph $\mathcal I$ with

* one vertex per orbit of $A,B,D$,
* one vertex per orbit of $T,U$,
* one edge per $H$-cycle joining the two orbits containing it.

**Exact test.** The action is transitive and passes if and only if

1. $\mathcal I$ is a tree,
2. every table orbit passes the six-return test, and
3. $T,U$ are planar on each joint orbit of size $s$, meaning the
   restricted counts satisfy $c(T)+c(U)+c(H)=s+2$.

In particular over a **connected** table that passes, the exact
number of passing lifts with these named blocks and the same
$A,B,D$ is
$$
                    \prod_{O\text{ cycle of }D^{-1}B}
                         \operatorname{Cat}(|O|).                  \tag{2}
$$
These are ordinary Catalan numbers. For disconnected tables the tree
can join several table components in a single orbit of $T,U$.

## Proof by first returns

Collapse $y$ after its two-step returns identify opposite arrows.
Write $e,f,\tau,u$ for the moves with transports $E,F,T,U$. Words
now denote paths, read from left to right. The remaining first
returns are
$$
              ef,\quad e,\quad f,\quad
              e u\tau^{-1},\quad f\tau u^{-1},\quad \tau,\quad u .
$$
For $x$ start in block 0 and for $xy^{-1},xty^{-1}t^{-1}$ take
both starting blocks. Change the fourth generator to $h=u\tau^{-1}$,
acting by $H$. This replaces every $u$ arrow by an $h$ arrow followed
by a $\tau$ arrow, a reversible substitution. Now use
$$
                   e=b^{-1},\qquad f=b a^{-1},\qquad h=b d^{-1}.
$$
This too is an invertible change of free generators with the claimed
transports. Substituting, discarding conjugations and allowing
reversal gives the list
$$
                 a,\ b,\ d,\ ba^{-1},\ da^{-1},\ \tau,\ h\tau .
$$
An invertible change of free generators replaces each arrow
in the coset graph by the prescribed path. The inverse substitutions
work in the same graph with changed names, so preserve the full
based group.

Temporarily add all the $h$ returns. This gives exactly the
six table families and the three families for the pair $T,U$.
To see how the pieces meet, keep $h$ as a generator on the table
side, with the equivalent basis $e,f,h$. Then the two sets of
graphs share exactly the $h$ cycles. Each such cycle, now killed,
can be collapsed to a point by contracting all but one arrow and
eliminating the last by its word. The result has the groups of the
pieces as free factors, together with the free group of $\mathcal I$.
Indeed split the shared points into two copies joined by an edge,
choose trees inside the pieces and then choose a tree on their
incidence graph. This also proves the equivalence of connectivity
with transitivity before adding the extra words.

A pass must still pass with the added words. Hence the graph is a
tree and all the piece groups vanish. For a transitive pair this
last condition is exactly planarity. The cycle inequality bounds
the number of words by $s+2$, and the binary cycle rank $s+1$
together with the dependence given by the sum of the words requires
at least $s+2$. Sufficiency follows by the
[two-tree calculation](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group).

Conversely assume the three tests. In each piece, every single
$h$ return follows from the other returns of that piece. For a
pair use its three families. For a table use the three families
$b,d,bd^{-1}$ in the orbit containing the desired return. They
are planar since the table passes, by the same binary dependence
argument for four matchings. In either case carry out the two-tree
calculation with the spanning tree of words rooted at the omitted
word. Each other word remains available for leaf elimination. All
labels therefore become trivial after tree normalization, giving
the omitted word. Prune $\mathcal I$ from the leaves. At each leaf
just one incident $h$ return remains to be proved. This supplies all
the temporary words in the original quotient and proves the test.

When the table is connected, every $T,U$ orbit must meet just one
$H$-cycle by the tree condition. As $U=TH$, planarity there is
equivalent to $T^{-1}$ being a prefix of that cycle in transposition
length. The choices are independent and counted by
[noncrossing partitions](closing-the-partial-permutation-in-the-two-order-test.md#proof).
The remaining transports are fixed by $E=B^{-1}, F=A^{-1}B$.
This proves (2).

## A single moving matching in $S_4*C_2$

Use the [flag action](pure-triple-origamis-encode-sphere-triangulations.md#a-four-colour-construction-with-no-fixed-sheets)
on $m=12N$ names per shore. Take the reference matching of rank
0 and the matchings $A,B,D$ of ranks **2, 1, 3**, respectively.
Set $T=1$ and $U=D^{-1}B$. The last permutation changes ranks
1 and 3, two commuting changes. Even for a self-gluing the facet
changes to a different parameter facet, while the rank 1 move
stays in that facet. Thus $U$ is a perfect matching.
The exact test gives a pass whenever the flag table passes.

The pair $A,B$ uses only the first three ranks. Its actions are
$N$ copies of the same action on the twelve flags of one parity
in a parameter tetrahedron, transitively permuted by the even
permutations of the four positions. In particular $A$ has only
two-cycles, while $B$ and $A^{-1}B$ have only three-cycles.
This prescribes $x,y$ up to renaming. Each joint orbit has 24
sites. Since $x^2$ on block 0 is $A^{-1}$, $y$ exchanges the
blocks and $xy$ has transports $B^{-1},A^{-1}B$ on them, the
cycle lengths of $x,y,xy$ are uniformly $4,2,3$.

The two blocks are determined as an unordered pair from the
transitive action since the type of one site propagates. The
fixed sites of $t$ distinguish block 0. Identifying by $y$ now
recovers $E,F,T,U$ and hence the flag table up to renaming. Its
named ranks recover the unmarked input. This proves the first
inequality of (1). The second follows from the five-return bound.

Equivalently take the mother
$$
       \Gamma=\langle x,y,t\mid x^4=y^2=(xy)^3=t^2=1\rangle
                       \cong S_4*C_2 .
$$
For completeness the first factor has order 24. The transitive
24-site pair just constructed has $6+12+8=26$ cycles in the three
families and hence has trivial stabilizer after filling their
returns by the planar calculation. Those returns are precisely
the defining powers with access paths, so the abstract factor acts
regularly. It maps onto $S_4$ by sending $x$ to a four-cycle and
$y$ to an adjacent transposition.

In this mother take $N$ regular $S_4$ orbits and let $t$ fix the
even sites pointwise and pair the odd sites freely. Choose the
origin on each orbit even. Require transitivity and require the
point stabilizer in $\Gamma$ to be normally generated by

* conjugates of $t$ at its fixed sites,
* first returns of the single word $xtyt$.

Indeed the other returns in the free mother are already killed
by the defining powers, and all those powers with arbitrary access
paths are killed by the free-mother returns. Thus this is exact.
The classes in this restricted problem already bound $S_N$ from
above and are themselves bounded by $96 S_{48N}$. Two moving
matchings give the same class exactly when related by permuting
the $N$ orbits and translating independently by even permutations
in them, since these are the isomorphisms of regular actions
preserving the fixed-site set.

[First returns, block inverses, binary ranks and exact multiplicity](verify_two_block_five_returns.py)
