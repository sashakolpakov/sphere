# Two matchings over four cyclic blocks

Use the [four-block action](a-fixed-four-block-quotient-for-the-order-four-mother.md) in the order-four mother $C_4*C_4$. The index-four subgroup is free on $p,r,w$. Use path order, acting on the right. In the permutation action on $n$ sites take $p$ a full cycle and $r,w$ arbitrary involutions, allowing any fixed points. Put
$$
 Q=p^{-1}r p r,\qquad b=c(Q),\qquad s=pw ,
$$
with $c$ counting cycles. The six return families on the fibre are
$$
                      p,\ r,\ w,\ pw,\ wr,\ w^{-1}Q .
$$
The actual sphere size for a pass is $4n$.

* **For $b=1$ the full group test is a tree test.** Write $n=2m+1$. Each involution must have $m$ pairs, and $w$ must be noncrossing in both the $p$ and $Q$ orders. On the $s$-cycles put one edge per $r$ pair, joining the cycles of its endpoints. These conditions and this graph being a tree are necessary and sufficient. The count up to simultaneous conjugacy is at most $(2m+1)\operatorname{Cat}_m^2$.
* **For all $b$ the count is at most $K^n n^{2b}$** for an absolute $K$, even if the group test is weakened to vanishing binary abelianization. In particular the union with $b=O(n/\log(2n))$ has exponential inventory. A superexponential family with these two involutions would need many cycles in the original commutator.

* **At any $b$ the bound is exponential if $w$ is noncrossing on $p$ and separately inside the $Q$ cycles.** More generally the exponent of $n$ is at most $4g_p+2g_Q+j$, with $g_p,g_Q$ the two permutation genera and $j$ the number of mergers of $Q$ cycles by $w$.

The bounds use no random model. In particular the first bounds the number of registrations of arbitrary trees that are consistent with both cyclic orders.

## Necessary inequalities

Let $m,l$ be the pair counts of $r,w$. Write $\lambda=n-2m$. The two-colour graph of $r'=p^{-1}r p$ and $r$ has $\lambda$ paths, including isolated sites, and say $\eta$ alternating circuits, including doubled edges. Indeed its fixed ends number $2\lambda$. The product $Q$ has one cycle on each path and two on each circuit, so $b=\lambda+2\eta$. Write
$$
 z=\#\operatorname{Orb}(r,w),\quad k=\#\operatorname{Orb}(Q,w),
 \quad j=b-k,\quad U=l-m+\eta\le b/2 .
$$
For $x=p,Q$ let $2g_x=n+2\#\operatorname{Orb}(x,w)-c(x)-c(w)-c(xw)$. Both $g_x$ are nonnegative integers by the permutation Euler inequality. For $(r,w)$ the analogous integer is zero since every component is a path or an alternating circuit.

In the four-block action the binary intersection matrix of the two order-four generators is
$$
                        M=I+P+PWR+R ,
$$
because the four edges have these transports. Permutation matrices act on functions by $(Pf)(i)=f(ip)$. The space of functions constant on $(r,w)$ orbits is in the kernel, so $h=\operatorname{rank}_2 M\le n-z$. The [binary incidence theorem](the-binary-incidence-rank-of-the-four-square-returns.md) gives a necessary equality. The sum of the six cycle counts is $4n+2-2h$. The last three counts are
$$
      1+l-2g_p,\qquad m+l-n+2z,\qquad l-b+2k-2g_Q.
$$

Substitution gives
$$
                    0\le n-z-h=U-j-g_p-g_Q.                      \tag{1}
$$

Consider the graph $D$ on cycles of $s$ with edges the transpositions of $r$. Give every vertex its actual $s$ rotation, retaining the $r$-fixed darts as unpaired ends. Let $u$ count the components with no unpaired end. Put $\kappa=\#\operatorname{Orb}(r,r',w)$. Then
$
                        u\le\kappa-\lambda-m+l\le U.                            \tag{2}
$$
Here is a proof independent of (1). Number by $p$ so the successor is $i+1$. Use binary site functions $y$ satisfying
$$
            y_{iw}=y_i,\qquad d_i=y_i+y_{i+1},\qquad d_{ir}=d_i .
$$
Give the $p,w$ arrows label zero and the $r$ arrows label $x_i=y_i+y_{ir}$. These labels satisfy every return. Indeed $r,w$ steps carry the differences of $y$, and so does $r'=p^{-1}r p$, by $d_{ir}=d_i$. The remaining $p$ and $pw$ rows are zero. Vanishing binary abelianization forces $x=0$, since the full $p$ path is already labelled zero. Therefore $y$ is constant on every $(r,r',w)$ orbit, so the dimension of the solution space is at most $\kappa$.

There are $n-l$ free $y$ values before the $m$ edge comparisons on $d$. Every component counted by $u$ gives one dependence: sum all its edge comparisons. This sums $d_i=y_i+y_{is}$ over complete $s$ cycles, giving zero. These dependencies are independent by disjoint nonempty supports. Hence $n-l-m+u\le\kappa\le\lambda+\eta$, proving (2).

## The tree criterion at $b=1$

The graph of $r,r'$ is now one alternating path with $\lambda=1$ and $\eta=0$. By (1), $l=m$ and $g_p=g_Q=0$. Thus $w$ is noncrossing on both full orders. Indeed each successive chord splits or merges a cycle. Attaining $m+1$ cycles means every chord splits, equivalent to noncrossing. By (2) every component of $D$ contains an unpaired end. There is only one such end, so $D$ is connected. Its $m+1$ vertices and $m$ edges make it a tree.

For sufficiency use labels in the actual group with all $p$ steps trivialized by the $p$ return. The $w$ return makes its paired arrows inverse and kills its fixed arrow. The $pw$ returns kill every $w$ label, by cutting the $p$ cycle along the noncrossing pairs and removing innermost pairs successively. The $r$ arrows have labels $x_i$ with $x_{ir}=x_i^{-1}$ and value one at the fixed site. Give the $r'$ arrow out of $i+1$ the same label as the $r$ arrow out of $i$. The alternating path admits vertex potentials $y_i$ with each arrow $i\to j$ labelled $y_i^{-1}y_j$. Thus each $Q$ step has the same potential rule. Cutting its cycle along the $w$ chords, the $w^{-1}Q$ returns now impose $y_{iw}=y_i$ by the same innermost-pair argument.

Set $d_i=y_i y_{i+1}^{-1}$. The two readings of $x_i$ give $d_i=d_{ir}$, and $d_i=y_i y_{is}^{-1}$ since $y$ is unchanged across $w$. The product around each vertex of $D$ is one in the actual cyclic order. Root at the unpaired end. Each leaf equation kills its edge after its children are removed. The last equation kills the unpaired value. Hence $y$ is constant and all $x_i$ are trivial, as required.
## The two registrations

Set $t=s^{-1}r s=w r' w$ and $X=\#\operatorname{Orb}(r,t)$. The original action consists of the systems
$$
                         D=(s,r),\qquad L=(r,r',w)
$$
on the same sites, identified along their common pair $(r,t)$. From such an identification recover $p=sw$. Let $a$ be the number of components of $D$. The graph on the $a+\kappa$ components of $D,L$ with one edge for each common $(r,t)$ orbit is connected since $p$ is full. Its cycle rank is
$$
                          B=X-a-\kappa+1 .
$$

The system $D$ can be read by doubling the sites. Use the two permutations
$$
       (i,e)\widehat s=(is^e,e),\qquad
       (i,e)\widehat r=(ir,-e),\qquad e\in\{+1,-1\}.
$$
Every component upstairs covers one downstairs and there are at most two above each. Above a component with an unpaired end there is just one, since the end interchanges copies. Thus the component count $\widehat a$ is at most $a+u$. Also $(\widehat r\widehat s)^2$ on the positive copy acts as $rt$. The product $\widehat r\widehat s$ exchanges copies, hence its cycle count is $c(rt)=2X-\lambda$ by the alternating path formula. Writing $V=c(s)=1+l-2g_p$, the permutation Euler identity gives the genus $\widehat g$ of the doubled system:
$$
   2\widehat g=2n+2\widehat a-2V-n-(2X-\lambda).
$$
Consequently
$$
             \widehat g+B\le m+\lambda-l+2g_p+u-\kappa
                           \le 2g_p.                              \tag{3}
$$

At $b=1$ we have $a=\kappa=1$, so (3) gives $X=1$. The pairs $(r,r')$ and $(r,t)$ are therefore both alternating paths with no colour-preserving ambiguity. Name the sites first along $(r,r')$ starting from the $r$-fixed end. This gives $Q$. Specify the $w$-fixed site and a noncrossing matching in the remaining $Q$ order in at most $(2m+1)\operatorname{Cat}_m$ ways. This gives $t$. The plane tree $D$ rooted at its single unpaired end takes at most $\operatorname{Cat}_m$ choices. Compute $(r,t)$ on this tree and align the two paths from their $r$-fixed ends. This recovers every dart, hence $s$ and $p$. The one-site case uses the empty tree and singleton paths.

For general $b$ the second registration is internal to $L$. Combine the alternating components of $(r,r')$ with the permutation maps $(Q,w)$ by identifying their common $Q$ cycles. The graph of these identifications has $b$ edges and $\lambda+\eta+k$ vertices in $\kappa$ components. Its cycle rank is
$$
               A=b-\lambda-\eta-k+\kappa\le b-k=j.               \tag{4}
$$

## Counting with disconnected systems

A list of connected permutation maps with $N$ sites in total and total genus $g$ costs at most $C^N N^{2g}$ choices up to renaming. Use the spanning-tree and dual-tree code in the [rotation bound](the-binary-incidence-rank-of-the-four-square-returns.md#a-count-by-rotation-genus), with sites as edges of the bipartite rotation. The same code works for ordinary maps on paired darts. Component sizes and genera cost only exponentially many choices by compositions. This estimate applies also to a prescribed ordering of the components in a list.

Recording $D$ component by component thus costs $C^n n^{2\widehat g}$. Indeed transmit the one or two doubled components over each component together. Mark the positive copy and record the involution flipping copies by the image of one site per connected doubled component. It inverts $\widehat s$ and commutes with $\widehat r$, so these images determine it by propagation. Their costs multiply to at most exponential in the total size. Passing to flip pairs recovers $D$.

For either registration take a spanning forest in its incidence graph. In each connected part mark a root component, choose deterministic representatives of its stored components, and order child visits by the first site of the incident orbit in the representative. Each orbit gets a mark for parent, child or remaining edge. The component lists in traversal order and the marks recover the forest without transmitting vertex names. For each edge the two copies of its orbit are a cyclic permutation or a connected pair of matchings. Naming the image of one point determines the whole identification, costing at most the orbit size. These factors multiply to at most exponential since the orbits are disjoint on each shore. The remaining $q$ edges need just one bijection of their marked ends, at cost $q!\le n^q$. Component lists may themselves be ordered by the other registration.

Applied first within $L$, this costs at most $C^n n^{2g_Q+A}$ by (4), since an alternating path or circuit is recorded by its size and endpoint types. Applied to $D,L$, the total cost is at most
$$
 C^n n^{2\widehat g+B+2g_Q+A}
 \le C^n n^{4g_p+2g_Q+j}
 \le C^n n^{4U}\le C^n n^{2b}.
$$
This proves the bounds, including the exponential estimate for $g_p=g_Q=j=0$. The estimates allow the possibility of large $U$ and large genera simultaneously.

[Checks against the six return families and the path decoder](verify_four_block_matching_tree.py)
