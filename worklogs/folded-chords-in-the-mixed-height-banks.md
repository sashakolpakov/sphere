# Folded chords in the mixed height banks

A factorial family of full roots supports a simultaneous system of $2m$ two-band compressions. Its fundamental group has a Seifert factor. This note counts the subfamily in which the sum of the remaining boundary genera is as large as its first Betti number. A single noncrossing matching on $2m$ specified positions encodes every input attaining that maximum.

Use the [height-clock table](a-hidden-full-root-with-one-height-per-clock-cycle.md), with $b=2m+1$ and $m$ even. Let $\iota$ be any fixed-point-free involution of $[0,m)$, $R(i)=m-1-i$, and $\mu(i)=R(\iota(i))$. Write $L_i=i$, $H_i=m+1+i$, and let the middle address be $m$. The hidden permutation exchanges $L_i$ with $H_{\mu(i)}$ and fixes $m$. It is an involution, so the required clock is full for every one of the $(m-1)!!$ inputs. Its sheet order before taking the square root is
\[
 W,\ E_0,\ O_{\pi(0)},\ E_1,\ O_{\pi(1)},\ldots,E_{b-1},O_{\pi(b-1)}
\]
with $E_j=2j$, $O_j=2j+1$, $W=2b$. The permutation $D$ advances by $b+1$ positions here.

## Native band positions

The following are positions in the frontier of the [primitive filling construction](primitive-filling-certificates-on-the-factorial-full-root-stock.md). First bypass all ports and the identity letters 3 and 7. Equivalently take the boundary circles of the zero-voltage subgraph and use their exterior disks. There are linearly many band traversals in total. Interior regions of that subgraph carry only zero voltage. In the permutation trace the distinguished cycle may be left deleted: upon encountering its rotation $c$ in a skipped flag the next inverse-side step cancels it as $A_0c^{-1}cB_0=A_0B_0$. A starting nonzero flag never belongs to that cycle.

There are two large disks $U,V$. The $(0,2,O_j)$ band, specified by square, slot and sheet, joins $U$ at address $j$ to $V$ at numerical address $\pi(j)$. These addresses increase on $U$ and decrease on $V$. There is a private disk $J_j$ for each paired sheet address. At numerical site $j$ on $U$, two banks of ordinary height ports to $J_j$ enclose the $(0,2)$ band. Joining their two $(2,1)$ copies at $U$ and $J_j$ gives the two-band relation $h_j h_{\pi(j)}=1$, using $h_j$ here for the common height on $E_j,O_j$. Denote that circuit by $P_j$.

Join $J_{L_i}$ to $V$ on $(1,2,E_{L_i})$ and $J_{H_i}$ on the reversed $(1,1,O_{H_{\mu(i)}})$. Choose the first type at the middle site. These edges are a star, so merging its disks needs a single initial collar of linear size. Taking path gauges on the star accounts for its nonempty state words.

There are two systems of closed two-band curves. Write $U_i$ for the odd-sheet return consisting of the forward $(2,3,O_{H_{\mu^2(i)}})$ and reversed $(10,1,O_{L_j})$, where $d=R(\mu(i))$ and $j=\mu^{-1}(d-1)$ for $d>0$. For $d=0$ use $O_m$ on the second band. Write $V_i$ for forward $(2,3,E_{L_{R(i)}})$ and reversed $(10,1,E_{H_i})$. Both turns of a $U_i$ are on $U$ and both turns of a $V_i$ are on the enlarged $V$.

To reproduce the cyclic orders, rebase $U$ at the second-side $(0,2)$ flag. Its one-revolution sheet word is $D^{-1}AKD^2K^{-1}=FK$. On the odd sheets this is the increasing numerical clock with $W$ inserted. The first- and second-side $(2,3)$ positions have sheet prefixes $D^{-1}AK$ and $D^{-1}$, respectively. Thus the two low ends of $U_i$ lie immediately after the numerical $(0,2)$ slots $i$ and $\mu(i)$, in the sense of belonging to their gaps before the next such slot. The high ends are in the reversed gaps by $R\mu R=\mu^{-1}$. Rebase $V$ at first-side $(0,2)$. Its sheet word is $A^{-1}D^{-1}$, conjugate by the lifted $\pi$ to $KF^{-1}$. The $(1,2)$ star arm has prefix $A^{-1}$ and the reverse $(1,1)$ arm has prefix $A^{-1}D^{-1}$. Consequently the $J_{L_i}$ wedge occurs just after the $V$ macro at $H_i$ in decreasing order, and $J_{H_i}$ just before that at $L_i$.

For each pair select a tail $a$ and let $t=\iota(a)$ be its head. Take
\[
                      P_{L_a},\ P_{H_{\mu(t)}},\ V_a,\ U_t .
\]
All these curves are mutually disjoint. In the two reversed banks the $U$ arcs form a nested matching, as do the $V$ arcs on their separate disk. At a private low circuit $P_{L_i}$ the obstructed turns belong exactly to $U_i$ and $V_{\iota(i)}$. At the high circuit $P_{H_{\mu(i)}}$ they belong to $U_{\iota(i)}$ and $V_i$. In each case the private turn meets the named arc once. The two choices at different involution pairs therefore never conflict.

## The group

Put $a_i=h_{L_i}$, $b_i=h_{H_i}$. Each selected private circuit gives $b_{\mu(i)}=a_i^{-1}$. Write $u_i=z_{E_{L_i}}$. The original relation $z_{iD}=h_{iD}^{-1}z_i^{-1}$ now gives $a_i u_i=T$ independent of $i$, where $T=z_W h_m$. It also gives $z_{O_{L_i}}=T^{-1}$ and $z_{O_{H_{\mu(i)}}}=T a_{\mu^{-1}(i)}^{-1}$. These formulas include the middle wrap $E_m,W,O_m,E_{L_0}$. Substitution into either $U_i$ or $V_i$ gives the same cyclic relation $a_{\iota(i)}a_i=T^2$, up to inversion and cyclic change of starting point. The reversed member of each pair gives $a_i a_{\iota(i)}=T^2$. Eliminating one letter per pair gives precisely
\[
 F(h_m)*\langle T,x_1,\ldots,x_s\mid [T^2,x_j]=1,\ 1\le j\le s\rangle,\qquad s=m/2 .
\]
The free factor comes from retaining the middle height separately from $T$. In particular the first Betti number is $s+2$.

## The boundary-genus constraint

Work over $\mathbb F_2$. Let $G$ denote the sum of genera of the compressed boundary. The original sum is $2m+2$ for a handlebody-rank chart, as may be checked by Euler on the disk rotations. Compressing disjoint curves subtracts the rank of their span in boundary homology. For each selected quartet the pairing with its opposite, unused quartet has rank two. In display order its first two rows both pair with the two opposite returns, and the last two rows both pair with the two opposite private circuits. Different pairs are orthogonal. Its kernel on the formal four generators is generated by
\[
 A_a=P_{L_a}+P_{H_{\mu(t)}},\qquad B_a=V_a+U_t .
\]
Consequently the total homological rank is $2s+\dim\langle A_a,B_a\rangle$.

For each $k$ let $\eta_k$ traverse the $(0,2,O_{L_k})$ band and return on the singleton band of that type. Intersection in a disk is interleaving of the four ends. The private intervals give $\langle P_{L_i},\eta_k\rangle=[i=k]$, $\langle P_{H_{\mu(i)}},\eta_k\rangle=0$. In the two return banks the positions above give
\[
 \langle U_i,\eta_k\rangle=[i<k]+[\mu(i)<k],\qquad
 \langle V_i,\eta_k\rangle=[i<\iota(k)]+[\mu(i)<\iota(k)].
\]
In particular the $A_a$ are independent by the tail probes, and every head probe annihilates all of them. If $G=s+2$, every $B_a$ must lie in their span. With $l$ another tail and $k=\iota(l)$, this forces
\[
           0=\langle B_a,\eta_k\rangle
             =[a<l]+[R(t)<l]+[t<k]+[R(a)<k].
\]
On a circle with $2m$ fixed positions draw one chord $(2a,2R(t)+1)$ for each selected tail. For different tails the right-hand side is exactly the crossing indicator of their two chords. Doubling the slots handles all reflected endpoint coincidences by the stated strict inequalities. The chords are therefore noncrossing at maximal genus. Marking occupied ends and specifying a noncrossing matching costs $O(m)$ bits. Each odd endpoint recovers the reflected head of its even partner. Thus **at most $\exp(O(m))$ indexed inputs attain the maximal boundary profile**. More generally their crossing matrix is the pairing of the $B_a$ with the head probes, so its rank is at most $s+2-G$.

The complete inventories for $m=4,6,8,10$ are respectively $3/3,\ 11/15,\ 49/105,\ 246/945$. The numerators count inputs with at least one choice attaining $G=s+2$. At $m=6$ the pairing $(02)(14)(35)$ has four of eight choices with three tori and one genus-two component. Its four other choices have one torus and one genus-two component.

[Verifier for the two-circle orders, probe identities, binary homology and optional literal cuts](verify_mixed_returns_on_the_crossed_height_banks.py)
