# Counting sphere decorations by all three torus flips

For each \(L\ge1\), one cubic graph with a fixed matching in the [three/four-strand model](three-four-strand-sphere-graphs.md) supports a family of \(3^{L+1}\) named decorations on \(n_0+L\) tetrahedra. The number \(a_L\) whose returning curves normally generate the graph group has generating function
\[
 \sum_{L\ge0}a_Lz^L=\frac{4}{3-8z+\sqrt{1-8z^2}} .
\]
In particular \(a_L=\Theta((2\sqrt2)^L L^{-3/2})\), with positive constants on both parities. For even \(L\) and every \(E\ge2\), at least \(3^L/E^3\) named decorations are rational homology spheres which have the sphere values for every finite-group and Turaev–Viro probe specified below. The fraction of spheres among the probe-passing rational homology spheres in this family is therefore at most
\[
 C E^3(2\sqrt2/3)^L (L+1)^{-3/2}.
\]

## Marked layers and cap slopes

Take the fixed triangulated right-trefoil exterior and solid torus of the [two-flip construction](layered-quantum-sphere-phases.md). Their reference boundary identification takes the solid-torus meridian to the knot meridian \(\mu\). With \(\lambda\) the preferred longitude, the initial one-vertex torus triangulation has three unoriented slopes \(\tau_0=\{\mu,\lambda,\mu+\lambda\}\). At each layer choose any of the three edges to flip, attaching one tetrahedron to the two boundary triangles. The graph of marked torus triangulations up to isotopy with these flips is the trivalent tree dual to the Farey tessellation. Choices can backtrack and still attach a new tetrahedron. At the endpoint pick one of its three edges as the meridian of the cap. Each choice is realised by an affine boundary identification since an orientation-preserving triangle stabilizer permutes the three slopes cyclically. Fix one gluing for each selected edge. All gluings with that cap slope give the same oriented Dehn filling because their difference on the solid-torus boundary extends across its meridian disk. [Lackenby–Purcell, Theorem 5.1](https://link.springer.com/article/10.1007/s00208-023-02790-9) · [Jaco–Rubinstein, §§3–4](https://arxiv.org/pdf/math/0603601#page=10)

Every layer receives both frontier triangles and supplies the next two. The ordered dual incidences, with the parallel edges named at the fixed ends, give one common dual multigraph and one common cubic splitting for the whole family. The closed table and the image of one flag of the fixed exterior recover the embedded exterior by propagation, then each choice of buried edge of the successive layers. Among the three terminal slopes, the meridian is intrinsic to the remaining solid torus. Thus the passage from named words and caps to unmarked triangulations has multiplicity at most \(24(n_0+L)\). In particular this gives at least \(a_L/[24(n_0+L)]\) distinct unmarked spheres. The fractions above count named decorations.

The cap produces \(S^3\) exactly at the meridional slope \(\mu\). Indeed for \(p\mu+q\lambda\) the first homology is \(\mathbb Z/p\), so it suffices to check \(p=1\) after orienting the slope. For \(q\ne0\) Moser's trefoil surgery has a nontrivial triangle-group quotient of type \((2,3,|6q-1|)\). The exact sphere/normal-generation correspondence then applies to the closed table. [Moser, *Elementary surgery along a torus knot*](https://msp.org/pjm/1971/38-3/pjm-v38-n3-p17-s.pdf) · [Three/four-strand dictionary](three-four-strand-sphere-graphs.md)

## The exact numerator

The triangles containing \(\mu\) are exactly \(\{\mu,\lambda+j\mu,\lambda+(j+1)\mu\}\), \(j\in\mathbb Z\), by the determinant-one condition on adjacent slopes. They form a doubly infinite geodesic in the tree. A word ending on this geodesic permits exactly one successful cap. Decompose such a walk at its successive visits to the geodesic. Each piece is one of two steps along the line, or an excursion along the unique edge leaving it and back to the same vertex. Between the first and last excursion edges one has a closed walk in a rooted binary tree. A nonnegative height path of length \(2k\) has two child choices per upstep, giving \(2^k\mathrm{Cat}_k\) walks. With \(C(u)=(1-\sqrt{1-4u})/(2u)\), the generating function with the empty walk included is
\[
 A(z)=\bigl(1-2z-z^2C(2z^2)\bigr)^{-1}.
\]
This is the expression in the introduction. At \(\rho=1/(2\sqrt2)\) the total weight of a single piece is \(1/\sqrt2+1/4<1\). Thus there are no poles on \(|z|\le\rho\), and the only dominant singularities are the square-root points \(z=\pm\rho\). At those points the coefficients of \((1-z/(\pm\rho))^{1/2}\) are \(-4\sqrt2/(3\mp2\sqrt2)^2\). The square-root coefficient estimate gives
\[
 a_L \sim 2\sqrt{2/\pi}\left((3-2\sqrt2)^{-2}
       +(-1)^L(3+2\sqrt2)^{-2}\right)(2\sqrt2)^L L^{-3/2}.
\]
Both parity constants are strictly positive. [Flajolet–Odlyzko, singularity analysis](https://doi.org/10.1137/0403019)

## Congruence returns

Let \(\Gamma(E)\) be the principal congruence subgroup of \(\mathrm{SL}_2(\mathbb Z)\), acting projectively on the Farey tree. For any prime dividing \(E\), a triangle's three slopes reduce to distinct projective lines because their pairwise determinants are units. An element stabilizing the triangle therefore fixes each of its three vertices, hence acts trivially. An element exchanging two adjacent triangles would preserve their two common slopes individually by the same reduction, and would preserve each intervening boundary interval since its projective action preserves orientation. It cannot exchange the triangles. The quotient is consequently an undirected cubic multigraph, with the usual two flags for a loop. Its number \(v\) of vertices is at most \(E^3\). Indeed the modular group is transitive on Farey triangles, and modulo \(E\) a determinant-one matrix has at most \(E^2\) possible first columns and exactly \(E\) second columns for each possible first column. [Lackenby–Purcell, §5](https://link.springer.com/article/10.1007/s00208-023-02790-9)

If \(P\) is the three-choice random-walk matrix and \(o\) is the image of the starting triangle, reversibility with uniform weights gives
\[
 (P^{2k})_{oo}=\sum_y(P^k_{oy})^2\ge 1/v .
\]
Each quotient walk lifts uniquely from the fixed initial triangle. A return ends at \(A\tau_0\) for some \(A\in\Gamma(E)\). Choose its edge \(A\mu=p\mu+q\lambda\), with \(p\equiv1,\ q\equiv0\bmod E\). Then \(p\ne0\), so this cap gives a rational homology sphere. Any map to a finite group of exponent dividing \(E\) sends the surgery slope to the image of \(\mu\). The trefoil meridian normally generates, so only the trivial map descends. All associated Dijkgraaf–Witten invariants have the sphere value. Likewise the torus action for the Turaev–Viro theory of each complex spherical fusion category of nonzero global dimension and Frobenius–Schur exponent dividing \(E\) kills \(A\) in the canonical linear representation. The closed pairing agrees with the reference sphere gluing. These facts yield the displayed lower count for passing rational homology spheres. The complete three-cap ensemble also contains fillings with positive first Betti number, such as longitude surgery after a backtracking word. [Ng–Schauenburg, Theorem 6.7](https://arxiv.org/pdf/0806.2493#page=29) · [Turaev–Virelizier, Theorems 10.3, 11.1–11.2](https://arxiv.org/pdf/1006.3501#page=34)

For example, let \(E=\operatorname{lcm}(1,\ldots,R)\) with \(R\ge2\). This includes every finite target of exponent at most \(R\), every listed type of fusion theory of exponent at most \(R\), and every actual subgroup probe through index \(R\), since \(\exp(S_d)\mid E\) for \(d\le R\). The bound \(E\le4^{2R}\) follows by iterating the divisibility \(\operatorname{lcm}(1,\ldots,2m)/\operatorname{lcm}(1,\ldots,m)\mid\binom{2m}{m}\) at powers of two. Thus \(R=\lfloor cL\rfloor\), with \(c=\log(3/(2\sqrt2))/(12\log4)>0\), still gives an exponentially small conditional sphere fraction. This family evaluates full normal generation at fixed graph and growing probe sizes. A global upper bound may count all its probe-passing decorations.
