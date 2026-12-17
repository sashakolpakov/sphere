# Counting all block quotients of the three-layer braid tables

Let a transitive table on \(n\) sheets have two named permutations \(x,y\). Write \(r=xyx(yxy)^{-1}\). Its filled group \(Q\) is the stabilizer in the free group with all based first returns of \(x,y,r\) killed inside the stabilizer. Set \(b=\dim H_1(Q;\mathbb F_2)\). All counts are up to simultaneous conjugation.

**Theorem.** Among all transitive quotients of planar three-layer involution tables, the ones with **downstairs** \(b\le B\) have inventory at most \(C^n(1+B)^{O(B)}\). No bound on the upstairs degree or its homology is required. The same estimate holds for all transitive two-generator tables satisfying \(y^2=r^2=1\) on sheets, allowing every cycle type of \(x\).

## A normal cyclic subgroup forced by two relations

For the second assertion work in \(D=\langle x,y\mid y^2=r^2=1\rangle\). Put \(h=xy,\ t=h^{-1}yh,\ a=xt\). Then \(h^{-1}rh=a\), so \(a,t,y\) are involutions, \(x=at\), and \(aya=tytyt\). Conversely these identities give the presentation of \(D\) on the three involutions. After substituting \(x=at\), the last relation is precisely \(t=(xy)^{-1}y(xy)\). In particular
\[
                   z=(yt)^3=yaya .
\]
Each of \(a,t,y\) inverts \(z\). Its cyclic subgroup is normal, and the quotient adds just \((ay)^2=(ty)^3=1\) to the three involution relations.

In a transitive table all \(z\)-cycles consequently have the same length \(k\). Collapse them to \(u=n/k\) blocks. Write \(H\) for the point stabilizer in \(D\). Its image in \(D/\langle z\rangle\) is the whole block stabilizer, since any element fixing the block can be corrected by a power of \(z\) to fix the point. The original free-group stabilizer maps onto \(H\). The first-return quotient may be taken after this step because any based lift of \(y^2\) or \(r^2\) is a power of a first return.

Read the induced involutions \(a,t,y\) as three named sides of triangles, one triangle per block. Each transposition glues the two corresponding sides, matching corner types. A fixed side is a boundary edge. The links of corners are circles or intervals. The two incident involutions form an alternating cycle or a path, allowing singleton paths or parallel sides. This is a connected compact surface \(X\), which may be nonorientable. Walks between triangle centres give an epimorphism from the block stabilizer to \(\pi_1(X)\). Fixed-side steps contract, involution squares backtrack, and the relations \((ay)^2,(ty)^3\) go around filled corners an integral number of times. Every loop in the surface may be drawn missing the vertices and away from its boundary and read as such a walk.

All three native return families die under the composite map. A return of \(y\) projects to a fixed-side step or a backtrack, and \(r\) is conjugate to the side \(a\). A return of \(x=at\) projects to a closed walk around a single corner of type \(at\), including when that corner is on the boundary. Therefore \(Q\twoheadrightarrow\pi_1(X)\). The Euler genus of the surface obtained by capping its boundary circles is at most \(b\).

There are at most \(C^u(1+B)^{O(B)}\) possible named triangle tables on these blocks. Cap the boundary with marked disks and count the resulting surface maps by a disjoint primal and dual spanning tree. The tree and corner slots have exponential inventory, the remaining Euler-genus-many edges require a pairing of their ends, and the edges deleted along the dual tree are noncrossing in the single remaining face. Marking sides, cap faces, and local orientation signs costs \(O(u)\) bits. This also applies to a closed nonorientable surface. [Tree and slot count](bounded-betti-number-in-the-three-layer-involution-family.md)

On each block choose an origin and use powers of \(z\) for coordinates in \(\mathbb Z/k\). For each of \(a,t,y\), its arrow over a given block has the form \(j\mapsto s-j\) to the specified target block. There are at most \(k^{3u}\le e^{3n}\) lists of phases. All origin choices are absorbed in this description of unlabelled tables. The recovered \(a,t,y\) determine \(x,y\). Summing over divisors \(k\) proves the second assertion.

## Exactly which new quotients occur

The three-layer chart has \(x\) the successor on \(3m\) sheets, and its layer action is \(x:\ell\mapsto\ell+1,\ y:\ell\mapsto-\ell\) on \(\mathbb Z/3\). The comparison map has permutations \(x'=hxh^{-1},y\) and face cycles of \(r=x'y^{-1}\). It is connected because \(x'\) is a full cycle. Its Euler characteristic is \(c(x')+c(y)+c(r)-3m\). [Original chart and comparison](three-layer-factorial-inverses-of-a-planar-braid-comparison.md)

Every quotient of a full successor cycle is the successor modulo a divisor \(q\) of its length, with a unique block partition for that degree. The comparison descends through any such quotient. Planarity descends as well. In a degree-\(d\) projection each cycle downstairs has at most \(d\) cycles above, so positive Euler characteristic upstairs forces positive Euler characteristic downstairs.

* If \(3\mid q\), the layers modulo three survive. The descended involution still preserves layer zero and exchanges the other two layers. This is precisely a planar three-layer chart on \(q/3\) indices.
* If \(3\nmid q\), the new possibilities are exactly the \(q\)-cycles \(x\) with involution \(y\) for which \(r^2=1\) on sheets.

For the second case take the simultaneous projection to the \(q\) sheets and the three layers. Its image is the entire product because the successor is transitive there. The product is therefore another planar quotient. In the product every base arrow acts on the layers by its prescribed permutation. The layer actions of \(x',y,r\) are respectively a three-cycle and two transpositions. The total defects in those three cycle counts, relative to three identical copies of the base, are \(2,f,o\), where \(f\) counts fixed points of \(y\) and \(o\) counts odd cycles of \(r\). As both surfaces are planar,
\[
                         2=3\cdot2-(2+f+o).
\]
Also \(c(r)=(q-f)/2+1\) by the base Euler equation. Writing \(\lambda\) for the cycle lengths of \(r\), these identities give \(\sum_\lambda(\lambda-2)=f-2=-o\). Each \(\lambda-2\) is at least minus the indicator that \(\lambda\) is odd. Equality requires every cycle to have length one or two.

Conversely suppose \(r^2=y^2=1\) and \(x\) is a \(q\)-cycle. The two involutions \(r,y\) have full-cycle product \(x'\). Their two-colour graph is a path, since a cycle component would give two product orbits. This includes the singleton with both involutions fixed. The path has just two fixed ends, counted with multiplicity, so the base comparison has Euler characteristic two and \(f+o=2\). The same product construction now has planar comparison, a full \(3q\)-cycle for \(3\nmid q\), and the prescribed three layers. It realizes the input as a quotient with just a factor of three in degree. Combining both cases with the cyclic-subgroup count and the [original three-layer bound](bounded-betti-number-in-the-three-layer-involution-family.md) proves the theorem.

There are trivial-filled tables outside this entire quotient class. For example take \(q>3\) prime, \(x\) a \(q\)-cycle and \(y=1\). All \(y\)-loops and the one \(x\)-cycle are filled, so \(Q=1\), whereas \(r=x\). A universal reduction would need to change the presentation of such inputs. The [corresponding result directly in the universal three-generator mother](a-two-colour-return-on-the-blocks-of-the-universal-mother.md) uses a different block test.

The [verifier](verify_block_quotients_of_three_layer_tables.py) directly computes the native binary boundary matrices, all cyclic phases, and the triangle-surface Euler characteristic for every transitive labelled involutive-return input through degree six. It checks the coprime lift criterion on 10,531 full-cycle/involution inputs and all 601 proper projections of the planar three-layer inputs through five indices.
