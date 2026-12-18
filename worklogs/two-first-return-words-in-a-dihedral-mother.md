# Two first-return words in a dihedral mother

Consider the fixed virtually free group

$$G=\langle r,d,a\mid r^4=d^2=a^2=1,\ drd=r^{-1}\rangle=D_8*C_2,$$

where $D_8=\langle r,d\rangle$ has order eight. Let $G^+$ be the index-two kernel sending all three generators to the nonidentity element of $C_2$. Count conjugacy classes $T_n$ of index-$8n$ subgroups $H$ with these properties in the coset action:

* $H\le G^+$, the $D_8$ orbits are regular, and $a$ has no fixed dart.
* $\langle r,a\rangle$ is transitive and $ra$ has $2n+2$ orbits.
* The based first returns of the two words $ra$ and $da$ normally generate $H$.

Then

$$S_N\le4T_{3(N+1)},\qquad T_n\le192n S_{32n}.$$

In particular the unrestricted exponential-versus-superexponential question is equivalent to one for index subgroups of this fixed group and these two fixed words. Every action in the count is imprimitive, with the two parity blocks distinguished up to exchange. Regular dihedral octets prescribe the local packet registrations; these octets need not form blocks for $a$.

## Collapse of the known return system

Use the coset action on a set $X$ of $8n$ darts. Form the bipartite graph $Y$ with vertices the $D_8$ orbits and the $\langle a\rangle$ orbits and one edge per dart between its two orbit vertices. Since both factors act freely on $X$, its fundamental group is $H$. This is the usual subgroup graph for a free product: a word in alternating factors traces a succession of darts at the corresponding orbit vertices. Within each factor orbit the factor element between two specified darts is unique. Reducing adjacent factors and deleting inverse edge traversals give the same based path group; one can also subdivide at the starting dart. Thus $Y$ has $n+4n$ vertices, $8n$ edges and rank $3n+1$.

Before identifying the two squares of each octet, use the $\langle r\rangle$ orbits in place of the $D_8$ orbits to obtain $Y_0$. It is connected by the prescribed transitivity. Its $2n$ square vertices have the $r$-orders and its $4n$ other vertices have degree two with their $a$ exchanges. The face cycles of this permutation map are exactly the $ra$ cycles. By the prescribed count its Euler number is $2n-4n+(2n+2)=2$. Its face words kill all loops in $Y_0$. Equivalently, the edges outside a primal spanning tree are dual to a spanning tree in this connected planar rotation system; remove its leaf face words in succession.

The graph $Y$ is obtained from $Y_0$ by identifying the two $r$-orbits in each $D_8$ orbit. The $ra$ returns are exactly the old face words in this quotient. After filling them the group is free on $n$ generators, one per identification: attach an extra edge joining each square pair and then contract these extra edges. The old filled map is simply connected and the extra graph edges freely generate. The second word $da$ alternately passes across a known $a$ edge and between the two squares of an octet. Its first returns therefore read the signed packet words, with one free letter or its inverse for every $d$ passage. The product of two fixed-point-free involutions has two oppositely directed cycles on each alternating polygon, giving the same relator twice up to inverse and basing. This proves the two-word normal-generation criterion directly in $G$.

## Comparing counts

Apply the [whole four-dart packet transfer](whole-four-dart-packet-registrations-retain-the-unrestricted-count.md) to a sphere face table. Its dual shell rotation is $r$, its edge involution is $a$, and its complete square registration is $d$. The $D_8$ action is regular on every paired pair of squares. All three generators interchange outgoing and incoming darts. The connected known rotation has Euler number two, hence the required number of $ra$ cycles. The signed $da$ returns normally generate by the face-table computation there. The inverse uses only $r,a,d$ and at most four primal vertex-class readings, with no numerical choice of clock. This yields the first comparison.

Conversely, from the coset action choose one parity class as the black darts. Label each $a$-edge by its black dart; there are $m=4n$ sites. The $r$-successor and predecessor of that dart define its two white neighbours $A(i)$ and $C(i)$. The $d$-mate defines $D(i)$. Regular octets give four-dart circuits and whole cyclically reversed square pairings. The $ra$ condition makes the known rotation planar, and the spanning-tree transition construction in the whole-packet transfer supplies a full numerical cycle above both $A$ and $C$. After this numbering we have a passing member of $E_{4n}$ because the two residual signed-word systems coincide. Conversely its named wheel table recovers the three original permutations on darts: $r$ uses $A$ from black and $C^{-1}$ from white, $a$ is the centre exchange, and $d$ uses $D$ from black and $D^{-1}$ from white. Distinct subgroup classes therefore give disjoint sets of named wheel codes, proving $T_n\le E_{4n}\le192n S_{32n}$. Neither comparison requires enumerating possible numerical clocks.

The [direct table check](verify_whole_four_dart_wheel.py) also verifies the dihedral relation, regular octets, the exact $ra$ face count, and the duplication of the $da$ returns on all five input fixtures.
