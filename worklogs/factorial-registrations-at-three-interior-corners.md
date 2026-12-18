# Factorial registrations at three interior corners of a Schreier square

Let $p,q$ be the dart involutions in the [two-diagram construction](one-peripheral-word-between-two-planar-modular-actions.md#two-planar-permutations-of-the-same-face-labels). A registration $F$ commutes with the cusp successor $u$ and replaces $q$ by $q'=FqF^{-1}$. Here $pu^{-1},qu^{-1}$ may have arbitrary cycle lengths. Use the four matchings $1,h,p,x$ with $h=q'p$ and $x=pu^{-1}$. Their six differences are $h,p,x,h^{-1}p=q',h^{-1}x=q'u^{-1},p^{-1}x=u^{-1}$. When $p,q'$ generate free Klein orbits and both diagrams are planar, the group after return filling has the same quadrilateral presentation on the graph of common cusps. Indeed take the two groups $C_2*\mathbb Z$ on $(p,x)$ and $(q',q'u^{-1})$, identifying their copies of $u$. Each planar component stabilizer dies after filling all vertex and face cycles. Collapsing the cyclic edge stabilizers leaves the free group on the cusp graph. The relation $[p,q']=1$ contributes one square per free Klein orbit. This uses the actual vertex-cycle returns on both sides.

## A connected planar construction

Take $6\mid m$, $f=(1\ 2)(3\ 4)\cdots$ and $\rho=(1\ 2\ \dots\ m)$. There are four dart roles for each index. Set

$$p=(e_i\ L_i)(R_i\ M_{fi}),\qquad q=(e_i\ R_i)(L_i\ M_{fi}),$$

where both products run over all $i$. The cusp successor sends $e_i$ to $e_{\rho i}$ and has the $m$ additional cycles $(L_i\ R_i\ M_i)$. Register all three interior roles by $i\mapsto\tau i$, fixing every $e_i$. The new square at $e_i$ has successive darts $e_i,L_i,M_{f\tau i},R_{\tau i}$. The free Klein condition is exactly $\tau f\tau^{-1}=f\tau$, equivalently $f^{-1}\tau f=\tau^2$. Compare $pq'e_i$ and $q'pe_i$; the listed squares then exhaust the darts. Partition the $m/2$ pairs of $f$ into triples. Rotate the three odd sites of each triple and rotate their even mates in reverse order. The joint action with $f$ on each sextuple is regular $S_3$. Distinct partitions give at least

$$\frac{(m/2)!}{6^{m/6}(m/6)!}=\exp((m/3)\log m-O(m))$$

registrations. The plus map is connected and planar. The rotation $pu^{-1}$ acts by $f$ within the $M$ role; on the other three roles its third power induces $f\rho^{-1}$ on the exterior sites. Thus it has $m/2+c(f\rho^{-1})=m+1$ cycles. Indeed $f\rho^{-1}$ fixes one parity and rotates the other in a single cycle. Similarly $qu^{-1}$ acts by $f$ on $L$ and its third power induces $f\rho^{-1}$ on the exterior. Both Euler characteristics are $(m+1)-2m+(m+1)=2$, and the exterior cusp connects to every interior cusp in each diagram. Registration preserves the minus diagram's type. The single exterior cusp spans the two vertices of the common cusp graph. Its first dart roots the entire plus diagram, and $q'e_i$ recovers $\tau i$. Forgetting the root costs at most $4m$ for the named data.

## The full residual group

Contract the exterior edge and name the interior edges $x_i$. The square at $e_i$ reads $x_{f\tau i}=x_i x_{\tau i}$, choosing a consistent edge orientation. On a six-site orbit write $A_j$ for odd names in forward $\tau$ order and $B_j$ for their even mates under $f$, with subscripts modulo three. Then

$$B_j=A_{j-1}A_j,\qquad A_j=B_{j+1}B_j.$$

Eliminating $B_j$ leaves $A_{j+1}A_{j-1}A_j=1$. The three relators are cyclic conjugates. Thus this factor is free of rank two and $B_j=A_{j+1}^{-1}$. Different orbits use disjoint names. The entire filled group is free of rank $m/3$. In particular the bare tables supply the factorial registration gain and no spheres. The [verifier](verify_factorial_three_corner_registrations.py) checks the matchings, planar counts and square words.

## Two tests for adjacent selected cusps

For any function $z$ constant on original Klein squares, the dart function $c(i)=z(i)-z(F^{-1}i)$ has alternating sum zero on every new square. Indeed $z$ is $p$-invariant and $z\circ F^{-1}$ is $q'$-invariant, giving cancellation separately. If $c$ is cuspwise constant it is a cocycle of the new quadrilateral presentation. It vanishes on exterior darts fixed by $F$. If those exterior edges span a connected subgraph then full normal generation forces $c=0$: a coboundary that vanishes along that graph has constant vertex potential.

Relate two selected cusps if darts from both occur in an original square and take transitive closure. Assign a distinct integer to each class on the selected darts and extend over each square, arbitrarily if it misses the selection. If $F$ permutes the selected cusps and fixes the exterior, the resulting $c$ is cuspwise constant. Therefore a successful new registration must preserve each class when the exterior spans and connects. More generally one can impose the same colour on all selected roles of one copy and compute the resulting classes of copy indices. If the original index transports stay in a group with bounded orbits, a successful re-registration cannot move indices between those orbits. These tests apply to internally adjacent cusps as well.

There is a separate obstruction to permitting an entire symmetric group on a patch. Suppose $S=[m]\times J$ consists of selected darts, $m\ge4$, and a 3-transitive group acts diagonally on the copies while fixing the exterior. If every registration satisfies $[p,FqF^{-1}]=1$, every original Klein square has an even number of selected corners. For one selected corner, its diagonally opposite exterior dart $e$ and $pe,qe$ are all fixed by $F$. Commutation would require the interior dart $pqe$ to be fixed by every $F$. For three selected corners let $e$ be the unique exterior one, $pe=(a,j)$ and $qe=(t,i)$. For any $b\ne t,d\ne a$ choose a registration sending $b,t$ to $a,d$. Commutation at $e$ requires $p(d,i)=Fq(b,j)$. The pointwise stabilizer of $b,t$ forces $q(b,j)$ to be exterior or have copy index $b$ or $t$. The first two options make $p(d,i)$ independent of $d$. In the third case $p(d,i)=(d,l)$ and $q(b,j)=(t,l)$ with the same $l$ for all $b\ne t$ by fixing $d$. This contradicts injectivity of $q$. Thus the indicator of $S$ is a mod-two cusp cocycle in the original table, obstructing a successful original registration with connected spanning exterior.
