# Closing the partial permutation in the two-order test

Use the [two-order construction](comparison-of-two-orders-over-a-bipartite-tree.md)
with a full cycle $L$, a prefix $X\le L$, and $F=X^{-1}L$ on $n$
names. Write $|T|=n-c(T)$ and $R\le T$ when
$|R|+|R^{-1}T|=|T|$. Products act rightmost first.

Fix only the arrows of $V$ from $U=\operatorname{supp}X$. They form
a partial permutation $f\colon U\to J$ onto its image $J$.
Consequently $Y=VXV^{-1}$ is already known and
$\operatorname{supp}Y=J$. Close **each directed path separately**
from its last site to its first, including isolated sites as fixed
points. Keep any cycles already present. Call the result $\nu$.

**Completion theorem.** There is a passing completion if and only
if $\nu$ passes. In that case the passing completions are exactly
$$
                 V=\rho\nu,\qquad \rho|_J=1,\qquad
                       \rho^{-1}\le\nu F.                         \tag{1}
$$
They all have the same orbits of the two permutations
$A=LVX^{-1}, B=V^{-1}$. Their number is
$$
                  \prod_{C\text{ cycle of }\nu F}
                          \operatorname{Cat}(|C\setminus J|)
                         \ \le\ 4^{n-|U|}.                         \tag{2}
$$

In particular if $U\cap J=\varnothing$ the canonical completion
is the involution
$$
                           \nu=\prod_{i\in U}(i\ f(i)).
$$
This includes disjoint matching supports, and requires no assumption
on the cycles of $X$ within its support. The gain in logarithmic
count per name from arbitrary completions is at most $\log 4$.

## Proof

Every completion is uniquely $\rho\nu$ with $\rho$ fixing $J$
pointwise. Each path contains exactly one site outside $J$, its
start. The path starts in a cycle of $\rho$ give a single cycle
of $V$ by joining their paths. Therefore
$$
    c(V)=c(\nu)-|\rho|,\qquad c(FV)=c(\nu F\rho)
                               \le c(F\nu)+|\rho| .
$$
Equality in the inequality is precisely $\rho^{-1}\le\nu F$, by
cyclic rearrangement. Put
$$
       s(V)=c(A)+c(B)+c(BA)
           =c(FV)+c(V)+c(LY^{-1}),\qquad
       k(V)=\#\operatorname{Orb}(A,B).
$$
The cycle inequality gives $s(V)\le n+2k(V)$. We have just shown
$s(V)\le s(\nu)$ with equality exactly at the prefixes in (1).

Now consider assignments of elements $s_i$ of any group to the sites,
with no origin fixed. The equations
$$
                  s_{LVj}s_{Vj}^{-1}=s_{Xj}s_j^{-1}              \tag{3}
$$
are identical for all completions. For $j\in U$ the arrow $Vj$ is
given. The other equations are exactly $s_{Li}=s_i$ for $i\notin J$.

For each completion, assignments constant on its $A,B$ orbits solve
(3). Indeed $A(Xj)=LVj$ and $B(Vj)=j$. The [nonabelian comparison](comparison-of-two-orders-over-a-bipartite-tree.md#the-nonabelian-comparison)
gives the following criterion.
A completion passes exactly when $s(V)=n+2k(V)$ and every solution
of (3) in every group is constant on these orbits. For clarity, the
cycle equality for $A,B$ alone suffices for the substitution in that
proof. It gives $a_i=s_i^{-1}s_{Ai}$, $b_i=s_i^{-1}s_{Bi}$ for all
solutions of the three cycle families. The last relations
$b_{VX^{-1}i}=a_i^{-1}$ then give (3). Thus constancy makes every
generator trivial. Conversely a pass forces cycle equality by the
binary rank calculation and gives constancy by applying these same
differences to any solution.

Suppose $V$ passes. For any other completion $V'$ all its
orbit-constant binary assignments must be constant on the orbits
for $V$, by (3). Hence $k(V')\le k(V)$, and equality forces identical
partitions. In particular
$$
                n+2k(V)=s(V)\le s(\nu)\le n+2k(\nu)\le n+2k(V).
$$
All inequalities are equalities, so $\nu$ passes by the criterion
and (1) is necessary. Conversely, starting from a passing $\nu$,
the same argument applies to every $V$ in (1) since $s(V)=s(\nu)$.
This proves sufficiency, including disconnected cases.

Finally the prefixes of a permutation are obtained by splitting its
cycles, one transposition at a time. A shortest transposition path
through the prefix, read backwards, has this form. Every split
preserves the induced order on each part, so a prefix consists of
noncrossing blocks on each cycle, with the induced cyclic orders.
Conversely such blocks can be split off successively by cutting
off interval blocks in the remaining cyclic orders. Sites in $J$
must be singleton blocks and can be deleted or reinserted freely.
The number of noncrossing partitions of $q$ sites is
$\operatorname{Cat}(q)$, since the block containing the first site,
of size $h\ge1$, leaves $h$ independent gaps. Its generating series
therefore satisfies $C=1+\sum_{h\ge1}(tC)^h=1+tC^2$.
This proves (2).

## A constraint on copying a matching assignment

Assume now that $X,Y$ are disjoint matchings of size $m$, and take
the involution $\nu$ above. Regard the $m+1$ cycles of $F$ as vertices.
The $X$ edges form a tree by the prefix condition. Write $H$ for the
graph with edges $X,Y$, and $G$ for the graph with edges $\nu$.
Let $\ell$ be the number of components of $G$, including isolated
vertices. On a pass the binary matrix with one column per $X$ edge,
the sum of its two ends and the two ends of its matched $Y$ edge,
has rank $m+1-\ell$. Indeed eliminate the $X$ words of the
[two-order presentation](comparison-of-two-orders-over-a-bipartite-tree.md#statement).
They leave one binary variable per $X$ edge. The displayed column
is exactly its incidence in the $F$ equations, with cancellations
modulo two. The free factor in that presentation has rank $\ell-1$
on a pass.

Split the vertices arbitrarily by partitioning their sites into
new vertices, adding $d$ vertices in total. Let $h,g,j$ be the
component counts of the split $H$, the split $G$, and their union.
Then necessarily
$$
                            h+g-j\le d+\ell .                      \tag{4}
$$
Every column in the split matrix is even on each component of
either graph. For $H$ it is the sum of two edge boundaries.
For $G$ it is the sum of the two boundaries of the matching arrows
from that $X$ edge. The two spaces of component indicators intersect
in the indicators constant on the components of the union. Thus
the split rank is at most $m+1+d-h-g+j$. Summing split rows restores
the original matrix and cannot increase rank, proving (4).

For example, take $s$ disjoint connected copies of $H$ joined at a
single vertex. Split this vertex back into its $s$ parts, so $h=s$
and $d=s-1$. If the $s$ parts belong to $s$ different components of
the split $G$, then $g=\ell+s-1$. Inequality (4) forces $j=s$.
Thus no matching arrow can run between different copies in this case.
There is no cyclic or commutativity assumption on proposed permutations
of copies.

[Checks of completions, orbit partitions, binary ranks and noncommutative
solutions](verify_closing_the_partial_permutation.py)
