# Realizing selected permutation cycles at their total word length

Let $V_0,\dots,V_{k-1}$ be a fixed list of permutations on $m$ names, with subscripts cyclic, $k\ge2$. Write $|p|=m-c(p)$ for transposition length and $c(p)$ for the number of cycles. Assume that the permutations $d_h=V_{h+1}^{-1}V_h$ generate a transitive group and satisfy
$$
                              \sum_h |d_h|=2(m-1).
$$
The list is shared by the whole family below. It can be long, and it can revisit a permutation.

For each input $T\in S_m$, take every cycle of $TV_0$. From the other permutations $TV_h$ take any selection of whole cycles, allowed to depend on $T$. Read each retained cycle $(i_1\,\dots\,i_\ell)$ as the positive relator $a_{i_1}\cdots a_{i_\ell}$. Let $B$ be the sum of the retained cycle lengths, including the $m$ occurrences from the first permutation. For $B\ge3$, there is a transitive six-word action on $5B$ sheets whose full stabilizer quotient is
$$
                  \langle a_1,\ldots,a_m\mid
                       \text{the retained cycle words}\rangle .
$$
In particular a trivial presentation gives an unmarked sphere with exactly $10B$ tetrahedra. A cycle costs its length before free reduction or substitution of other relations. Omitted cycles cost no sheets.

If $M_B$ distinct inputs $T$ have successful selections of total length exactly $B$, then
$$
             S_{10B}\ \ge\ \frac{M_B}{48B\,m\binom{B}{m}}.             \tag{1}
$$
Only one successful selection per input is needed. This is a lower bound for distinct triangulations even when two inputs use different subsets of the list.

## One cyclic order for every input

Use $km$ occurrences $(i,h)$. Define $r(i,h)=(i,h+1)$ and $f(i,h)=(TV_h(i),h)$. The conjugate $s=f^{-1}rf$ sends $(i,h)$ to $(d_h(i),h+1)$, so $r,s$ are independent of $T$. The group they generate is transitive. In fact $r^{-1}s$ applies $d_h$ on layer $h$ and powers of $r$ transport these moves to any common layer. The permutations $r,s$ each have $m$ cycles, and the length condition gives
$$
                         c(r)+c(s)+c(r^{-1}s)=km+2.
$$

There is a full cycle $\beta$ in which both $r$ and $s$ are noncrossing with their given cyclic orientations. To construct it, begin at $p=r$. While $p$ has more than one cycle, some cycle of $p^{-1}s$ meets two cycles of $p$. Otherwise $s$ preserves each $p$-cycle, contradicting transitivity. Right-multiply $p$ by a transposition between two such sites in the same $p^{-1}s$-cycle. This joins two cycles of $p$ and splits one cycle of $p^{-1}s$. Transitivity with $s$ persists because the cycles of the new $p$ coarsen those of the old one. After $m-1$ steps the resulting full cycle $\beta$ satisfies
$$
            |r|+|r^{-1}\beta|=km-1,\qquad
            |s|+|s^{-1}\beta|=km-1,
$$
where lengths here are on $km$ sites. These are the two noncrossing permutation criteria. Fix one such $\beta$ before choosing $T$.

## Deleting occurrences before building the action

Let $J$ be the retained sites. It is invariant under $f$ because entire cycles were chosen. Denote by $r_J$ the first return of $r$ to $J$, equivalently erasing deleted sites from every cycle. Since the first layer is retained, $r_J$ still has one cycle for each of the $m$ names. Put $f_J=f|_J$. Taking first returns commutes with this conjugation, so the first return of $s$ is $f_J^{-1}r_J f_J$. Deletion preserves the noncrossing property and the oriented cyclic orders in the restriction of $\beta$ to $J$.

Use the [one-bank rewiring construction](rewiring-one-bank-of-the-factorial-action.md#the-full-group) with $B=|J|$ columns enumerated in that restricted order. On the column sites denoted $b_i$ there, use $u=r_J$. Fix all the interleaved $a_i$ sites. Both required cycle equalities hold because $r_J$ and $f_J^{-1}r_J f_J$ are noncrossing in this same order. The auxiliary fixed sites pin only their own generators. The other generators are the $m$ cycles of $r_J$, and the relators are precisely the cycles of $f_J$, read in reverse. Inverting all generator names and inverting each whole relator converts this into the forward presentation displayed above.

For the inverse, the one-bank proof gives at most $48B$ readings of an unmarked sphere as the numbered pair $(u,f_J)$. Mark the $m$ first-layer columns among the $B$. The circular order on those columns is the restriction of the fixed $\beta$ to layer zero, independently of which other columns were deleted. Naming one starting column in at most $m$ ways supplies all the names on that layer. There $f_J$ reads $TV_0$, which determines $T$. This proves (1).

In particular, if $\exp(\Omega(m\log m))$ inputs of one fixed list at each $m$ admit certificates of total retained length at most $L=o(m\log m)$, (1) gives superexponential sphere growth along a subsequence. To see this, choose the most frequent $B\le L$, losing at most $L$ in the input count. The marking denominator has logarithm $O(B+\log L)$, so $\log S_{10B}/(10B)$ diverges. The number of snapshots $k$ does not enter this estimate. The proof does not give that many successful inputs.

## A list that accepts every cyclic ordering

Fix any tree on the $m$ names and order its edges. Starting at the identity, visit its edge transpositions one at a time, returning to the identity after each. This list has the required length $2(m-1)$ and is transitive. Every one of the $(m-1)!$ full cycles $T$ has a successful selection. Its exact retained size is
$$
              B(T)=m+\sum_{\{i,j\}\text{ in the tree}}
                                  \operatorname{dist}_T(i,j),
$$
where the distance is the shorter of the two arc lengths in the cyclic order $T$.

Keep the first full word and, for transposition $(i\,j)$, the shorter of the two cycles of $T(i\,j)$. Those cycles read the two complementary intervals $(i,j]$ and $(j,i]$ around $T$, up to choice of start. With the full word imposed, write $h_i$ for the prefix ending at $i$ from a common base. Either interval relator says $h_i=h_j$. The tree equates all the prefixes, which kills every letter, in the group itself.

This formula also quantifies its limitation. With $B(T)-m\le D$, the signs and positive lengths of the tree-edge offsets in the $T$-order determine the cyclic position of every name from one root. Thus at most $2^{m-1}\binom{D}{m-1}$ such orders occur. In particular these interval certificates by themselves yield at most exponentially many inputs in their retained size. Other lists can impose words that do not reduce to pairwise prefix equalities.
