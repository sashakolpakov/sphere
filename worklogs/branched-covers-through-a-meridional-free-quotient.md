# A free quotient detected by a branched cover

This is the part of the December 2026 handover that extends the [unlink enumeration](../cover-enumeration.md). It applies to transitive monodromy factoring through a **specified epimorphism**. In particular it gives a test for whether a proposed family of sphere covers can use that epimorphism.

Let \(G=\pi_1(E)\) for a link exterior in a closed oriented three-manifold, let \(\mu_1,\ldots,\mu_p\) be its meridians, and suppose the action on \(d\) sheets is \(\rho=\tau\phi\), where \(\phi:G\twoheadrightarrow F_r\). Put \(w_j=\phi(\mu_j)\). In the Schreier graph of the transitive action \(\tau\) attach one disk for each cycle of \(\tau(w_j)\), along the lift of \(w_j\) repeated to its first return. Call this complex \(Z\) and the completed branched cover \(M\). Then

\[
 \pi_1(M)\twoheadrightarrow\pi_1(Z),\qquad
 b_1(M;\mathbb Q)\ \ge\ 1+(r-1)d-\sum_j c(\tau(w_j))+b_2(Z;\mathbb Q).
\]

Indeed, the stabilizer of a sheet in \(G\) is the full inverse image of its stabilizer in \(F_r\) and maps onto it. On filling the exterior cover there is one solid torus for each orbit of the **peripheral subgroup** of a link component. A meridian cycle in that orbit specifies a lift of the primitive filling slope. The longitude can permute the meridian cycles in the orbit. Their first-return slopes are conjugate, with the appropriate base paths, and imposing all of them gives the same normal closure as filling the torus. Their images in the free stabilizer are precisely the attaching loops of \(Z\). The epimorphism therefore descends. The displayed Betti inequality follows by counting the \(d\) vertices, \(rd\) edges and attached disks of \(Z\). This argument allows repeated relations. [Meridional filling and first returns](../sphere-normal-generation-constructions.md)

## When the meridians map to a free basis

Suppose \(p=r\) and the \(w_j\) are the distinct free basis elements, up to individual conjugation and inversion. Moving their base paths just permutes the choices of starting sheet. In the basis rose, the relators now bound the individual monochromatic cycles. Each edge belongs to exactly one of these disks and occurs once on its boundary. Collapsing one edge with each disk gives a connected graph of rank

\[
 h=1+(r-1)d-\sum_j c(\tau(w_j)).
\]

In particular \(\pi_1(M)\twoheadrightarrow F_h\). Let \(A_r(d,h)\) count the associated sheet-rooted transitive actions at this value of \(h\). A rational homology sphere requires \(h=0\), so the number of such sheet-rooted covers through this fixed quotient is at most

\[
 A_r(d,0)=\frac1d\binom{rd}{d-1}.
\]

This formula counts all possible tree actions. The exterior can impose further conditions on which completions are rational homology spheres. More generally, for fixed \(r\ge2\) the number through this quotient with \(b_1(M;\mathbb Q)\le m\) is at most \(\sum_{h\le m}A_r(d,h)\le C_r^d d^m\), by the repository's uniform action count. For \(r=1\) there is one transitive cyclic action per degree up to rooted isomorphism. A boundary link admits a meridian-to-basis quotient. The restriction on the representations is essential. [Tree enumeration and uniform rank estimate](../sphere-normal-generation-constructions.md#sphere-surgery-preserving-a-disjoint-marked-graph) · [Boundary links and the meridional condition](../nilpotent-branched-sphere-subgroups.md)

For example, for the trefoil take its two Wirtinger meridians \(x,y\) with relation \(xyx=yxy\), and send them to \((12),(23)\) on three sheets. The image is \(S_3\), so the action cannot factor through the knot's abelianization \(F_1\). Its completed cover is nevertheless \(S^3\). To see this, imposing \(x^2=1\) on the trefoil group also gives \(y^2=1\) by conjugacy, and gives the Coxeter presentation of \(S_3\). The kernel of the sheet action is therefore normally generated in the knot group by \(x^2\). Every conjugate of \(x^2\) is killed in the stabilizer when meridian first returns are filled. The remaining stabilizer has order at most two. At the sheet fixed by \(x\), its first return is \(x\) itself and kills the remaining generator. The closed orientable cover has trivial fundamental group. This example shows where noncyclic sphere covers can enter even for a single knot. [Rolfsen, *Knots and Links*, §10F](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/rolfsen.pdf#page=328)

## Counting conventions for the three-tetrahedron unlink base

Here \(G=F_2\), so every action factors and the calculation gives the full group of the completed cover. At degree \(d\), the sphere sector consists of the plane bipartite trees on \(d\) edges. Its three counting conventions are different.

| Object | Count |
|---|---|
| Transitive sphere-producing pairs on a numbered fibre | \((d-1)!\,{\rm Cat}_d\) |
| Cover over the fixed base with one distinguished sheet, up to based isomorphism | \({\rm Cat}_d\) |
| Unlabelled source triangulations after forgetting the projection | Number of rotation orbits on the \({\rm Cat}_d\) noncrossing partitions |

The factor \((d-1)!\) comes from numbering the other sheets of a rooted connected cover. Unrooted covers retain the projection and are the simultaneous-conjugacy classes of the numbered pairs. For this particular face table one can recover the two permutations up to that conjugacy from the unlabelled triangulation itself. [All-degree inverse and explicit unlabelled count](../cover-enumeration.md#recovering-the-monodromy-from-the-unlabelled-triangulation)

For the count \(C(d,m)\) of unlabelled source triangulations with \(b_1=m\), the existing uniform estimate is

\[
 \log C(d,m)=m\log d+O(d),\qquad N=3d,\quad 0\le m\le d-1.
\]

The sign of the error matters. At \(m=d-1\) both meridians are full cycles. There are at most \((d-1)!\) sheet-rooted choices, so even the rooted count divided by \(d^{d-1}\) is exponentially small. The Betti range at size \(3d\) ends at \(d-1\). The corresponding bound \(C^N N^m\) for **all** triangulations with first Betti number at most \(m\) remains a conjecture. [Existing bounds and topology at every Betti number](../cover-enumeration.md)
