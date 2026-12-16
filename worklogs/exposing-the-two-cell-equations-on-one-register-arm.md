# Exposing both cell equations on the forward arm

The [renewed register](completely-renewing-a-registered-cell-at-each-visit.md) for an arbitrary visit partition has a native sphere presentation with both cell-update equations exposed in bounded-length forward rows. The register interior no longer occurs in any firing or update equation. The only long terms are the clock, one final full register, and the chosen interval on each return. This arrangement puts every predecessor-reading firing word on the same return arm as its interval, providing a different physical order of occurrences for further reductions.

Keep the notation $D_tR_t$ for the old core and $J_tH_t$ for the new core at visit $t$. The old register outside this core is $U_t$. In the short move let $a$ be the predecessor of $w_t$ immediately before the move. Its two disjoint right transpositions are
\[
             (a,\operatorname{last}(R_t)),\qquad
             (w_t,\operatorname{last}(U_t)).
\]
Make the second swap first on the forward arm. The intermediate state contains $V_t=(U_t,J_t,R_t)$. On the return, undo the second swap first and retain $B_t=(w_t,J_t,R_t)$ there. The full endpoints are unchanged. Keep the split $A_t$ on the forward long move. Keep $K_t=L_t$ or its complementary register suffix on the return long move, independently at each visit. The two choices give the same relation in the presence of $A_t$, as their concatenation reads $A_t$. The schedule is still closed, has the original switch length, and its short moves use the same transpositions. With suffix choices, triviality of the selected group and the full initial circle also give transitivity by the original component-potential test. Select both daughters of the first register split to keep the time clock $T$.

The forward cyclic rows at time $t$ are now
\[
             A_t=(R_tU_tD_t),\qquad V_t=(R_tU_tJ_t),
             \qquad A_{t+1}=(U_tJ_tH_t)\quad(t<d).
\]
They are successive rows with no firing word between them. Use the [word slide](pricing-only-the-interval-between-consecutive-register-visits.md) from $A_t$ to $V_t$ across $R_tU_t$. This exposes the two literal relators $D_th_t,J_th_t$ with one fresh $h_t$ and keeps the whole $V_t$. Its new occurrences are inserted on the predecessor side, leaving the required successor-side adjacency unaltered. For $t<d$ slide from $V_t$ to $A_{t+1}$ across $U_tJ_t$. When $H_t$ is nonempty the two new literal rows are $R_tk_t,H_tk_t$ with one fresh $k_t$. When $H_t$ is empty, $A_{t+1}$ itself is the relator $U_tJ_t$. Every earlier occurrence of this segment in $V_t$ is the immediate predecessor of its occurrence in $A_{t+1}$. Use the [aligned relator erasure](projecting-chord-relations-along-a-spanning-tree-of-pins.md#erasing-an-aligned-copy-of-an-arbitrary-relator) to remove the segment from $V_t$, leaving the literal row $R_t$. The entire $A_{t+1}$ remains available to the next step. Stop after the first slide at the closing time $d$, leaving $V_d$ intact.

Consequently the total number of physical columns is exactly
\[
 |T|+|V_d|+\sum_{t=1}^d(|B_t|+|K_t|+|D_t|+|J_t|+2)
 +\sum_{t<d}\bigl(|R_t|+
       \mathbf1_{\{|H_t|>0\}}(|H_t|+2)\bigr).
\]
In particular it is $O(d+G)+\sum_t |K_t|$ on $G$ blocks. Only $T$, the $B_t$ and their fixed site markings are needed to recover the partition. All of these words are retained literally. This result keeps the predecessor decoder and the complete group presentation, including the terminal case where $R_t$ becomes an actual positive relator.

The [array verifier](verify_swapped_register_arms.py) builds the new intermediate permutations, tests closure, transitivity and total switch length, and carries out both native slides or the terminal erasure in the physical variable rotations. It independently checks the exact size, planarity and marked predecessor inverse, as well as Tietze triviality for the smaller inputs. It passed on all 415 partitions in the seven renewed-register families for each of the prefix, suffix and shorter-daughter policies (1,245 compiled arrays).
