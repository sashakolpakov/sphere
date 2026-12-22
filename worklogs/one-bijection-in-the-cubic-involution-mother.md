# One bijection in the mother $C_3*C_3*C_2$

Take the mother and subgroup
$$
  \Gamma=\langle x,y,t\mid x^3=y^3=t^2=1\rangle,\qquad
  \Delta=\langle x,y\rangle .
$$
Fix one **transitive** action of $\Delta$. Each of $x,y$ has one
fixed coset and $n$ triples. The unknown $t$ exchanges two prescribed
sets of $n$ cosets by a bijection and its inverse and fixes the
remaining $n+1$ cosets.

Read words in path order on right cosets and compose functions
rightmost first. In a point stabilizer $H$ take the normal closure
$N_H$ of the first returns, at all cosets with access paths, of
$$
            x,\quad y,\quad t,\quad xy^{-1},\quad xty^{-1}t^{-1}.
                                                               \tag{1}
$$
The fixed cosets matter. Passing from the free mother to $\Gamma$
does not change the quotient. Each defining power at each coset
is a power of a first return, so the free stabilizer already kills
all conjugates of the defining relators in this quotient.

## The fixed action and the two tests

Use a tree with $n\ge1$ edges directed arbitrarily, a cyclic list
of incident ends at each vertex, and one extra symbol $o$ in the
list at the root $r$. Write $a_e,b_e$ for the ends at the tail
$u$ and head $v$ of edge $e=(u,v)$, and $[i]$ for the vertex of
a list symbol. Add one new symbol $s_e$ per edge. On these $3n+1$
symbols put
$$
    X=\prod_e(s_e\,a_e\,b_e),\quad Xo=o,\qquad
    P=\text{list successor fixing the }s_e,\qquad R=PXP^{-1}.
$$
Give $x,y$ the actions $R,X$ respectively. Fix **any** set $I$ of
$n$ of the $2n+1$ list symbols. Vary a bijection $f$ from the edges
onto $I$ and put
$$
             L=\prod_e(s_e\, f(e)),\qquad t\mapsto L,\qquad K=LP.
$$
Require $H=N_H$ and joint transitivity of $X,L R L^{-1}$.
These two conditions together are equivalent to
$$
 \begin{aligned}
      c(K X K^{-1}X^{-1})&=n+1,                                  \tag{2}\\
      \langle h_v\ (v\in V)\mid h_r=1,\quad
            h_{[f(e)]} h_u h_v=1\ (e=(u,v))\rangle&=1 .             \tag{3}
 \end{aligned}
$$
Here $c$ counts cycles including singletons. The second test only
sees which vertex receives an edge.

Let $D_n$ be the maximum number of passes at fixed tree, lists and
$I$. For an absolute $C$, with $w$ the number of original vertices,
$$
        D_n\le96\,S_{4(3n+1)},\qquad
        S_{N,w}\le C^N D_{2(6N+1-w)} .                            \tag{4}
$$
Thus either growth bound transfers. For $p_n$ the largest fraction
of the $n!$ bijections passing, the lower target is precisely that
$n\,p_n^{1/n}$ is unbounded.

## Why the fixed subgroup is transitive

Make a bipartite graph on the cycles of $P$ and $X P X^{-1}$.
Using original list names for both copies, site $i$ joins the
lists of $i$ and $X^{-1}i$, including the extra singleton lists.
The edges at $s_e,a_e$ are incident to leaves. The edge at $b_e$
goes from the first copy of $v$ to the second copy of $u$. These
edges form a forest, since a cycle would project to an edge-distinct
closed walk in the tree. The edge $o$ joins the two copies of the
root, still without a cycle by the same projection. Thus the whole
graph is a forest with $2(2n+1)-(3n+1)=n+1$ components. On a
tree the product of the two rotations, one inverted, has one cycle
by deleting leaves. Hence
$$
                   c(R X^{-1})=c(P X P^{-1} X^{-1})=n+1 .
$$

For transitivity and the group calculation place a letter $z_i$ at
each site and impose positive products on all $X,R$ cycles. These
are
$$
   z_{s_e} z_{a_e} z_{b_e}=z_{s_e} z_{P a_e} z_{P b_e}=1,
                \qquad z_o=z_{Po}=1.                             \tag{5}
$$
They imply $z_i=z_{Pi}$ on all lists. Work from the leaves. At a
nonroot vertex the comparisons on all ends except its parent end
give that last comparison by going around the list. Comparing the
two products then gives the comparison at the other end of its
parent edge. At the root the singleton comparison is available
already. All cancellations hold over any group. Conversely the
list values are free except the root value, and $z_{s_e}=(h_u h_v)^{-1}$.
In particular over a field the $2n+2$ product rows have rank
$(3n+1)-n=2n+1$. Every joint orbit gives a dependence by subtracting
the two row sums there. Hence $X,R$ act transitively, with
$c(X)+c(R)+c(R X^{-1})=3n+3$.

## The remaining returns

Requiring $z_i=z_{L i}$ in (5) gives exactly (3).
The two pairs in the
[five-return calculation](erasing-entire-letter-cycles-in-the-five-return-mother.md)
are $X,R$ and $X,L R L^{-1}$. The product for the second
pair, up to inversion, is $K X K^{-1} X^{-1}$. The number of
letters $c(L)=2n+1$ is exactly $c(X)+c(R)-1$.

The second pair is transitive whenever (3) holds.
Over the binary field the product matrix on $L$ cycles then has
rank $2n+1$, so has just one row dependence. Replacing $R$ by
$L R L^{-1}$ preserves every product in these letters. Each
joint orbit supplies a separate row dependence. Thus (2) is
precisely the missing cycle equality. The balanced case of
the five-return calculation gives the equivalence claimed above,
including necessity since we require both pairs transitive.

The [five-return bound](five-returns-for-directed-walks-in-the-free-mother.md)
now gives the first inequality of (4). Indeed the common
centralizer of $X,R$ fixes $o$ since $X$ has a unique fixed
site, so is trivial by transitivity. No two different $f$ at
the prescribed data can be simultaneously conjugate.

## The inverse at arbitrary size

Start with the [balanced matching](balancing-the-free-involution-by-erasing-a-tree.md)
on $n=2q$ indices, $q=6N+1-w$. At fixed $A,B$ the unknown is
a perfect matching $\pi$. Take the three lists $u_i,v_i,z_i$
and the extra name $o$. Fix an index $j$. In the notation of
the [short-cycle construction](short-cut-cycles.md#the-omitted-sites)
take
$$
  X=\prod_i (u_i\,v_i\,z_i),\qquad
  K=(o\,u_j)(u_j\,v_j)(A\oplus B\oplus\pi\oplus 1).
$$
The extra site lies immediately before $u_j$. Before inserting
$o$ the commutator has $n$ cycles and $u_j,Xu_j$ are on one
cycle. Thus after insertion it has $n+1$ cycles by the
[split at the pin](free-cubic-actions-and-two-transversal-trees.md#no-fixed-site-and-no-pinned-generator).
The positive $X$ products on $K$ letters give the trivial
group. Indeed the singleton kills the joined letter and
eliminating the negative letters gives the balanced equations
with the two letters at $j$ pinned.

The [alternating selection](short-cut-cycles.md#alternating-colours-in-the-contracted-order)
gives a set $S$ with one site per triple, no consecutive sites
around $K$ and a tree on $K$ cycles using the other two sites of
each triple. Keep $o$ too. First return of $K$ off $S$, extended
by the identity on $S$, gives $P$. Orient an edge by reading its
two retained ends immediately after its $s_e\in S$ in the triple.
These are exactly the lists and edges above, with root the list
of $o$. Moreover
$$
            K P^{-1}=\prod_{s\in S}(s\, Ks)
$$
since each omission is followed by a retained site. Thus $I=KS$
and $f(e)=K s_e$. The $K$ cycles are just the tree lists with
$s_e$ inserted before $f(e)$, so their positive products give
(3). We have verified both tests.

Rooted trees in cyclic order with a root gap cost at most $4^n$
readings by a parenthesis traversal. Orientations and $I$ cost at
most $2^{3n+1}$ more. From a reading and $f$ recover $K,X$, then
record the three list types of the sites and the two joined sites
$u_j,v_j$. Undo the two transpositions and read the three lists
on the common indices given by $X$. At fixed numerical $A,B$ one
index image suffices to restore the numbering, by joint
transitivity. This recovers $\pi$ at exponential total auxiliary
cost. The balanced bound proves (4).

[Checks of the two actions, the stabilizer calculation and recovery](verify_cubic_involution_tree.py).
