# Reading a scalar copy permutation from short coarsenings

Consider the [five-residue action of the flag mother](how-many-new-relations-can-a-coarser-prefix-supply.md#repeating-the-gain-with-arbitrary-permutations-on-copies). Use left permutations. The unknown $t$ acts on $m$ copy names. The unit returns leave one free generator per $t$-arrow, and $Y,Z$ preserve each copy. Write $P=D_tY^{-1}$ and $T=KY^{-1}$. The cycles of $P$ are
$$
 (1_i),\qquad (0_i,\ 4_{t^{-1}i},\ 2_{ti},\ 3_{t^2i}) \qquad (1\le i\le m).
$$
The new words are the cycles of $PT^{-1}$ read with the labels on the incoming $D_t$-arrows. In particular these labels stay fixed when $T$ changes.

## A bound uniform in the cycle type of $t$

Fix $T$. If a registration passes then $|T|\ge m$. Write $|T|=m+d$. There are at most
$$
       2^{5m}m^{48d}
$$
passing permutations $t$. For full cycles the bound sharpens to $2^{5m}m^{8d}$. In particular the whole sector with $d=O(m/\log m)$ contributes at most exponentially many registrations, also after summing over the allowed prefixes of a prescribed full order.

Choose a factorization of $T$ into $|T|$ transpositions using a tree on each of its cycles. After $j$ steps put $C_j=P T_j^{-1}$, multiplying new transpositions on the left of $T_j$. Thus the next permutation switches two exits of $C_j$. At a merge the new exponent vector is the sum of the two old vectors. At a split the sum of the two new vectors is the old one. All other vectors are unchanged. The starting words $W(P)$ vanish in the free group of the $m$ arrow labels. At a pass the final vectors span a space of dimension $m$, so there were at least $m$ splits and at most $d$ merges.

Use the orbit partition of $\langle P,T\rangle$. Joining the original $P$-cycles by the selected transpositions gives precisely this partition. A join between two parts at an intermediate step necessarily merges two current $C_j$-cycles. Thus joining the original cycles used at most $d$ joins between previously separate parts. At most $2d$ original cycles lie in parts containing two or more original cycles, since a part formed from $s\ge2$ cycles takes $s-1\ge s/2$ joins. Mark all their sites. This costs at most $5m$ bits and marks at most $8d$ sites. The marked set is $T$-invariant.

Form a fixed undirected graph $J$ on copy names by joining $i,j$ for every $T$-arrow from a site of copy $i$ to one of copy $j$. At a pass $t$ preserves every component of $J$. Indeed assign one distinct group element $w_i$ to each component, constant inside it. Give each $t$-arrow the label $w_i^{-1}w_{ti}$. A power of $t$ then has the potential difference across its two ends. A $K$-arrow preserves the potential, as $K=TY$. Consequently along each $D_tK^{-1}$-cycle the labels telescope. Passing forces all the $t$-labels to be one.

Delete from $J$ the edges of the marked $T$-arrows, retaining loops and parallel edges when counting how many can be removed. For every surviving arrow from $(r,i)$ to $(s,j)$ inside the four-slot bank, we know
$$
 j=t^{h_s-h_r}i,\qquad (h_0,h_4,h_2,h_3)=(0,-1,1,2).
$$
Both sites belong to the same original $P$-cycle. The other surviving arrows are loops at residue 1. Thus on each component of the surviving graph all the copy names belong to a single $t$-cycle, and the differences of their positions in that cycle are prescribed by the graph.

If $t$ is full, $J$ is connected. Removing at most $8d$ edges leaves at most $8d+1$ components. Fix copy 1 at position zero in the $t$-order. Sending one position modulo $m$ in each of the other components recovers $t$.

For a general $t$, every original component of $J$ untouched by the deletion is one entire $t$-cycle. Its size gives its period, and its $t$-order is recovered by propagating the prescribed differences. There are at most $8d$ original components touched by the deletion. They split into at most $16d$ surviving components in total. On each of these send three integers bounded by $m$, giving the smallest copy name in its $t$-cycle, the period, and the position of one specified site relative to that smallest name. This recovers the order in every $t$-cycle and proves the bound. The prefix choices cost at most an additional exponential factor by their Catalan bound.

## Two simultaneous pins on a factorial family of full clocks

Here is a construction before the last $k$ independent equations. Split $m=3k$ names into $a_i,b_i,c_i$, with $i$ on a fixed $k$-cycle $L$. For any $\pi\in S_k$ let
$$
 t(a_i)=b_{\pi i},\qquad t(b_{\pi i})=c_i,\qquad t(c_i)=a_{Li}.
$$
All $k!$ choices give a full $t$. Write $r[u]$ for residue $r$ at copy $u$. Take $T_0$ to be the product of the $k$ cycles
$$
 (\,0[a_i],\ 4[c_{L^{-1}i}],\ 3[c_i]\,),\qquad K_0=T_0Y .
$$
Each triple lies in the corresponding $P$-circuit in the same order. Then $P T_0^{-1}$ splits off $0[a_i]$ and $4[c_{L^{-1}i}]$ as singletons. If the $t$-arrows out of $a_i,b_{\pi i},c_i$ carry labels $g_i,j_i,h_i$ respectively, the singletons impose $g_i j_i=1$ and $h_{L^{-1}i}=1$. They read the inverse of the indicated two-step path and the inverse of the one-step path respectively. After these pins the labels on every $D_t$ move are potential differences, with potential $1$ on all $a,c$ copies and $g_i$ on $b_{\pi i}$. Since $K_0$ preserves these potentials, every remaining word telescopes. The residual group is exactly $F_k$ on the $g_i$.

The prefixes can be taken at common coefficients for all $\pi$. Each $T_0$-triple merges three different $Y$-cycles, so $Y\le K_0$. Before merging, every copy has $Y^{-1}Z$-cycles $(0)$ and $(1\,2\,3\,4)$. The sites of the conjugate triples $Y^{-1}T_0Y$ all lie in the latter cycles. On the $2k$ copies of types $a,c$, these triples join the circles along the incidences $a_i,c_{L^{-1}i},c_i$. Factor the triples into $2k$ transpositions. Their graph on the $2k$ copy names is connected and has one independent circuit. Thus $2k-1$ transpositions join distinct components and merge their circles. The other transposition splits a circle. Before that first internal operation every connected component consists of one merged circle. In all, $c(K_0)=7k,\ c(Z)=6k,\ c(K_0^{-1}Z)=4k+2$, with $k+1$ joint orbits. The cycle equality gives a common full cycle $V$ above $K_0,Z$, by completing each connected component and joining the resulting full cycles. All these permutations except $D_t$ are independent of $\pi$.

For any further $K=S K_0$ which preserves the singleton pins by fixing those $2k$ sites under $S$, put $C_0=PT_0^{-1}$. Give every site $v$ its copy potential $f(v)$ from above. The remaining presentation on the $k$ letters is exactly
$$
 W\big(C_0 S^{-1};\ f(v) f(S^{-1}v)^{-1}\big).
$$
Indeed the old incoming label equals $f(C_0^{-1}v)^{-1}f(v)$. Cyclic regrouping gives the displayed word, without commuting any factors. This formula retains the varying pairing through the cycle order, and the old singleton equations remain part of the presentation.
