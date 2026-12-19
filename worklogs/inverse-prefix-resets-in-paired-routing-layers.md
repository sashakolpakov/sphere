# Inverse prefix resets in paired routing layers

In [paired updates](interacting-latin-switches-by-partial-triples.md#the-choices-at-an-arbitrary-pair) a short product of the two prefixes can leave many choices locally. Consider trying to make the product the identity repeatedly by using the same two terminal classes and changing the port used at successive visits. Here is a bound on the **final permutations** under such resets. Intermediate routing histories can have greater multiplicity.

## Statement

Let $X$ be any set of $N$ addresses with $s$ slots over an alphabet of size $D$. Divide the slots into $L$ successive nonempty blocks $I_1,\ldots,I_L$ of sizes at most $b$. Write $<t$ and $\ge t$ for the slots in the preceding blocks and in the remaining blocks respectively. Start $U_0=V_0=1$ on $X$. Between boundaries $t-1$ and $t$ require that $U_t U_{t-1}^{-1}$ and $V_t V_{t-1}^{-1}$ be permutations changing only block $I_t$. Arbitrary operations inside this interval are allowed subject to this endpoint condition.

At the boundaries prescribe
$$
                       V_t=h_t U_t^{-1}h_t^{-1}.                     \tag{1}
$$
The $h_t$ are fixed permutations of $X$. Use functions composed rightmost first. For each $t$ assume

* the $<t$ slots of $h_{t-1}^{-1}x$ depend only on $x_{<t}$,
* $h_{t-1}^{-1}h_t$ acts as $(\alpha_t,\delta_t)$ on the two parts $<t,\ge t$. Here $\alpha_t$ permutes the old slots and applies fixed bijections of their alphabets. The map $\delta_t$ is any prescribed bijection of the possible remaining strings.

These allow permutations of the processed slots among themselves and changing coordinates on the remaining slots. For instance $h_{t-1}$ can interchange a common reserve slot with the next slot, fixing those already used. One may include never-updated slots in a last identity block.

**Theorem.** The base-two logarithm of the number of pairs $(U_L,V_L)$ is
$$
                    O\bigl(Ns+Nb\log(2D)\bigr).                     \tag{2}
$$
If there is no reset at the last boundary, append the two last output blocks directly at an additional cost of at most $2Nb\lceil\log_2 D\rceil$ bits. In that case use the proof up to $L-1$, with the final block left unchanged in both prefixes.

In a [fixed point network](routing-permutations-and-auxiliary-rank-in-the-signed-matching-model.md) where these permutations give the terminals of two classes, the terminal map determines the entire assignment on a fixed point. Thus $s=O(d)$ and $b\log(2D)=O(d)$ give only an exponential count in $Nd$, where $d$ is the port degree. The estimate also adds over separate pairs of classes. It does not cover arbitrary changing partners, unrestricted re-encoding of the old strings, or a prefix product known only to have small cycles.

## A relation visible from the last block backwards

Write $P=U_L$ and $P_t(x)=P(x)_{I_t}$. Define
$$
  J_t=U_{t-1}^{-1} h_{t-1}^{-1} h_t U_t
      = h_{t-1}^{-1} V_{t-1} V_t^{-1} h_t .
$$
The second expression gives the old slots, since the middle operation leaves them unchanged before $h_{t-1}^{-1}$. The first gives the rest, since $U_{t-1}^{-1}$ leaves these slots alone. In particular
$$
 \begin{aligned}
 J_t(x)&=\bigl(\alpha_t(x_{<t}),\delta_t(P_t(x),x_{>t})\bigr),\\
 P(J_t(x))_{<t}&=\alpha_t(P(x)_{<t}).                              \tag{3}
 \end{aligned}
$$
For the second identity apply $U_{t-1}$ to the first expression for $J_t$ and read the old slots. From $x$ and $P_t(x)$ one knows $J_t(x)$, and conversely.

## Counting by connected components

Work backwards through $t=L,\ldots,1$. At the beginning of a step all later blocks have already been decoded. Join $x$ to $J_r(x)$ for $r>t$ to form the old graph on addresses. Adding the $J_t$ edges gives the new graph. Before decoding block $t$, supply a subset of the $J_t$ edges joining the old components by a spanning forest inside each new component. Mark their sources by $N$ bits at each step, and record $P_t(x)$ explicitly for these sources. Fewer than $N$ edges are supplied in all, since they always merge components. This determines the new components in advance.

There is a second graph on the $Ns$ individual output entries $(x,j)$. Every later edge in the old graph supplies, by (3), bijections between the corresponding individual entries in its old slots. Propagate all known values along these edges in either direction. An unknown entry at $x$ belongs to a component of entries projecting onto **every address** of the old address component of $x$. Indeed follow any path of later edges. At an edge of stage $r>t$, an unknown slot must be in a block strictly before $r$, since the entries from $r$ onwards are known. Hence it crosses the edge by one of the bijections, and its counterpart is also unknown. The argument works in reverse because $\alpha_r$ permutes these slots.

Read addresses in a fixed order. Skip a block $P_t(x)$ whenever all its entries are known. Otherwise let $p,q$ be the sizes of the old and new address components at $x$. Call this a query. After giving the answer propagate again. Each query makes at least $p$ previously unknown entries known, so
$$
                            \sum_{\rm queries}p\le Ns .
$$
The following costs suffice.

* If $q\le s$, give the index of $J_t(x)$ in the new component. By (3) this gives the answer. The cost is at most $p+\log_2(q/p)$ bits since $\lceil\log_2 q\rceil\le 1+\log_2 p+\log_2(q/p)$ and $1+\log_2 p\le p$ for integer $p\ge1$. The ratio terms sum to at most $N\log_2 s$ because at each address the sizes only grow, and we charge at most once per step while $q\le s$.
* If $p\le s<q$, give the block directly. This crossing happens at most once per address.
* If $p>s$, give the block directly again. There are fewer than $N$ such queries by the sum bound.

After the step, install all $J_t$ edges and their entry correspondences for the next step. The total cost is at most
$$
       NL+Ns+N\log_2 s+3Nb\lceil\log_2 D\rceil .
$$
The decoder obtains $V_L$ from (1). This proves (2).

## A sharper bound for aligned slots

Suppose $\alpha_t=1$, and $\delta_t$ permutes the remaining slots without changing symbols. Assume either the addresses have all entries distinct, or each $\delta_t$ preserves the current block as a set. Call $t$ active at $x$ when $J_t(x)$ changes its current block. If $\delta_t$ brings a later slot into the current block, activity is automatic by distinctness. Otherwise inactivity prescribes $P_t(x)$ by undoing the fixed permutation on $x_{I_t}$.

Every later $J_r$ preserves both $x_{I_t}$ and $P_t(x)$, hence also this activity bit. If $m$ later blocks are active at $x$, its old component at $t$ has at least $2^m$ addresses. Apply any subset of the corresponding $J_r$ in decreasing order of $r$. For two different subsets cancel their common smaller operations, which are bijections. At the smallest differing index the larger operations preserved the original block and its activity. Exactly one of the two outcomes changes that block, proving distinctness.

At each step count one record per active old component. Its value $P_t(x)$ is constant there by (3). Charge the record equally to its addresses. At a fixed address the charges sum to at most $\sum_{m\ge0}2^{-m}=2$, because the numbers of later active blocks are distinct over its active steps. Thus there are at most $2N$ records. Specify the subset of the $LN$ positions occupied by their least representatives, then their block values in order. The subset count is at most $L^{2N}(1+1/L)^{LN}$. This gives the sharper bound
$$
                        O\bigl(N\log(2L)+Nb\log(2D)\bigr) .
$$

## Exceptions at individual addresses

If (1) fails at $e_t$ addresses at boundary $t$, the two expressions for $J_t$ differ at at most $e_{t-1}+e_t$ addresses. Indeed inversion and multiplication by fixed permutations preserve the number of disagreements. Use the first expression to define $J_t$, and omit the edges at disagreements. Both identities (3) apply on all retained edges. Supply an extra $NL$ bits marking omissions and the $P_t$ blocks there explicitly. The component proof works verbatim with these partial edges, so for $U_L$ the additional cost is at most
$$
                       NL+2b\lceil\log_2 D\rceil\sum_t e_t .
$$
If the last reset is also imperfect, mark its exceptional inputs by $N$ bits and give their $V_L$ outputs in $e_L\lceil\log_2 N\rceil$ bits. In the case $b=1$ and $s,D=O(d)$ this still permits $O(Nd/\log(2d))$ total internal exceptions at an exponential cost, provided the last reset is exact.

## Resets on packets

Suppose instead that each class has $Nr$ names in $N$ prescribed packets of size $r$. If the prefixes act on packets and their **induced actions** meet the hypotheses, use (2) on the packets. Once the two final packet permutations are known, all remaining freedom is at most $(r!)^{2N}$, even when the internal maps at earlier times are arbitrary. This adds at most $2Nr\log_2 r$ bits. In particular $r\le 2^{O(d)}$ does not yield an unbounded normalized logarithm by such an imprimitive reset when the packet contribution is also $O(Nrd)$.

[Checks of the two expressions, the decoder and the aligned component count](verify_inverse_prefix_resets.py)
