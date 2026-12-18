# Two root registrations in the seven-block equation

Use the fixed-coefficient [seven-block equation and its filled-stabilizer presentation](seven-block-lifts-of-the-twisted-square.md). Thus the unknown is a permutation $H$, and the coefficient tuple is $P,h,w,k$. Two ways of varying the root between repeated packets have the following exact restrictions.

## Involutive roots over dihedral packets

Fix involutions $P,Z$, put $w=P$, $T=PZP$, and $k=Th$. Restrict to $H^2=1$. Then the seven-block equation is equivalent to
$$
                       g^2=P g Z,\qquad g=HP .
$$
Indeed $HPH=PH T$ after cancelling $h$. Multiplication on the right by $P$ gives the stated equation. In particular $g^3=PZ$, since $HP=g$, $P g P=g^{-1}$ and $g^2=P g Z$.

Let $q$ be the number of joint $P,Z$ orbits on the $m$ sites. Whatever the permutation $h$, if the coefficients are transitive, their total length in the seven-block sphere test is at least
$$
                          2m-2+2(q-1).
$$
In fact the total is $|P|+2|h|+|Th|+|ZPh|$. At $h=1$ this is $2(m-q)$: in every component the two matchings form an alternating path, an alternating cycle, or a singleton, and $|P|+|Z|+|ZP|$ equals twice the component size minus two. Take a minimal transposition factorization of $h$. Grow the join of the old joint orbit partition with the transpositions used so far. Exactly $q-1$ transpositions join different current parts because $P,Z,h$ are transitive. Each of these increases both product lengths by one as their cycles are still inside the old parts of the join. Each other transposition decreases either length by at most one. The term $2|h|$ pays for all such decreases. This proves the estimate.

Hence $q=1$ is necessary. Then $PZ$ has at most two cycles. Its centralizer has order at most $2m^2$ by choosing the images and phases of the cycles. Since $g$ commutes with its cube, at most $2m^2$ choices of $H$ survive even before checking the group. This also treats noncommuting seam permutations $h$.

## Cube roots and two banks

There is a different substitution with factorially many roots of the permutation equation on fixed coefficients. In this substitution the relevant packet variables survive in the group. Let $s$ be even and fix two fixed-point-free involutions $u,v$ on its names. Give each bank $A,B,C$ sites $(i,0),(i,1)$, for $6s$ sites altogether. Let $k_0$ exchange the two sites of each $A$ packet and $P$ exchange those of each $B$ packet. Elsewhere each is the identity. Put $h=w$, where the involution $w$ is as follows.

* On column zero it pairs $A_{i0}$ with $A_{ui,0}$ and $B_{i0}$ with $C_{i0}$.
* On column one it pairs $B_{i1}$ with $B_{vi,1}$ and $A_{i1}$ with $C_{i1}$.

For every packet permutation $\pi$ define $H$ by the following triples, with $j=\pi^{-1}v\pi i$ in the second line:
$$
 (A_{i0},B_{\pi i,0},C_{\pi ui,0}),\qquad
 (A_{i1},B_{\pi i,1},C_{j1}).
$$
Then $H^3=1$, $wHw=H^{-1}$, and $Hk_0H^{-1}=P^{-1}$. Consequently $H w H^{-1}wH^2=H=PHk_0$, and $J=w$. The $s!$ named solutions differ on the fixed $A$ bank.

In the displayed family the filled word system has a free quotient of rank $s$, even without using the disconnection of the coefficient group. For freely independent $y_i$ assign the site labels as follows:
$$
\begin{array}{lll}
 x_{A_{i0}}=y_i,&x_{B_{\pi i,0}}=y_i^{-1}y_{ui},&x_{C_{\pi ui,0}}=y_{ui}^{-1},\\
 x_{A_{i1}}=y_i,&x_{B_{\pi i,1}}=y_j^{-1},&x_{C_{j1}}=y_j y_i^{-1}.
\end{array}
$$
These satisfy $x_{k_0 z}=x_z$ and $x_zx_{Hz}=x_{wz}$ at all sites $z$. For example the three products along a column-zero triple are $y_{ui},y_i^{-1},y_{ui}^{-1}y_i$. Along a column-one triple they are $y_i y_j^{-1},y_i^{-1},y_j$. These are precisely the labels of the corresponding $w$-images. Substitution gives every group relation. The $A$ sites map onto all $y_i$.

Now change the coefficients to $h'=wt$, $k'=k_0 e$ with $e=HtH^{-1}$. Keep the choices of $H$ inducing the same $e$, so the new coefficients remain fixed. Every such $H$ still solves the equation: $H w H^{-1}w t H^2=H^2 t H^2=H e=PHk_0e$. In the lifted group $J=we$ and $wJ=e$. Under the assignments above the only additional requirements are
$$
                            x_{wz}=x_{wez}.
$$
One cycle of $e$ requires at most its length minus one relations on the $y_i$, so a quotient of the new abelianization has rank at least $s-|t|$. Connecting the construction by changing a bounded number of arrows leaves a linear rank in this synchronized modification.

If $t$ acts only on $A$, the surviving quotient is explicitly free on the orbits of $\langle k_0,t\rangle$ on $A$. Indeed $x_{wB_{\pi i,\epsilon}}=y_i^{-1}$ for both columns. A seam between $A_{i,\epsilon}$ and $A_{i',\epsilon'}$ therefore just equates $y_i$ and $y_{i'}$. If only $d$ such orbit variables survive, there are at most $(2s)^d$ possible $H$ for the fixed coefficients. The map $H:A\to B$ intertwines $k_0,t$ with $P,e$ so the image of one chosen site in each orbit determines all its values, and these give $\pi$. In particular this method of bringing the free quotient to bounded rank also brings the count of possible roots down to a polynomial.
