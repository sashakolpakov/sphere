# The even part of a cover of a mod-two homology solid torus

Let \(M\) be a compact connected orientable mod-two homology solid torus with torus boundary. Write \(G=\pi_1M\) and let \(a_n(M)\) count actual index-\(n\) subgroups whose cover is a mod-two homology solid torus. This includes nonnormal subgroups. Equivalently the first mod-two Betti number of the cover is one: half-lives, half-dies gives at least one independent class per boundary torus, and the Euler characteristic of any such cover is zero.

Fix the integral abelianization modulo torsion \(\phi:G\twoheadrightarrow\mathbb Z\). This is unique up to sign since \(b_1(M;\mathbb F_2)=1\) and a torus boundary contributes positive rational first Betti number. Put \(G_j=\phi^{-1}(2^j\mathbb Z)\), and let \(M_j\) be the corresponding cyclic cover, with \(M_0=M\). If \(n=2^k d\) with \(d\) odd, then **every cover counted by \(a_n(M)\) factors through \(M_k\)** and
\[
                         a_{2^k d}(M)=a_d(M_k).
\]
This is equality of sets of actual subgroups with the indicated indices. In particular \(a_{2^k}(M)=1\). The action of any such subgroup of even index greater than two is imprimitive. No hyperbolicity assumption is needed.

## Why an even-degree cover factors through the double

Let \(H\le G\) be a subgroup under consideration, \(P=\pi_1(\partial M)\cong\mathbb Z^2\), and write \(L\le P\) for the inverse image of \(H\) under the boundary map with compatible basepoints. The upstairs boundary is connected, so \(P\) acts transitively on the sheets. As \(P\) is abelian this action factors through the **regular** action of \(A=P/L\), of order \(n\). Neither injectivity of \(P\to G\) nor normality of \(H\) is needed.

The unique nonzero character \(\chi:G\to\mathbb F_2\) is nonzero on the boundary by duality. Choose a basis \(\mu,\lambda\) of \(P\) with \(\chi(\mu)=1\), \(\chi(\lambda)=0\). If \(\chi|_H\ne0\), then upstairs duality, together with \(b_1(H;\mathbb F_2)=1\), implies it is nonzero on the upstairs boundary. Thus \(L\) contains \(\mu^u\lambda^v\) with \(u\) odd. In the Sylow 2-subgroup of \(A\), multiplication by \(u\) is an automorphism. The projection of \(\lambda\) therefore generates that entire Sylow subgroup. Its full order \(e\) in \(A\) has the same 2-part as \(n\). If \(n\) is even, the permutation of \(\lambda\) consists of \(n/e\) cycles of even length, with \(n/e\) odd. Its sign is negative. But the sign of the full coset action is a character of \(G\), either zero or \(\chi\), and both vanish on \(\lambda\). This contradiction proves \(H\le G_1\).

The unique connected double of any mod-two homology solid torus is again a mod-two homology solid torus. Its boundary is connected because \(\chi|_P\ne0\). Write \(X\) for the base and \(X'\) for its connected double. Over \(\mathbb F_2\) projection and the sum of the two lifts give a short exact sequence
\[
 0\longrightarrow C_*(X)\longrightarrow C_*(X')
                  \longrightarrow C_*(X)\longrightarrow0.
\]
In the homology sequence the connecting map \(H_1(X)\to H_0(X)\) is onto, since transfer on \(H_0\) is zero for a connected double. Both spaces have dimension one, so it is an isomorphism. Since \(H_2(X)=0\), transfer now induces \(H_1(X)\cong H_1(X')\). In particular each \(M_j\) has a unique connected double, necessarily \(M_{j+1}\) by its definition using \(\phi\). Apply the even-degree argument successively to the same upstairs manifold over these intermediate bases. Conversely each qualifying degree-\(d\) cover of \(M_k\) remains qualifying as a cover of \(M\). This proves the identity with no division by a deck-group order.

For comparison, one-cusped **regular** covers of a knot complement in \(S^3\) are cyclic in all degrees, since the peripheral image is the full deck group and the knot group abelianizes to \(\mathbb Z\). Boileau, Boyer, Cebanu and Walsh use that regular-cover fact in Proposition 4.1. The argument above instead uses homology of the individual nonnormal point cover and the sign of the peripheral longitude. Their commensurability theorem about knot complements does not require every mod-two homology solid torus to be a knot complement. [Boileau–Boyer–Cebanu–Walsh, *Knot commensurability and the Berge conjecture*, Proposition 4.1](https://msp.org/gt/2012/16-2/gt-v16-n2-p01-p.pdf#page=10)

## Evaluated counts for fibered bases

If \(M\) fibers over the circle with connected compact surface fiber of free rank \(r\), each \(G_k\) is a semidirect product \(F_r\rtimes_{f^{2^k}}\mathbb Z\) on \(r+1\) generators: the primitive fibration class agrees with \(\phi\) up to sign. Thus
\[
                         a_{2^k d}(M)\le d(d!)^r .
\]
Indeed there are at most \((d!)^{r+1}\) labelled actions of \(G_k\); each actual index-\(d\) subgroup accounts for exactly \((d-1)!\) transitive actions with the base coset labelled one. For fixed odd \(d\) this bound is independent of \(k\). It is exponential in \(n=2^kd\) whenever \(2^k\ge c\log(n+1)\) with fixed \(c>0\). For odd \(n\) this argument provides no improvement on the usual factorial bound.

## Two involutions in the one-boundary sphere problem

Suppose a cover of a ball with singular arcs has a one-boundary sphere point cover and two active involutive meridians \(x,y\); all other meridians act trivially. The point action has degree \(m\ge5\) and natural image \(A_m\) or \(S_m\). The canonical sign double of the base branched on the two arcs is a mod-two homology solid torus, as is its connected ordinary degree-\(m\) pullback over the point cover. The image of the index-two base subgroup in the natural permutation group contains \(A_m\), so this degree-\(m\) action is primitive. The theorem above forces \(m\) odd. [Branched-double calculation and index-two restriction](adjoint-boundary-count.md#the-double-cover-of-the-two-remaining-strands)

Riemann–Hurwitz gives a total of two fixed sheets across \(x,y\). For odd \(m\) each involution has exactly one fixed sheet and sign \((-1)^{(m-1)/2}\). The orbifold group of the two arcs is normally generated by their meridians, since erasing the labels leaves a ball. Thus for \(m\equiv1\pmod4\) only \(A_m\) is possible, and for \(m\equiv3\pmod4\) only \(S_m\) is possible. In the latter case the permutation sign equals the character of the branched double (both send both meridians to one); hence in **both** surviving cases the action over the ordinary tangle double has image exactly \(A_m\).

The general one-cusp requirement on an odd-degree nonnormal cover gives a regular abelian peripheral image of order \(m\), generated by at most two elements. The full coset image lies in \(A_m\), as proved below; the preceding argument does not give an exponential count of those actions. At-most-exponential counting for every odd degree of a fixed hyperbolic tangle double remains open here. Arguments for many-cusped covers with trivial peripheral images, or for covers of varying bases, have different hypotheses. [Existing cuspidal-homology reduction](hyperbolic-piece-homology-subgroups.md)

## An exact mixed-degree count for punctured-torus bundles

For **any** odd-degree one-cusped cover of the given base (even without a homology condition upstairs), its coset image is contained in \(A_n\). The peripheral image is regular of odd order, so its sign vanishes. The peripheral group surjects onto the mod-two first homology of the base, so the sign vanishes on the entire group. In particular every degree-three one-cusped cover is cyclic.

Suppose \(M\) is a once-punctured orientable torus bundle. Write \(A\in SL_2(\mathbb Z)\) for the monodromy on the homology of its fibre. The mod-two homology solid torus condition means that \(A\bmod2\) has no eigenvalue one, equivalently has order three. Then for every \(k\ge0\),
\[
       a_{3\cdot2^k}(M)=
           3^{\dim_{\mathbb F_3}\ker(A^{2^k}-I)}-1 .
\]
In fact the factorization theorem reduces the problem to cyclic degree-three covers of \(M_k\). Choose the time generator \(t\) along the boundary, for a monodromy fixing the boundary pointwise. The other peripheral generator is the fibre boundary commutator. A homomorphism to \(C_3\) gives connected boundary precisely when \(t\) has nonzero image. Normalize this image to one, using the automorphisms of \(C_3\). This counts kernels exactly once. The restriction to fibre homology can be any \(A^{2^k}\)-invariant linear functional to \(\mathbb F_3\). There are \(3^{\dim\ker(A^{2^k}-I)}\) choices, since a matrix and its transpose have the same rank.

The zero functional gives the time-cyclic cover, whose bundle monodromy \(A^{3\cdot2^k}\) is the identity modulo two. Its first mod-two Betti number is three. For every nonzero functional the degree-three fibre cover is connected; capping its three boundary components gives a connected unbranched three-sheeted torus cover. The lifted bundle monodromy permutes the three boundary components cyclically because the character of \(t\) is one. The mod-two span of their three homology classes is the permutation module modulo their sum, on which the three-cycle has no invariants. On the capped torus the induced mod-two homology map of the degree-three lattice cover is an isomorphism and intertwines the monodromies. Thus \(A^{2^k}\) acts there without invariants. The full fibre homology has no fixed vectors either, by the exact sequence for capping. The mapping-torus homology sequence gives first mod-two Betti number one. This proves the formula for all actual subgroups.

For the figure-eight knot exterior one may take \(A=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\). Modulo three its square is \(-I\) and it has no eigenvalue one. Hence **there are zero qualifying covers in degrees 3 and 6, and exactly eight in every degree \(3\cdot2^k\) with \(k\ge2\)**. The count retains the based covering projection. For \(k\ge2\) the eight kernels are normal in \(G_k\); conjugation by the original time generator acts on their eight nonzero characters modulo three, so normality over \(M\) does not follow. [Floyd–Hatcher, *Incompressible surfaces in punctured-torus bundles*, §1](https://pi.math.cornell.edu/~hatcher/Papers/PuncturedTorusBundles.pdf#page=2)

In this example there are exactly **two unbased covering classes** for every \(k\ge2\). Each kernel is normal in \(G_k\), and conjugation by the original time generator fixes the value on \(t^{2^k}\) and acts by \(A\) or its inverse on the eight nonzero fibre functionals. All these orbits have size four because \(A^2=-I\bmod3\). Thus all eight subgroups are nonnormal in \(G\). Each covering has deck-group order \(3\cdot2^{k-2}\).

## Stabilization for each fixed odd part in a fibered base

For every fixed odd \(d\) and fibered \(M\) as above, both the number of unbased degree-\(d\) qualifying covers of \(M_k\) and the number \(a_{2^k d}(M)\) of actual subgroups are eventually constant as \(k\to\infty\).

Indeed, restricting an index-\(d\) transitive action of \(S=G_k\) to its normal index-two subgroup \(R=G_{k+1}\) leaves the action transitive since \(d\) is odd. The stabilizer changes from \(H\) to \(J=H\cap R\) of index two in \(H\); hence the corresponding cover is the unique connected double of the original mod-two homology solid torus and remains qualifying. This induces an injection on unbased degree-\(d\) isomorphism classes. To see injectivity, if two restrictions are isomorphic, first conjugate inside \(R\) to identify their stabilizers \(J\). Both \(H_i/J\) are order-two subgroups of \(N_S(J)/J\). This finite group has order dividing \([S:J]=2d\), so they are Sylow and are conjugate there. Thus \(H_1,H_2\) are \(S\)-conjugate.

The numbers of these unbased classes increase weakly and are uniformly bounded by \(d(d!)^r\), so eventually the restriction maps are bijections. Along each resulting sequence of actions the permutation centralizer increases by inclusion after passing to \(R\), but its order is at most \(d\) by transitivity. These orders also eventually stabilize. A given unbased class over \(M_k\) accounts for exactly \(d/|\operatorname{Deck}|\) actual subgroups of \(G_k\); the factorization theorem now gives the assertion for \(a_{2^k d}(M)\). This statement concerns conjugacy over \(M_k\). The explicitly computed two unbased classes in the figure-eight example were instead counted over \(M\).
