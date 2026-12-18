# Reducing a registered involution to one cycle test

In the [three-block mother action with extra identifications](identifying-letters-by-the-cube-of-a-mother-generator.md), a linear-size family indexed by **all** fixed-point-free involutions has trivial group presentation after the identifications. For this family the remaining common-prefix condition is exactly
$$
                 c(t\pi)=1+s/2,\qquad t=(0\ 1\ \cdots\ s-1).
$$
Thus precisely the noncrossing matchings pass. The calculation locates the loss of the factorial registration in a single permutation test, even though all the extra identifications merge the required cycles on each of the two sides separately.

## The action

Take $s\ge4$ even and any fixed-point-free involution $\pi$ of its names. Use the [seven-block lift](seven-block-lifts-of-the-twisted-square.md) with $m=12s$ material sites, arranged in banks $A,B,C$ of four sites per name, with slot $j=0,1,2,3$. All subscripts on names are modulo $s$. Let $k$ advance the slots cyclically on $A$ and let $P$ retreat on $B$, both fixing everything else. Put $h=w$. Let $u$ exchange $(p,1)$ with $(p-1,2)$ for every $p$ and let $\pi$ preserve slot coordinates. Define $w$ and $H$ by these disjoint prescriptions.

| Slots | $w$ | Cycles of $H$ |
|---|---|---|
| $j=1,2$, with $i=(p,j)$ | pairs $A_i$ with $A_{ui}$, $B_i$ with $C_i$ | $(A_i,B_{\pi i},C_{\pi ui})$ |
| $j=3$ | exchanges $A_{p3},C_{p3}$ and fixes $B_{p3}$ | $(A_{p3},B_{\pi p,3},C_{p3})$ |
| $j=0$ | exchanges $A_{p0},B_{p0}$ and sends $C_{p0}$ to $C_{\pi p,0}$ | $(A_{p0},B_{\pi p,0},C_{p0})$ |

Then $H^3=1$, $wHw=H^{-1}$ and $HkH^{-1}=P^{-1}$, so the seven-block equation holds. Use $Y,Z,D$ for its lifts and write $C_* = Y^{-1}D$. Define $R$ as the product of the $s$ transpositions
$$
             ((5,A_{p3}),\ (5,C_{\pi p,0})).
$$
The index 5 is the block whose $D$ transport equals $H$.

## The square words and the extra relations

Before imposing the extra identifications, the seven-block square relations reduce to
$$
                    x_{ki}=x_i x_{Hi}x_{wi}^{-1}x_i .
$$
The seven-block word substitutions are identities in an arbitrary group and work for disconnected coefficient orbits. Write $a_i,b_i,c_i$ for the labels on the $H$ triple starting at $A_i$. Since $k$ fixes the second and third sites, their equations are $b_i c_i=x_{wH A_i}$ and $c_i a_i=x_{wH^2 A_i}$.

In slots 1 and 2, putting $j=ui$ gives $c_j=b_i c_i$ and $b_j=c_i a_i$. Using these also with $i,j$ exchanged yields $c_i=a_j^{-1}$ and $b_i=a_i^{-1}a_j$. The $A$ equation gives $a_{ki}=a_i$. In slot 0 write $j=(\pi p,0)$. Now $b_i c_i=a_j$ and $c_i a_i=c_j$, hence $a_j=a_i^{-1}$, $b_i=a_i^{-1}c_i^{-1}$ and the $A$ equation again gives $a_{ki}=a_i$. The first three advances give one letter $a_p$ for all four slots. In slot 3 the $B$ equation gives $c_i=1$ and the $A$ equation gives $b_i=a_p^{-1}$.

Consequently the whole group before identification is free on $s$ letters, two per pair of $\pi$. Explicitly the variables in slot 0 satisfy
$$
                 a_{\pi p}=a_p^{-1},\qquad c_{\pi p,0}=c_{p0}a_p.
$$
All remaining labels have been solved, and the displayed equations leave $a_p,c_{p0}$ free at one representative per pair. Each transposition in $R$ now identifies the letters on its two sites. Since they lie in block 5 this imposes $a_p=c_{\pi p,0}=c_{p0}a_p$. Hence every $c_{p0}=1$ and then every $a_p=1$, for *every* registration.

## The common-prefix condition

Write $Q=C_*RC_*^{-1}$ and $\mu=Y^{-1}Z$. Block 5 maps under $C_*$ into block 3 with transport $H$. Thus $Q$ pairs $(3,B_{p3})$ with $(3,A_{p0})$ at each $p$. The $Y$-cycles through these endpoints are all distinct. Each $R$ transposition joins the $Z$-cycle for the $A$ packet with its own $C$ singleton return, and these joins are independent. Therefore $|YQ|=|Y|+s$ and $|ZR|=|Z|+s$.

The original $\langle Y,Z\rangle$-orbits consist of one large orbit and $s/2$ orbits over the private $C_{p0},C_{\pi p,0}$ pairs. Indeed $u$ joins successive $A$ packets, slot 0 attaches each $B$ packet, and $w$ attaches the other $C$ sites. All these orbits are planar. To check directly, use the seven-block cycle sum. Its length deficit is $2|P|+|w|+|k|+|wk|$, with $|P|=|k|=3s$ and $|w|=11s/2$. The cycles of $wk$ on the $A$ bank with its $B_{p0},C_{p3}$ attachments are two circuits around the numerical ring. The remaining cycles consist of $2s$ pairs $B_i,C_i$ in slots 1 and 2, $s$ singletons $B_{p3}$, and $s/2$ private pairs. Thus $|wk|=17s/2-2$, giving
$$
 c(Y)+c(Z)+c(\mu)-7m=2+s.
$$
The joins above preserve every old $Y$- and $Z$-orbit relation, and $R$ attaches each private orbit to the large one. Hence the enlarged pair $YQ,ZR$ is transitive.

On block 5, $\mu=wk$. Its one circuit through the $A_{p3}$ has first return $p\mapsto p-1$. Indeed from $A_{p3}$ the successive sites are $B_{p0}, A_{p0}, A_{p-1,2}, C_{p-1,3}, A_{p-1,3}$. The other affected circuits are the private pairs. In $\mu R$ the two arrows from $A_{p3}$ reach $C_{p0}$ and then the old successor of $A_{\pi p,3}$. The new first return is $t^{-1}\pi$. Thus this operation replaces $1+s/2$ cycles by $c(t^{-1}\pi)=c(t\pi)$. The equality follows by inversion and cyclic conjugation, since $\pi^2=1$.

The other modification, on the left by $Q^{-1}$, affects disjoint circuits. The first return of $\mu$ on block 3 is $wP^{-1}w$. Its cycle through $A_{p0}$ also contains $B_{p3}$, since their $w$-images are $B_{p0}$ and $B_{p3}$ in the same $P$ packet. Each of the $s$ transpositions therefore splits its own circuit. Combining the counts gives
$$
 c(YQ)+c(ZR)+c((YQ)^{-1}ZR)-7m=1-s/2+c(t\pi).
$$
The enlarged pair admits a common full cycle precisely when this expression is 2. Equivalently $\pi$ is a prefix of $t$ in transposition length, the usual noncrossing condition. There are exactly $\mathrm{Cat}_{s/2}$ such matchings, out of $(s-1)!!$ registrations.

The registration is visible in the action. All dependence of $Y,Z$ on $\pi$ is in the identical private pairs, which can be normalized to a single predetermined matching by a relabelling supported there. The restriction to the unique large orbit stays fixed and transitive. A conjugacy on that orbit is determined by the image of one site, and the $D$ transport from $(5,A_{p3})$ reads $B_{\pi p,3}$ in the same orbit. Only $O(s)$ registrations can therefore be equivalent. In this repair the single cycle test accounts for the factorial-to-Catalan reduction before forgetting the names.
