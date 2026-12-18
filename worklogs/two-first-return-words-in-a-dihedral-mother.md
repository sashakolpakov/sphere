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

## The parity subgroup and a single moving permutation

There is a form with two commuting involutions fixed once on numerical quartets. Inside $G^+$ put $s=rd$, $w=r^{-1}d$ and $t=da$. Then

$$G^+=\langle s,w\mid s^2=w^2=[s,w]=1\rangle*\langle t\rangle=V_4*\mathbf Z.$$

For example the index-two cover of the free-product graph has one $V_4$ vertex group, one trivial vertex group and two edges between them, both with trivial group. The one free stable letter is $da$. The finite vertex group is generated by $s,w$, its third involution being $sw=r^2$. Equivalently Reidemeister–Schreier with transversal $1,a$ gives this presentation.

Restrict to the $4n$ black sites and fix the regular $V_4$ action on $n$ quartets. The moving permutation is $t$. Passing to the two parity classes splits the original $da$ returns into those of $t$ and of its inverse, since $ata=t^{-1}$. The $ra$ returns split into those of $st=ra$ and of $(wt)^{-1}=ar$. The subgroup $\langle r,a\rangle\cap G^+$ is generated by $ra,r^{-1}a$: these are the two consecutive even-letter turns apart from $r^2=(ra)(r^{-1}a)^{-1}$ and their inverses. Hence the known plane condition in this single-permutation form is exactly

$$\langle st,wt\rangle\text{ transitive},\qquad c(st)+c(wt)=2n+2.$$

The relative permutation $(st)(wt)^{-1}=sw$ pairs the $4n$ sites into $2n$ edges. The cycle equality is precisely the Euler equality for the connected bipartite incidence map for $st,wt$, equivalently the vertex/face Euler equality for the ordinary plane map with edge involution $sw$ and one of its full vertex rotations.

The graph of the flag stabilizer has one vertex per quartet and, for each site $i$, one arrow $e_i$ from its quartet to the quartet of $t(i)$. Inside a quartet the finite $V_4$ action has trivial stabilizers. The graph is connected and its fundamental group is free of rank $4n-n+1=3n+1$. Read one positively oriented cycle word for each cycle of $t,st,wt$, using $e_i$ at site $i$. These are closed paths because $s,w$ act within quartets. Collapse any spanning tree, thereby setting its $n-1$ arrows to one. Normal generation in $G$ holds precisely when these three positive systems kill the other $3n+1$ arrows. The choice of spanning tree does not affect the group. Conversely every moving permutation meeting these tests gives the required $G$ action by induction from the parity subgroup. Passing between the two possible parity-shore readings changes subgroup classes by at most a factor of two. On one shore, simultaneous relabelling fixing $s,w$ is exactly the regular quartet centralizer $V_4\wr S_n$.

## Near involutive moving permutations on a known map

On a fixed connected rooted $(r,a)$ map let $e$ be the number of $a$ edges lying on alternating $a,d$ polygons of length greater than four. Equivalently these are the edges at whose darts $ad\ne da$. When $e=0$, $d$ commutes with $a$ and conjugates $r$ to $r^{-1}$. Its value at one dart then determines the entire permutation, giving at most $8n$ choices.

In general mark the $e$ exceptional edges in the known map. At all remaining edges $d$ commutes with $a$, and the set of these good darts is $d$-invariant since each is an entire component of the two-involution polygon system. After deleting the exceptional edges, keep all square vertices, including isolated ones. The involution $d$ permutes the resulting $j$ components and reverses the cyclic slot order everywhere. Once two components are paired, specifying the image of one dart determines the entire vertex-and-slot correspondence, by propagating through $r$ and the good $a$ steps. The same holds in a component sent to itself, and the four slots of an isolated square are retained. Given the component permutation, all these alignments cost $\exp(O(n))$ since there are $8n$ slots in total. For example the product of the slot counts of the target components is at most $2^{8n}$.

There are at most $\exp(O(j))\lfloor j/2\rfloor!$ involutions of $j$ named components. With $u$ exchanged pairs, choose their $2u$ components, put the smaller element of each pair in one list, and send that list bijectively to the other $u$ elements. The subsets cost exponentially and the latter cost $u!$. The set of exceptional edges itself costs at most $2^{4n}$. Thus this count is exponential if $j=O(n/\log n)$. In any connected map $j\le e+1$. Moreover every map obtained directly from the stacked triangle tables in the [unrestricted transfer](whole-four-dart-packet-registrations-retain-the-unrestricted-count.md) is four-edge-connected: it is dual to a simple bipartite quadrangulation, whose shortest nontrivial cycle has length four. A nonempty dual cut decomposes along full primal cycles. If $j>1$, summing the cuts of the components gives $4j\le2e$. In particular the factorial in the bound on these universal host maps is at most $\lfloor e/4\rfloor!$ when the good subgraph disconnects. All these estimates hold before testing normal generation.
