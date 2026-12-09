# A signed common-spanning-tree identity for four planar charts

Work in the torsion-free **contracted** four-colour sector of the [fixed group model](klein-four-free-product-sphere-reduction.md). Both opposite matchings have four-flag cycles. Name the $2k$ black darts and the white darts using colour 0; the four black-to-white bijections in these names are

~~~
g0 = 1,   g1 = τ,   g2 = σ,   g3 = σρ ,
~~~

where $\tau,\rho$ are fixed-point-free involutions. Use the rightmost permutation first. On black darts a 02 return has the orbit of $\sigma$. A 13 return has the orbit of $q=\tau\sigma\rho$, since crossing colour 3 then returning through colour 1 acts by exactly $q$. Let $v(x)$ and $w(x)$ denote the respective orbits of a black dart $x$. The four planar residue Euler equations imply the opposite orbit counts agree, so these two vertex sets both have $u$ members.

There are two actual connected planar maps whose edge sets are the same $k$ pairs of $\tau$:

* $G$ has vertex rotation $\sigma$ and edge reversal $\tau$.
* $G'$ has vertex rotation $q$ and edge reversal $\tau$.

For the first map use planarity of the 012 residue, collapsing each 01 quadrangle to an ordinary edge. Equivalently the usual permutation-map Euler equation is $c(\sigma)+c(\sigma\tau)=k+2$, and the generated group is transitive. For the second, start with the planar connected map $(\sigma\rho,\tau)$ from the 013 residue. Its dual has rotation $(\sigma\rho)\tau$ in a conventional choice of dart names. Conjugating the dart names by $\tau$ gives $q$ and preserves the $\tau$-edge partition. One can also verify its Euler equation and transitivity directly.

Choose one orientation $x\to\tau x$ for each of these common edges. In $G$ and $G'$ take the respective edge-incidence columns

~~~
A_e = e_v(x) − e_v(τx),       B_e = e_w(x) − e_w(τx).
~~~

Loops give zero columns. The choice of the representative $x$ simultaneously changes the signs of both columns. Let $D$ be the signed native 02-by-13 incidence matrix with black occurrences positive. At the white dart named $x$, the containing 02 row is $v(x)$ via colour 0, and the containing 13 return is $w(\tau x)$ via colour 1. Therefore

~~~
D = Σ_x e_v(x) (e_w(x)−e_w(τx))ᵀ
  = Σ_(τ edges e) A_e B_eᵀ
  = A Bᵀ.
~~~

Reversing the global black/white sign convention changes only the overall sign convention. This identity uses actual occurrences, including repeated row-column incidences.

Delete any one row of $A$ and any one row of $B$, writing their reduced matrices as $\bar A,\bar B$. The [native signed cofactor](fixed-sheets-in-planar-chart-registration.md) presents the first homology, with the colour names permuted. The elementary Cauchy–Binet identity gives

~~~
det(Ā B̄ᵀ) = Σ_(|T|=u−1) det(Ā_T) det(B̄_T).
~~~

A reduced graph incidence matrix minor is zero unless those edges form a spanning tree, and is then $+1$ or $-1$. This follows by deleting a leaf successively; a cyclic or disconnected subset has deficient rank. Hence the absolute value of the signed sum over common spanning-tree edge sets is the order of first homology when finite. In particular an integral homology sphere has signed sum $+1$ or $-1$, and a binary homology sphere has an odd number of common spanning-tree subsets. The case $u=1$ uses the unique empty spanning tree and determinant of the empty matrix equal to one.

In each connected plane map the edges complementary to a spanning tree form a tree of its planar dual. Thus a common spanning set yields common primal and dual tree edge *subsets*. It need not give the same abstract tree shape in the two charts, nor does marking the two subsets determine the matching of their individual edges. There is no conclusion here that the terms in the signed determinant all have the same sign. A bound on the registrations surviving this condition and the sphere fundamental-group test remains open.

## Every original contracted chart has two such plane graphs

Drop both opposite length restrictions. On $s$ black darts set $g_0=1$, $g_1=\tau$, $g_2=\sigma$, $g_3=\gamma$, with $\tau$ now an arbitrary permutation. At black dart $x$ let $v(x)$ denote its 02 row and $w(x)$ its 13 column. The white dart named $x$ lies on 02 row $v(x)$ and 13 column $w(\tau^{-1}x)$. The signed native occurrence sum is therefore

~~~
D = Σ_x e_v(x) (e_w(x) − e_w(τ⁻¹x))ᵀ .
~~~

Choose a first dart $x_0$ independently on every $\tau$-orbit, and write $x_i=\tau^i x_0$, $0\le i<l$. Abbreviate $v_i=v(x_i)$, $w_i=w(x_i)$. Since the column differences telescope around the entire orbit, its contribution to $D$ equals

~~~
Σ_(i=1,...,l−1) (e_vᵢ − e_v₀) (e_wᵢ − e_wᵢ₋₁)ᵀ .
~~~

Use the names (orbit, $i$) as a common edge set. The first factor is a column of the incidence matrix for the star with oriented edges $v_0v_i$; the second is the corresponding column for the path with edges $w_{i-1}w_i$. The complete native table supplies two **connected planar** realizations of these two graphs.

1. Contract the 02 disks in the planar 012 map, whose edges now have colour 1. A 01 polygon visits boundary vertices $v_0,v_1,\ldots,v_{l-1}$ in order, since its colour-1 transitions join $v_i$ to $v_{i+1}$. Draw the indicated fan from the chosen boundary corner inside the parameter disk of this polygon. Distinct boundary corners can have the same true vertex; drawing the fan before attaching the parameter disk preserves its embedding and the resulting loops or parallel edges. Perform this in each distinct 01 face, using parallel interior copies for any fan edge parallel to an old boundary edge. Erase all old colour-1 edges. These faces partition the old edges, and each replacement keeps all the vertices on the old boundary connected. Hence the remaining fan graph is connected and planar.
2. In the planar 013 map contract the 13 disks. Its colour-0 edges in that 01 polygon join $w_{i-1}$ to $w_i$ because they join black $x_i$ to white $x_i$. Delete exactly the edge at $i=0$ in each orbit, keeping the indicated path edges. Each erased edge has a replacement walk made wholly of other edges of that same orbit. At $l=1$ the erased edge is a loop. Connectivity and planarity therefore persist.

The graphs have $s-k_{01}$ edges and equally many vertices $k_{02}=k_{13}$. Their plain incidence matrices again give $D=A B^T$. The same Cauchy–Binet expansion and odd common-tree criterion now hold for every original bipartite contracted chart, independently of the choices of first darts. For two-element orbits the fan and path each consist of the one edge in the earlier involution formula. One-element orbits contribute no common edges. The choices of first corners themselves have at most $\prod l\le\exp(O(s))$ possibilities.

## An actual three-sphere has cancellation

Take five black and five white flags, with colour matchings $g_0=1$, $g_1=\tau$, $g_2=\sigma$, $g_3=\gamma$ on $0,1,2,3,4$, where

~~~
τ = (0 4)(3 2 1),   σ = (0 3)(1 4 2),   γ = (0 1)(2 4).
~~~

The six opposite-return counts in the order 01,02,03,12,13,23 are $2,2,3,3,2,2$. Each triple has sum seven, equal to $s+2$. All triples are transitive. For 012 and 013, the two $\tau$ cycles are connected by $\sigma$ and $\gamma$ respectively. For 023 the two $\sigma$ cycles are connected by $\gamma$. For 123 the permutations $\tau^{-1}\sigma=(0\,1)(3\,4)$ and $\tau^{-1}\gamma=(0\,2)(1\,4\,3)$ together connect every dart. Thus the bipartite coloured graph is a crystallization of a closed orientable manifold.

For the common-tree cofactor retain the $v$-row with darts $\{0,3\}$ and the $w$-column with darts $\{0,2\}$. Use the first darts and directions in the displayed $\tau$-cycles. The edge named by the step $0\to4$ contributes $(-1)(-1)=+1$. In the three-dart orbit rooted at $3$, the $3\to2$ path step contributes $(-1)(+1)=-1$. The $2\to1$ path step contributes $(-1)(-1)=+1$, since its fan edge is based at $v(3)$. Each contribution is itself a spanning tree on two vertices in both planar maps. The total is one.

Here the presentation after omitting the redundant 02 and 13 disks has one generator and one relator, since $u=2$. Its exponent sum is the displayed unit cofactor. The presented group is trivial; the actual manifold is therefore the three-sphere. Thus the signed common-tree sum can cancel on a genuine sphere, and marking a common tree need not isolate a unique spanning subset. The example in this paragraph concerns the unrestricted chart and the indicated choices of polygon corners.

## Cancellation persists in a torsion-free contracted sphere

There is a twenty-tetrahedron witness in the narrower class where every 01 *and* every 23 orbit has four flags. On the ten black darts $0,\ldots,9$ set

~~~
τ = (0 6)(1 8)(2 4)(3 7)(5 9),
σ = (2 3)(4 5)(6 7 8 9),     fixing 0 and 1,
ρ = (0 2)(1 4)(3 8)(5 6)(7 9).
~~~

The four colour matchings are $1,\tau,\sigma,\sigma\rho$. Direct multiplication gives

~~~
σρ   = (0 3 9 8 2)(1 5 7 6 4),
τσ   = (0 6 3 4 9)(1 8 5 2 7),
q    = τσρ = (0 7)(1 9)(2 6)(3 5)(4 8).
~~~

The six return counts 01,02,03,12,13,23 are $5,5,2,2,5,5$. Every triple sums to $12=10+2$. Connectivity of the 012 and 013 residues follows from the two connected graphs $G,G'$ displayed below. For 023 the $\rho$ pairs connect the five $\sigma$-cycles, and for 123 the pair $(0\,2)$ of $\rho$ connects the two $\tau\sigma$-cycles. Thus all four links are spheres and connected, and the graph gives a bipartite crystallization.

Number the $\sigma$-orbits and $q$-orbits separately by increasing least dart, starting from zero. The ordered edge set in both maps is the five transpositions of $\tau$ in the displayed order, oriented from the first to the second dart. Their oriented vertex pairs are

~~~
           0     1     2     3     4
G        (0,4) (1,4) (2,3) (2,4) (3,4)
G'       (0,2) (1,4) (2,4) (3,0) (3,1).
~~~

Omit vertex 4 in both incidence matrices. The resulting product cofactor is

~~~
 1  0 −1  0
 0  1  0  0
−1  0  1  1
 0 −1 −1  1 .
~~~

The common four-edge subsets are precisely $0123,0124,0134$. Their products of oriented incidence minors in that order are $+1,+1,-1$. Hence the cofactor determinant is one. Finally, the *other* pair 03/12 has only two returns on each side. Its native Heegaard presentation has a single generator after omission of the redundant pair. The manifold group is cyclic, and its abelianization is trivial by the unit cofactor just computed. It is therefore trivial. This verifies the three-sphere condition in the actual torsion-free contracted graph without assuming it from the determinant in higher genus.

In this witness there is no polygon-root choice affecting the signs: every relevant $\tau$-orbit is a pair, and reversing an edge orientation changes both incidence columns together. Thus even with these four actual planar permutation maps and simple connectivity, unsigned counting of common trees cannot replace the signed determinant.

## Independent audit

Root independently checked the white-dart index tau^(-1)x, the cyclic telescoping identity, and both planar realizations. The fan is drawn in the parameter face before its possibly repeated boundary vertices are identified; it therefore permits loops and parallel edges without crossings. Each removed old edge has its two endpoints connected by the retained fan. In the second graph the replacement path of a deleted edge uses no edge from another 01 orbit, so simultaneous deletion cannot invalidate those paths. These facts prove connectivity, including singleton orbits. Root also checked the involutive special case, the identification of the second map with a relabelled planar dual, and the Cauchy–Binet tree minors. The conclusion is a SIGNED sum and does not establish sign coherence or identify the individual edges of a chosen common tree across unregistered charts.

Root also reconstructed the explicit example directly from its four black-to-white permutation arrays, independently of the search. Its six cycle counts are (2,2,3,3,2,2), and the retained scalar incidence entry is one. The three fan/path products are +1,-1,+1. Gluing ten tetrahedra by the colour-preserving facet maps gave a valid closed orientable four-vertex triangulation; Regina independently recognized S3 and trivial homology. Its isomorphism signature is kLvAALQkbfeggjijjiiaaaaaaaaaaa. Thus the sign-cancellation claim is verified for an actual sphere, not just a proposed pair of planar matrices.

Root also rebuilt the torsionfree twenty-flag example, computed the minors 0123:+1, 0124:+1, 0134:−1 and the pair counts (5,5,2,2,5,5). Regina recognized the valid closed orientable four-vertex table as a sphere with zero homology, with isomorphism signature uLvwPvALQLMMQPcbehfkjnokjqppqrsrptttaaaaaaaaaaaaaaaaaaaaa.
