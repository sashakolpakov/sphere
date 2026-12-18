# A positive five-site quartic base admits no unchanged first-coefficient fibre lift

In the [opposite-conjugation action](opposite-conjugations-on-four-quartic-residues.md) take the second coefficient $V=T^{-1}$ full. The five-site example
$$
 P=(2,3,4,1,0),\qquad Q=PT^{-1}=(1,2,3,0,4),\qquad U=(4,3,2,1,0)
$$
in one-line notation passes the full group test. On $5m$ sites suppose the new $P$ descends to this base, the new $V$ is the inverse full successor, and $U$ repeats unchanged in the $m$ consecutive copies. Then a passing lift has $m=1$. The fibre transports of $P$ may be arbitrary permutations.

## Braid words on the fibres

Let $t$ advance the copy number. Name the five fibre transports of $Q$ by $A,B,C,D,E$ in order. All products act on the right. Since $P=QT$ and $Q$ fixes base site 4, the transports of $P$ are $A,B,C,D,Et$. The base special site is 4. Exposure for the full coefficient requires $Q$ to fix the final fine site, so $E$ fixes the final copy.

The short native equations for one full coefficient compare the two positive paths in $P^2=UQ^2$, with the one missing path equation and a grounded letter at the final site. Give the $Q$ arrows arbitrary group updates, keeping $t,U$ pure. On the five base sites the full transport equations are
$$
       AC=E^2,\quad BD=DA,\quad CEt=CD,\quad DB=BC,\quad EtA=AB.       \tag{1}
$$
The omitted fine equation is over base site 0: its two-step $P$ endpoint has base site 4. The grounded update is on the $E$ arrow at the final copy. In the obstruction below every update assignment satisfies even the full equations (1) and has all its $E$ updates zero. [Ordered one-full equations](near-full-coefficients-in-the-opposite-conjugation-test.md#one-full-coefficient-precludes-long-cyclic-fibre-lifts)

The last four equations, both numerically and with updates, are equivalent to
$$
          B=DAD^{-1}=A^{-1}DA,\quad C=B^{-1}DB,\quad E=Dt^{-1},
          \qquad ADA=DAD.
$$
For this braid relation, $J=AD$ and $\Delta=ADA$ satisfy $\Delta^2=J^3=H$, central in $\langle A,D\rangle$. This follows directly from $\Delta A=D\Delta$, $\Delta D=A\Delta$, and $\Delta^2=(AD)^3$. The first equation of (1) is equivalent to
$$
                             H=E^2D^4.                                  \tag{2}
$$
Indeed $ACD^4=ADA^{-1}DAD^3=AD^2AD^2=(AD)^3$, using the braid twice. It follows numerically that $E^2$ commutes with $D,E$, hence also with $t=E^{-1}D$. A permutation commuting with the full $t$ and fixing one site is the identity. Thus $E^2=1$ and $H=D^4$ on the copies.

## Why no fibre orbit can carry a nontrivial braid

First, $A$ must preserve every cycle of $D$. Otherwise assign a binary value $g_i$ constant on each $D$ cycle and different across an $A$ step. Give each $F=A,D$ arrow from $i$ the additive update $g_{iF}-g_i$. The braid holds with updates by telescoping. The $D$ updates vanish, as do those of $E$ and those of $H$ since $H=D^4$ numerically. Thus (2) holds with updates and the ground condition holds. This gives a nonzero character of the native group, contrary to passing.

Fix a $D$ cycle of length $l$. Both $A,D$ commute with $H=D^4$, so they act on its $d=\gcd(4,l)$ orbits inside this cycle. On those $d$ sites the induced $D$ is full and the induced $H$ is the identity. There the two generators $\Delta,J$ satisfy $\Delta^2=J^3=1$. Conversely the two torsion relations give the braid generators $A=J^{-1}\Delta$ and $D=\Delta^{-1}J^2$, with $H=1$, including in lifts with updates.

* For $d=2$, $J$ is the identity. Give its two fixed arrows updates $+1,-1$ over $\mathbb F_3$, and give $\Delta$ zero updates. These satisfy both torsion relations. The total update around the full $D$ cycle is zero, since the sum of the updates of $\Delta^{-1}J^2$ is zero. Change the origins at the two sites to set every $D$ update equal to zero by integration along its cycle. This change preserves the nonzero updates on the $J$ fixed arrows.
* For $d=4$, $\Delta$ has odd sign since $D$ is a four-cycle and $J^2$ is even. The involution $\Delta$ therefore has two fixed sites. Give those two arrows update 1 over $\mathbb F_2$ and give all other $\Delta,J$ arrows zero updates. The torsion relations hold and the total $D$ update is zero. Again set every $D$ update to zero by changing origins. Both fixed-arrow values survive.

In either case some $A$ update is nonzero, since $A,D$ recover $\Delta,J$. Pull these $A,D$ updates back to the original $l$ sites and give them value zero on the other $D$ cycles. Evaluating a word follows the induced $d$-site path, so the full braid holds with updates and all $H$ updates are zero. All $D$ and $E$ updates vanish, giving (2) and the ground condition. We again obtain a nonzero character, excluding $d=2,4$.

Thus $d=1$ on every $D$ cycle. On any such cycle $D^4$ is itself full. The restricted $A$ commutes with $D^4$, hence with $D$. The braid then gives $A=D$. From $D^6=H=D^4$ and odd $l$ we get $l=1$. Consequently $D=1$ everywhere. The permutation $E=t^{-1}$ fixes the final copy by exposure, and fullness of $t$ gives $m=1$.

The three fixed transports used in the argument come from the original five-site table. If one also changes the $U$ arrow at base site 0 by $\beta$, the numerical braid persists but (2) becomes $H=\beta E^2D^4$. The proof above uses $\beta=1$.

## One arbitrary changed arrow still forces identical transports at all five sites

Allow the $U$ arrow at base site 0 to act by any permutation $\beta$ of the copies. The other $U$ arrows remain pure. Every passing lift still has $A=D$ numerically, and every cycle length of $D$ is coprime to six. Thus the only possible fine $P$ acts by the same $D$ at all five base sites. The necessary smaller equations are
$$
                     E=Dt^{-1},\qquad \beta=D^2E^{-2},\qquad oE=o ,
$$
where $o=m-1$.

In (1) the first equation becomes $AC=\beta E^2$, with $\beta$ carrying no updates. Hence numerically $H=\beta E^2D^4$ is central in $\langle A,D\rangle$. The $\langle A,D\rangle$ orbits must equal the $\langle D,H\rangle$ orbits. Otherwise choose site potentials constant on the latter and varying across an $A$ step, as before. The $D,H$ updates vanish, hence so do those of $E=Dt^{-1}$, and all equations with updates hold even at the omitted site.

On a common orbit take the quotient by the cycles of $H$. The numerical $D$ is transitive on these cycles, since $\langle D,H\rangle$ is transitive and $H$ is central. Write $h$ for their number. On the $h$ sites, $\Delta^2=J^3=1$ and $D=\Delta^{-1}J^2$ is full. If $h>1$, we can construct a nonzero character with all $D$ and $H$ updates zero.

Let $f_2,f_3$ count the fixed sites of $\Delta,J$, respectively. The connected rotation map with vertex permutations $\Delta^{-1},J^2$ has one face. If its genus is $g$, then
$$
        2-2g=c(\Delta)+c(J)+1-h,\qquad h=12g-6+3f_2+4f_3 .
$$
For $g>0$, give the arrows of $\Delta,J$ rational updates satisfying their two torsion relations. This space has dimension $2h-c(\Delta)-c(J)$, since the sum around each cycle must be zero. The sum of all $D$ updates is automatically zero too, by $D=\Delta^{-1}J^2$. Requiring all its individual updates to vanish costs at most $h-1$ dimensions. At least $2g$ dimensions remain. For $g=0$, the displayed formula with $h>1$ forces $f_2\ge2$ or $f_3\ge2$. Give two fixed arrows of the corresponding permutation opposite updates in $\mathbb F_2$ or $\mathbb F_3$ and all other arrows zero updates. The torsion relations hold and the full $D$ return has zero total update. Gauge every $D$ arrow to zero. Both nonzero updates on fixed arrows are unchanged. In all cases $A,D$ recover $\Delta,J$, so some $A$ update is nonzero. Pull back from the $h$ sites and extend by zero on the other common orbits. All $H,D,E$ updates vanish, satisfying the $\beta E^2D^4$ identity and the ground condition. This contradicts passing.

Therefore $h=1$ on each common orbit. On it $A,D$ commute with the same full $H$ cycle, hence with each other. Their braid gives $A=D$. Now $H=D^6$ must remain full on each $D$ cycle. This gives the coprimality assertion. The formulas for $B,C,E$ give $A=B=C=D=Et$, so all $P$-transports coincide.

There is also a necessary smaller native test. Impose equality of the lifted $A,D$ updates at each site. In this quotient all four lifted $A,B,C,D$ coincide and the first row reduces to $D^2=\beta E^2$, with $E=Dt^{-1}$. Its missing equation starts at $oD^{-2}$ since the fine endpoint of its two $P$ steps is the final site. The grounded letter is the $E$ update at $o$. This is exactly the one-full native group (4) of the [smaller equations](near-full-coefficients-in-the-opposite-conjugation-test.md#one-full-coefficient-precludes-long-cyclic-fibre-lifts), at degree $m$ with variable $D$. Thus a passing lift must give a trivial smaller native group. The auxiliary clock needs its own evaluation. In the base second-return order $0,1,2,4,3$, write $\gamma=D^{-1}\beta D$. The successive copy updates in $U(P^{-1}UP)V(P^{-1}U^{-1}P)$ are $\beta,\gamma^{-1},\gamma t^{-1},1,1$. The fine second clock therefore requires $\beta t^{-1}$ full. This reduction asserts necessity.

The five sites here are copies inside the four-residue opposite-conjugation model. The resulting ordinary quartic degree is $20m$. The [45-site modular certificate](switching-two-noncrossing-coefficients-on-the-five-residue-braid.md#a-noncyclic-modular-action-with-trivial-filled-stabilizer) uses a different ordinary five-residue base with a five-cycle as its coarse unknown and two further switches across residues. The certificate and the present orbit reduction apply to distinct families.

The verifier reads the smaller grounded words directly inside the fine words and checks the second-return permutation. It tests the local character equations in the two- and four-site cases and on the positive-genus nine-site modular permutation pair. [Direct verifier](verify_five_site_quartic_transport_collapse.py)
