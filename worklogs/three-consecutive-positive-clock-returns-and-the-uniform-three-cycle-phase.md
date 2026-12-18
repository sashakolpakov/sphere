# Three consecutive positive clock returns for an arbitrary permutation

Let $T$ be a full cycle on $k$ sites and $P$ any permutation. Put $a=P$, $b=TP$, and give site $i$ one free letter $x_i$. Impose the three positive cycle systems
\[
                         W(P;x),\quad W(TP;x),\quad W(T^2P;x).
\]
At most $\exp(O(k))$ permutations $P$ leave finite abelianization, and all of those three-system groups are trivial. This applies in particular as a necessary rational flow test at uniform phase 2 in the [three-cycle square-root packets](variable-phases-on-paired-three-cycles-of-the-nonlinear-clock.md), without assuming $P$ is an involution.

## Gauge and the displaced return

Consider the graph on the sites with positive arrows $i\to ai$ and $i\to bi$. Fill all the $a$ and $b$ circles. Replacing each filled circle by a star, then suppressing the site junction, yields the bipartite graph $\Gamma$ with vertices the cycles of $a,b$ and one edge per site. The graph is connected because $ba^{-1}=T$.

Give the two arrows leaving any site the same weight $x_i$. Their circle constraints are exactly the first two systems. In additive rational weights this identifies their solutions with $H^1(\Gamma;\mathbb Q)$. In fact take any cocycle on the filled arrow graph, giving weights $u_i,v_i$ to the two arrows from $i$. A site gauge with
\[
                        z_{bi}-z_{ai}=u_i-v_i
\]
makes their adjusted weights equal. These equations are solvable around the full cycle $ba^{-1}$ because the sum of the right sides is zero by the filled circles. The gauge is unique up to a global constant. The only exact cocycle with equal outgoing weights has zero weights, again by fullness of $ba^{-1}$.

For the third system use $T^2P=b a^{-1} b$. Its path started at $i$ takes a $b$ step, a reverse $a$ step, and a $b$ step. It reads
\[
                      x_i x_{a^{-1}bi}^{-1}x_{a^{-1}bi}=x_i .
\]
Cyclically starting the resulting closed walk at the black turn, it alternates an $a^{-1}$ turn at a black vertex and a $b^2$ turn at a white vertex. Hence these are precisely the face circuits of the split rotation $(a^{-1},b^2)$ on $\Gamma$. The orientation convention is to follow a directed black-to-white edge, then take the indicated white successor, then the indicated black successor on returning.

Exactly as in the [split-rotation rank calculation](the-two-step-clock-matching-presentation-is-a-split-rotation.md), let $c$ be the number of old vertices, $c'$ the number after splitting the even $b$-cycles, $d'$ the new component count and $g'$ the total rotation genus. The residual rational rank is $2g'+c'-c+1-d'$. For a zero rank the split map is planar, and its face circuits normally generate the whole graph group since vertex reidentifications join different components in tree order. Apply this to the equal outgoing arrow weights in any group: all closed walks in the filled arrow graph now read the unit, so after basing they have the form $x_i=z_i^{-1}z_{ai}=z_i^{-1}z_{bi}$. This forces all $z_i$ equal and all $x_i=1$.

For counting, add a marked connector between the two halves of each split white vertex, preserving each planar rotation. These connectors join components as a tree. The resulting rooted planar map with $O(k)$ edges, types and connectors has exponential inventory. It recovers $a^{-1}$ on the black vertices and $b^2$ on the split white vertices. The possible square-root interleavings on the marked equal-length pairs cost at most exponentially many choices altogether. Then $T=ba^{-1}$ recovers all names up to the choice of an origin. At rank $r$ the marked primal and dual tree code in the preceding reference similarly gives at most $\exp(O(k))r!$ possibilities.

## Uniform phase 2 on the triple packets

Use additive weights $x_i$ on every $A_i\to B_{Pi}$ crossing in the packet square root, and $-x_i$ on every return $B_{Pi}\to A_i$, independently of phase. All other steps are neutral, so $r^2$ and $E$ are neutral. The single full $a$ return of the native two-clock program has zero total charge, as in the [square-root flow construction](the-flow-quotient-of-permutation-square-root-registrations.md). Every independent solution gives an independent rational character on the native stabilizer since the full neutral $b$-clock supplies based access to every charged arrow. Here the letters $a,b$ in the preceding graph calculation stand for $P,TP$ and are separate from these native clocks.

At uniform $\phi=2$ the $A$ return advances by $TP$ and adds $2$ to the triple phase. Its equations over the rationals are the $W(TP;x)$ orbit sums, with a possible nonzero factor of three. In the $B$ table the map $K$ applies $P^{-1}$ and the reflection $s\mapsto1-s$. Exchanging phases 0 and 1 on each $P$-orbit yields one doubled negative orbit sum or two ordinary negative sums. Over the rationals these give exactly $W(P;x)$. Phase 2 is fixed by the reflection. Its successor is $T^{-2}P^{-1}$ with weight $-x_{P^{-1}i}$. Setting $j=P^{-1}i$ gives $P^{-1}T^{-2}$ on $j$, and reading its inverse cycles gives the sums $W(T^2P;x)$. Therefore the fully unrestricted uniform-phase packet has at least the rank computed above and only exponentially many registrations can give finite stabilizers.
