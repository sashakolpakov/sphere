# Involutions and free state generators in the moving-seam clock

Take an odd number $b$ of numerical addresses and an arbitrary full cycle $Q$ on them. Write $P=Q^{-1}$, $S=Q^2$ and $C(j)=j+1\bmod b$. Use the $3b$ sheets $E_j,O_j,W_j$ in this numerical order, with $F$ their successor. The permutation $V$ fixes the first two types and sends $W_j$ to $W_{C^{-1}(Sj)}$. The height permutation $K$ exchanges $E_j,O_j$ and fixes $W_j$. In the following products of address permutations act on the right. The square root $D$ and the fourth phase $A$ are given by

$$
 E_j D=W_{Pj},\qquad W_{Pj}D=O_j,\qquad O_jD=E_{Qj},\qquad A=DV^{-1}K .
$$

Direct substitution gives $D^2=VF$ and $D^{-1}AKD^2=F$. The adjacent $K$-pairs are noncrossing, and $V$ commutes with $K$, so the restored charts are plane by the [height-clock criterion](a-hidden-full-root-with-one-height-per-clock-cycle.md). The rooted numerical $F$-order reads the input $Q$ from $D$. This gives $(b-1)!$ rooted actions on $3b$ sheets.

## The simultaneous stationary caps

In the fifteen-square frontier keep the height band in square 2, slot 1. Index its two darts by the sheet $x$ of its height, so their raw square sheet is $xA^{-1}$. Denote the dart of positive height voltage by $+_x$ and its opposite by $-_x$. When the other positions along a disk are skipped, the successive height darts are

$$
 +_x\longmapsto-_{xD^{-1}A},\qquad
 -_x\longmapsto+_{xKD^2K^{-1}} .
$$

These two fixed base walks are obtained by tracing the square matchings and ordinary rotations. The address words on the *raw* square sheets are $AD^{-1}$ and $AKD^2K^{-1}A^{-1}$, respectively. Changing to height-sheet coordinates conjugates those words as displayed. [Literal first-return trace](verify_private_triple_height_ribbon.py)

Here $D^{-1}A=V^{-1}K$. Thus $+_{E_j}$ is followed by $-_{O_j}$, and $+_{O_j}$ by $-_{E_j}$. The two-band curve $(+_{E_j},+_{O_j})$ pairs consecutive height slots at both of its turns. Across all $j$ their ports are distinct, so these turns are simultaneously noncrossing even before any of the remaining positions are removed. Attach them all at linear cost. They give precisely $e_j^2=1$ for $e_j=h_{E_j}=h_{O_j}$.

## The exact remaining group

Write $t_j=h_{W_j}$ and $p_j=e_j z_{E_j}$, where the $z$ are the native states. The three consecutive $D$-equations $z_{iD}=h_{iD}^{-1}z_i^{-1}$ give

$$
 z_{E_j}=e_j p_j,\qquad z_{W_{Pj}}=p_{Qj}e_j,\qquad
 z_{O_j}=p_{Qj}^{-1},\qquad t_{Pj}=p_j^{-1}p_{Qj}^{-1}.
$$

All four substitutions reverse. They solve every moving height and every state, and the assignment satisfies all the state equations for arbitrary involutions $e_j$ and arbitrary elements $p_j$. The group is therefore a free product of $b$ groups of order two with a free group of rank $b$. Every original ordinary letter now has bounded word length, uniformly throughout the factorial stock.

## The two physical positions of a free state

At sheet $O_{Pj}$ square 8 has ordinary state $z_{O_{Pj}}=p_j^{-1}$. Its two exceptional slots have numerical register addresses $E_j$ and $O_{Pj}$, because their inverse address transports are $D$ and $V$, respectively. Thus pinning $p_j=1$ puts both of those slots on one actual lift of the root exceptional edge. With $p_j$ an involution, the two slots instead have a common opposite exceptional edge in the two rooted square lifts. Each index for which a unit or independent involution has actually been imposed can therefore retain the directed step $Pj\to j$. [Proof of the two-slot reading](two-exceptional-slots-register-the-square-petal-cover.md)

For the literal two-band tests the checker cuts simultaneously at the stationary caps and reads the inherited ordinary band positions on the two largest disks. In the tested charts, orienting a pure state band from the larger disk to the other gives the following numerical positions. On the larger disk name the gap ending at its next square-0 slot-2 $W$ marker. On the second use its next square-0 slot-2 $O$ marker.

| Word on the band | Larger disk | Second disk |
| --- | --- | --- |
| $p_j$ | $j$ | $Pj$ |
| $p_j^{-1}$ | $Pj$ | $j-1$ |

Consequently a length-two square relation formed by one band of each kind and carrying $p_j^2$ turns between $Pj$ and $j$ on the first disk and between $Pj$ and $j-1$ on the second. On any chart with this lane table, disjoint direct bigons force the chosen chords on the first disk to be noncrossing whenever their four gap addresses are distinct. The state presentation and the two numerical exceptional slots above hold at all widths. The finite lane check covers all full $Q$ through $b=5$ and 36 further full cycles at $b=7,9,13$. [Moving-seam verifier](verify_involutions_and_free_states_of_the_moving_seam.py)
