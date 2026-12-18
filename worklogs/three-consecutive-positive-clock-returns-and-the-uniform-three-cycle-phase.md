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

## Phase 1 on the cubic packet factorizations

For uniform phase 0 the full native clock fails: its six-slot table preserves the two separate nonempty layers $A_1,A_2$. At uniform phase 1 the six roles lie on a single cycle. Write $a=P,b=TP$ as above. Starting on $A_0$, the first return follows
\[
 A_0,\ A_1,\ A_2,\ B_0,\ B_2,\ B_1,\ A_0 .
\]
Its packet permutation is $T^{-1}a^{-2}b^2=a b^{-1}a^{-2}b^2$. On the $B$ shore of the other clock the fixed phase of the local reflection is 0. It contributes $c(a)$ cycles. The two other phases, 1 and 2, give first return $T^{-2} a^{-2}$ to phase 2. Its cycle count equals $c(T^2a^2)=c(b a^{-1}b a)$ by inversion and cyclic conjugacy.

Now assume that $a^3=b^3=1$. The full-clock test above is just fullness of $(a b^{-1})^2=T^{-2}$, automatic at odd $k$. Every $b$-cycle of length three gives three cycles on the $A$ shore and each fixed point gives one, so that shore contributes $k$. Consequently the other gate reduces exactly to
\[
                     c(b_0 b_1)=k+1-c(a),\qquad b_j=a^{-j} b a^j .
\]
The group $L=\langle b_0,b_1,b_2\rangle$ is normal of index at most three in the transitive group $\langle a,b\rangle$. Its orbit count $t$ is at most three. Conjugation by $a$ permutes these orbits transitively, so if $a$ has any fixed point then $t=1$.

Let $o$ be the number of orbits of $\langle b_0,b_1\rangle$ and $G$ the genus sum of its bipartite rotation maps with steps $b_0,b_1$. Each map has one edge per site in its orbit. The pair $b_1,b_2$ gives the same $o,G$ by conjugacy. Euler's formula for the first pair and the gate give
\[
                       2G=2o+c(a)-2c(b)-1 .
\]
Make a new graph with one vertex per orbit of either pair and one edge per $b_1$-cycle, joining its containing orbits on the two shores. Its joint components are exactly the $L$-orbits. Therefore its graph rank $R$ satisfies
\[
        R=c(b)-2o+t,\qquad
        2G+R=c(a)-c(b)+t-1
             =\frac{2(f_a-f_b)}3+t-1 ,
\]
where $f_a,f_b$ are the fixed-point counts. In particular for the fixed-point-free cubic dessin stock $2G+R\le2$.

To count, draw the maps of the two pair families separately, distinguishing their vertex types, and add a marked connector between the two vertices representing the same $b_1$-cycle in the two families. Choose a spanning forest of the component-connecting graph. Installing those connectors joins different rotation components and leaves total genus $2G$ in at most three components. Record the $R$ remaining connectors as paired loose ends. Rooted maps of total genus $2G$ and $O(k)$ edges have an $\exp(O(k))(4G)!$ code by the marked primal and dual tree argument. The omitted connectors cost at most $\exp(O(k))R!$. The cyclic identification of the two copies of each shared $b_1$-orbit has at most three phases because every $b_1$-cycle has length 1 or 3. This recovers $b_0,b_1,b_2$ up to simultaneous relabelling. The possible $a$ conjugating these three in the prescribed order form a subset of one coset of their common centralizer. A commuting permutation is specified by the image of one site per $L$-orbit, so there are at most $k^3$ choices. Finally $T=ba^{-1}$ and one origin restore the numerical labels.

Thus only exponentially many fixed-point-free cubic registrations satisfy the two cycle gates at uniform phase 1. The same bound holds when $f_a-f_b=O(k/\log(k+1))$, since the displayed identity then gives $4G+R=O(k/\log(k+1))$. This count uses the cycle gates before imposing any further stabilizer relations.
