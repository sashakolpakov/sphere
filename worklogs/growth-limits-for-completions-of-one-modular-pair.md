# Growth limits for completions of one modular pair

Work in $\Gamma=A_4*_{C_3}S_3$ and $P=\langle b,t\rangle$ as in the [coset test](mother-group-permutation-coordinates.md). A completion is a choice of the permutation $a$ on the same sites such that the two factors act freely and $H=R(H)$ for a point stabilizer. Only transitive $P$ actions are used.

On $12N$ sites take one representative of every **rooted** modular pair $(b,t,i)$ admitting a completion. There is no relabelling ambiguity since a permutation commuting with $b,t$ and fixing $i$ is the identity. Let $r(U)$ count completions of a pair $U$. Split it into records
$$
       u=(U,j,k),\qquad r(u)=\#\{a\text{ completing }U:(i\,j\,k)
                                   \text{ is an }a\text{-cycle}\}.
$$
For $1\le s\le\infty$ write $M_s(N)$ for the $\ell^s$ norm of the list $r(U)$, $F_s(N)$ for the norm of the split list $r(u)$, and $D_s(N)$ for the first norm restricted to pairs generating $\operatorname{Alt}(12N)$. At infinity take the maximum. In particular $M_\infty(N)$ is the largest number of completions on one fixed labelled modular pair.

**Theorem.** For all $n,m\ge 1$,
$$
             F_s(n+m+5)\ge F_s(n) F_s(m).                      \tag{1}
$$
All three sequences $M_s(N)^{1/N}, F_s(N)^{1/N}, D_s(N)^{1/N}$ have the same limit for each $s$, namely
$$
                    L_s=\sup_{m\ge1} F_s(m)^{1/(m+5)}.          \tag{2}
$$
Infinity is allowed. In particular **one** finite example with $R$ completions sharing the marked triple gives $L_\infty\ge R^{1/(m+5)}$.

## A multiplication with a rooted inverse

Use the [regular 60-site connector](exponentially-many-completions-of-one-alternating-modular-pair.md). Write $A=a,B=ab,C=at$. Its ports correspond to 012 and 034 in its five-symbol table. Fix once and for all a starting site $v$ on one $A$-triple of each port. At the corresponding input root $i$ replace the $C$ pairs at
$$
                     x=A^d i,\qquad y=A^{-d}v
                     \quad (0\le d<3)
$$
by $(x,y)$ and $(Cx,Cy)$, using the old values. This keeps $A,B$ unchanged. The change in $t=A^{-1}C$ is determined by the two records **before** choosing either completion. In fact $Cx=tA^{-1}x$ is known on the entire recorded triple. The new $t$ pairs are $(x,A^{-1}y)$ and $(Cx,t y)$ as $d$ varies.

Here is why the same connector calculation works with any input at each end.

* Removing the six indicated $t$ pairs on the connector leaves its five $P$ components individually connected. Each is the twelve-site regular action on a tetrahedral rotation with one edge removed, or two opposite edges removed in the shared component. In particular every deleted input $t$ pair is reconnected through a component and the shared component connects both inputs.
* The graph of $\langle A,B\rangle$ orbits in the open connector is $K_5$ with two disjoint edges removed. Its four triangles through the fifth vertex give untouched returns that kill all four letters outside the star tree. Each of the other six triangles uses just one removed edge. The two new connections per input therefore replace its old letter by a two-step path through the contracted connector, with the inverse path in reverse direction. Contracting one of the two connections recovers the old letter. This recovers the two original presentations together with disjoint sets of unpinned generators. Equivalently, the group is their free product, so every output passes.

Root the output at a fixed site of the connector, recording its $A$-triple. All completions for a given ordered pair of records give this same rooted modular record. From a **completed** output the root identifies the entire connector, by following its fixed $A,B$ arrows and the internal $C$ pairs. Connectivity of the indicated subgraph of $K_5$ suffices. The external $C$ partners of the chosen port sites $v$ identify the two input roots. Restore all original $C$ pairs to recover both completed inputs, including their ordered triples. Thus even if several pairs of records give the same output record, their *sets of completions* are disjoint.

For finite $s$ use $(\sum x_i)^s\ge\sum x_i^s$ on the nonnegative contributions to each output record. Summing gives
$$
      F_s(n+m+5)^s\ \ge\ \sum_{u,v} r(u)^s r(v)^s .
$$
At infinity multiply the two largest entries. This proves (1).

## Exact growth including a full alternating pair

Each rooted pair is split into at most $(12N)^2$ records. Consequently
$$
             F_s(N)\le M_s(N)\le (12N)^{2(1-1/s)} F_s(N).
$$
The shifted sequence $F_s(j-5)$ is supermultiplicative and eventually positive by [all-size one-vertex growth](supermultiplicativity-and-a-renewal-inequality-for-all-child-sizes.md#the-same-rate-holds-at-all-sufficiently-large-sizes). For any fixed $m$, write $N+5$ as a multiple of $m+5$ plus a remainder in a fixed interval of $m+5$ consecutive sufficiently large integers. Applying (1) proves the lower limit in (2). The upper limit follows from the definition of the supremum, and the polynomial comparison handles $M_s$.

In fact the [exact-size alternating construction](alternating-image-at-every-sufficiently-large-degree.md) yields
$$
            D_s(N)\ge F_s(m)\quad\text{if}\quad
            N-m\in 5\mathbb N,\quad N-m\ge C\sqrt{m\log(2m)}.   \tag{3}
$$
Use the marked triple of each record for the very first insertion. The same formula for the new $t$ pairs shows that the resulting $b,t$ are independent of the completion. Thus the choice of prime, which depends only on the modified $p=b^{-1}t$ widths, can be made once per record. All remaining insertions use fixed sites inside fresh copies.

Root the output at site 1 of the variable piece. The rooted inverse in the cited construction recovers the entire input, including its root as the external partner of site 37 at the last removal. Again distinct input records yield disjoint sets of completed outputs. This proves (3) without a factor for the marker length or position. Take $m=N-5\lceil C\sqrt{N\log(2N)}\rceil$ and use $D_s(N)\le M_s(N)$ to finish (2).

The same conclusion holds if the counts in $D_s$ are taken once per unrooted modular pair, since the loss in the norm is at most $(12N)^{1/s}$. Each completion for this restricted count is a separate conjugacy class because the centralizer of the natural alternating group is trivial.

## Which rate is needed

At $s=1$ all rooted completions are counted. Forgetting the root and orientation costs at most $24N$ choices, so $L_1$ is exactly the one-vertex growth limit. There are at most $K^N$ possible rooted pairs by [the cycle equality and its counting argument](passing-coset-actions-through-products-of-alternating-quotients.md#a-normal-subgroup-formulation-of-the-lower-bound), for an absolute $K$. Hence
$$
                    L_\infty\le L_s\le K^{1/s} L_\infty.
$$
In particular the target is equivalent to $L_\infty=\infty$. For $s=\infty$ the [direct product theorem](passing-coset-actions-through-products-of-alternating-quotients.md) identifies $D_\infty(N)$ with the largest number of independent natural alternating factors obtainable by extending the same modular pair to passes. Equation (2) gives an exact supremum over finite tables for this rate.
