# Two opposite matchings and an order-three return suffice

Let $\Gamma=A_4*_{C_3}S_3$ be the flag mother. The following count uses the [common forest of the raw coset action](a-common-forest-for-the-three-flag-permutation-pairs.md) and the [two-block permutation test](interval-differences-for-a-conjugated-matching.md). We can require **both opposite comparisons to be perfect matchings**, even with **all three pairs transitive**. Moreover the moving permutation on one block can be restricted to a product of disjoint triples covering the block.

## One fixed tree and one permutation of order three

Write $c$ for cycle count, $|p|=h-c(p)$, and $p\le q$ for $|p|+|p^{-1}q|=|q|$. Products act rightmost first. Set $h=36N$, $L=(0\,1\,\ldots\,h-1)$. Fix a permutation $v\le L$ of type $3^{4N}2^{12N}$ and set $X=v^{-1}L$. The two cycle partitions of $v,X$ have a tree as their incidence graph. Count the $\phi$ of type $3^{12N}$ satisfying
$$
                 \phi v\phi^{-1}\le L,\qquad c(X\phi)=4N+1.      \tag{1}
$$
Use one $u$ per $v$ cycle and one $d$ per $X$ cycle. The remaining test is
$$
     \left\langle u,d\ \middle|\ d_0=1,\quad
                        d_{\phi i}=u_i d_i\quad(0\le i<h)
                                      \right\rangle=1.           \tag{2}
$$
Thus one can also eliminate all $u$ by equating $d_{\phi i}d_i^{-1}$ on each pair or triple of $v$.

Let $T_N$ be the maximum count for fixed $v$. With $g_N$ the one-vertex input count and $S_j$ the unrestricted unmarked count,
$$
                  g_N\le 3\cdot4^h T_N,\qquad
                  T_N\le 48h S_{4h}.                             \tag{3}
$$
By the [one-vertex count reduction](../sphere-reduction.md#starting-from-generalized-face-pairings), unbounded $\log(T_N)/N$ is equivalent to the requested superexponential lower bound. A uniform exponential bound would transfer in the other direction as well.

For the second inequality of (3) apply the two-block test with $Z=v^{-1}$ and $Y=\phi^{-1}$. In its notation the rows are
$$
 \mathcal A=(L,v^{-1}),\qquad \mathcal B=J\mathcal A,\qquad
 \mathcal C(+i)=-v\phi^{-1}i,
$$
where $J$ swaps corresponding sites and $\mathcal C$ is completed by involutivity. Thus $\mathcal C$ and $\mathcal A^{-1}\mathcal B$ are perfect matchings. The first test in (1) gives the $\mathcal A,\mathcal C$ equality. Since $c(X)=20N+1$, the second test is precisely $c(Y)+c(XY^{-1})=h+2-c(X)$. Condition (2) gives transitivity of $X,Y$ by setting all $u$ to one. The same test gives exactly the pinned group for this table. Its $h$-cycle identifies the positive block. On that block a simultaneous renaming preserving $\mathcal A,\mathcal B$ is a power of $L$, and commuting with $J$ determines it on the other block. This proves the stated multiplicity.

## Joining the components by one cycle

Take a one-vertex input with $12N$ positive flags and raw rows $A,B,C$. On three copies of the sites take
$$
 v=(A,B,C),\qquad X_0=(X_A,X_B,X_C),\qquad
 \phi=\prod_i(a_i\,b_i\,c_i),\qquad w=\phi v\phi^{-1},
$$
where the $X$ factors come from the simultaneous forest and $a_i,b_i,c_i$ are site names. Write $K$ for a joint orbit of $v,w$. These orbits correspond to the three old pair families. Their number is $b=2N+N+(N+1)=4N+1$. The [tree form of the forest theorem](a-common-forest-for-the-three-flag-permutation-pairs.md#the-tree-version-of-the-two-block-action) gives
$$
  v,w\le L_0=vX_0,\qquad
   \operatorname{Cyc}(L_0)=\{K\},\qquad
       (X_0,\phi)\text{ has a tree as its cycle incidence graph}.
$$
In particular $X_0$ preserves each $K$. The product $R=X_0^{-1}\phi^{-1}$ is a full cycle, since transposition trees inside the two families of cycles together form a tree.

Choose one site $p_K$ in each $K$. Let $U$ cycle these $b$ sites in the order of $R$, fixing all other sites. Put
$$
                           X=X_0 U,\qquad L=L_0 U .
$$
This joins one cycle per $K$ in both products, so $L$ is full, $L_0\le L$, $vX=L$ and $v,w\le L$. Also $U\le R$, giving
$$
             c(X\phi)=c(U\phi X_0)=c(U R^{-1})=b.
$$
This proves both numerical requirements after renaming $L$ in order.

## The joins impose exactly the needed pins

Before joining, the tree form of the forest theorem has a vertex for each $K$ and one additional vertex $*$. Its $u_i$ edge runs from $K(\phi i)$ to $K(i)$, and its $d_i$ edge from $K(i)$ to $*$. The $d$ letters at this stage correspond to $X_0$ cycles. Its triangular equations are $d_{\phi i}=u_i d_i$. The edges $d_{p_K}$ form a spanning tree, so they can all be pinned to one. In $X=X_0U$ precisely these letters are merged into one. Pinning the merged letter gives literally the same presentation. A single $d$ pin may be moved to any other $d$ by common right multiplication, giving (2).

Here is a direct check that the star of pins gives the original group. On any target group, allow variables $t_K$ and fix $t_*=1$. Changing $d_i$ to $t_{K(i)}d_i$ and $u_i$ to $t_{K(\phi i)}u_i t_{K(i)}^{-1}$ respects all equations. There is exactly one such change achieving the star of pins. There is also exactly one achieving a single $d$ pin and the pins of any tree of the old $u$ edges, by successively solving at its vertices. These changes use only words in the letters and are inverse on the two normalized systems.

With one $d$ pinned, the incidence tree of $X_0,\phi$ recovers the remaining $d$ by following each triple from its first known value. A triple gives exactly
$$
                         u_{\phi^2 i}u_{\phi i}u_i=1.
$$
Replacing each $u$ by the inverse of its old letter gives the original triangle relations in the original order. This proves preservation of the entire based presentation.

## Recovering the cosets

The inverse needs no record of $U$, $X_0$ or the selected sites. In the constructed data the three copy labels are constant on the cycles of $v$ and advance cyclically under $\phi$. The two permutations are jointly transitive since the three raw rows act transitively after collapsing each $\phi$ triple. There are at most three choices of labels, and collapsing the triples recovers the original three permutations in a common naming. Their simultaneous conjugacy class recovers the input by the [flag inverse](pure-triple-origamis-encode-sphere-triangulations.md). There are at most $4^h$ choices of $v\le L$. This proves the first inequality of (3).

For the upper-bound direction one may consequently restrict to $\langle v,\phi\rangle$ transitive with this three-class action, with $v$ of order three on the first class and an involution on each of the other two. These restrictions are optional for constructing a lower bound.

[Permutation, group-word and inverse checks](verify_opposite_matching_join.py)
