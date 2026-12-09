# Odd-degree one-cusp covers and fibre monodromy

Let \(M\) be a once-punctured torus bundle which is a mod-two homology solid torus. Choose the bundle generator \(t\) along the boundary and let \(\lambda=[x,y]\) be the fibre boundary. The monodromy \(f\) fixes the boundary pointwise and induces \(A\in SL_2(\mathbb Z)\) on fibre homology. The reduction of \(A\) modulo two has order three. Count actual index-\(n\) subgroups with \(b_1(H;\mathbb F_2)=1\); their covers have one cusp. Here \(n\) is odd. [Parity and transfer preliminaries](one-cusp-mod-two-covers.md)

## Finite fibre formula for the whole count

Write \(F=\langle x,y\rangle\). For a degree \(n=eh\) subgroup of \(F\rtimes_f\mathbb Z\), let \(h\) be the index of its time image and let \(B\) be its intersection with \(F\), of index \(e\) there. The subgroup is uniquely \(\langle B,g t^h\rangle\) for a coset \(Bg\) such that \(\psi=c_g f^h\) preserves \(B\). Conversely these conditions suffice. The whole count is
\[
 a_n(M)=\sum_{eh=n}\ \sum_{[F:B]=e}
 \#\{Bg:\ \psi(B)=B,\quad \det(1-\psi_*\mid H_1(B;\mathbb F_2))\ne0\}.
\]
The sum over \(B\) uses actual subgroups. The time coset gives the return monodromy on the connected fibre cover, so the determinant condition follows from the mapping-torus homology sequence. Inner automorphisms of \(B\) act trivially on its homology. Each finite test uses a Schreier graph and a fibre homology space of dimension \(e+1\). Restriction of \(H^1(F;\mathbb F_2)\) to \(B\) is injective since \(e\) is odd. Thus every summand vanishes when \(3\mid h\), when \(A^h\) already has fixed vectors downstairs.

The condition that \(f^h(B)\) be conjugate to \(B\) is the usual lifting criterion for an origami. Schmithüsen's Proposition 1 computes its Veech group using the stabilizer of a subgroup of \(F_2\). Jeffreys–Matheus, Corollary 4.2, treat a fixed hyperbolic matrix and a fixed stratum; the genus below grows with the degree. Neither criterion by itself counts the returning lifts with vanishing fixed homology. [Schmithüsen, *An algorithm for finding the Veech group of an origami*](https://arxiv.org/abs/math/0401185) · [Jeffreys–Matheus, §4](https://seis.bristol.ac.uk/~pk20963/pdf/SL2Z_euler_chars.pdf#page=12)

## Exact count when the longitude acts trivially

For \(C_e=\mathbb Z/e\mathbb Z\), put
\[
 T(e,h)=\sum_{\substack{u\in C_e^\times\\u=1\bmod p\ (p\mid e)}}
 \#\{\ell:\mathbb Z^2\twoheadrightarrow C_e:\ \ell A^h=u\ell\},\qquad T(1,h)=1 .
\]
The number of qualifying subgroups with \(\rho(\lambda)=1\) is exactly
\[
                 \sum_{eh=n,\;3\nmid h}T(e,h)\le\sum_{e\mid n}e^2.
\]
Killing \(\lambda\) gives precisely \(\mathbb Z^2\rtimes_A\mathbb Z\). A subgroup is given by an \(A^h\)-invariant lattice \(D\) of index \(e\) and a coset \(v\in B_0=\mathbb Z^2/D\) for its generator \(v t^h\). The time return acts on one fibre orbit by the affine permutation with linear part \(A^h\) and translation \(-v\). Since the longitude is trivial, connected cusp is equivalent to a full affine cycle.

A finite abelian group of odd order admitting a full affine cycle is cyclic. Otherwise passage to a Sylow subgroup modulo \(p\)-multiples gives a full affine cycle on \(\mathbb F_p^j\) for \(j\ge2\). Its order \(p^j\) exceeds the largest unipotent order \(p^{\lceil\log_p(j+1)\rceil}\) in \(GL_{j+1}(\mathbb F_p)\), which contains the affine group. On cyclic \(C_e\) of odd order a full cycle requires and suffices that the translation be a unit and \(u=1\bmod p\) for every \(p\mid e\). Necessity follows modulo each prime, and sufficiency is the classical linear-congruential-generator full-period theorem. Each qualifying invariant lattice has precisely \(\varphi(e)\) translations and \(\varphi(e)\) choices for identifying its quotient with \(C_e\). The factors cancel as in \(T(e,h)\). A surjection determines its multiplier uniquely. [Hull–Dobell, *Random Number Generators*, §3](https://doi.org/10.1137/1004061)

The connected degree-\(e\) fibre cover caps to an unbranched cover of tori and has \(e\) boundary circles. Their mod-two homology span is the permutation module modulo the sum of the basis vectors. The cyclic permutation of all \(e\) boundary components has no fixed vectors on that span, since \(e\) is odd. On the capped torus the odd-degree lattice inclusion induces a mod-two homology isomorphism. Thus \(3\nmid h\) gives no fibre fixed vectors, and the earlier transfer excludes \(3\mid h\).

For each \(p^j\Vert e\) and multiplier residue \(u\) let \(s_1,s_2\) be the Smith entries of \(A^h-uI\), with \(v_p(0)=\infty\). The local primitive solution count is \(p^{\sum_i\min(j,v_p(s_i))}-p^{\sum_i\min(j-1,v_p(s_i))}\): subtract the solutions divisible by \(p\). Multiply over the primes before summing over multipliers. In particular each contributing \(p\mid e\) divides \(\det(A^h-I)\).

## Complementary genera and Dehn fillings

On a connected cusp the peripheral group acts through a regular abelian group of order \(n\). Thus every cycle of \(\lambda\) has the same width \(w\). Each connected fibre cover has \(e/w\) boundary components and Euler characteristic \(-e\), so its capped genus is \(1+e(1-1/w)/2\). In odd degree this equals one when \(w=1\) and is at least \(1+e/3\) otherwise. In a natural \(A_n\)-action for \(n\ge5\), the image of the normal fibre subgroup has cyclic quotient, so equals the whole simple group. Hence \(h=1,e=n\), and \(w>1\) as the longitude-trivial quotient is solvable. Any such action has lifted fibre genus at least \(1+n/3\).

If \(w=n\), in particular at odd prime degree with nontrivial longitude, the full-cycle centralizer gives \(\rho(t)=\rho(\lambda)^j\) for a unique \(0\le j<n\). The cover therefore extends ordinarily over the slope \(t\lambda^{-j}\). Conversely any actual subgroup of that filled group whose longitude acts as an \(n\)-cycle pulls back to a connected one-cusped degree-\(n\) cover of the exterior. Its first mod-two Betti number exceeds that of the filled cover by exactly one: there is one upstairs torus, and the lifted primitive filling slope is nonzero in mod-two homology since it evaluates to one under the original time character. Thus in this sector the exact count is the sum over the \(n\) slopes of actual index-\(n\) subgroups with vanishing mod-two first Betti number and full-cycle longitude in the corresponding filled groups. No action is repeated across slopes. The closed base groups here vary with degree.

## All knots in the three-sphere

Let \(G\) be the group of any knot in \(S^3\), possibly nonfibered. Let \(\mathcal A=G'/G''\) be its Alexander module, \(t\) meridian conjugation, and \(r=\dim_{\mathbb Q}(\mathcal A\otimes\mathbb Q)\). The number of actual odd-degree \(n\) one-cusped covers with metabelian monodromy and arbitrary upstairs homology is exactly
\[
 \sum_{eh=n}\sum_{\substack{u\in C_e^\times\\u=1\bmod p\ (p\mid e)}}
 \#\{\ell:\mathcal A\twoheadrightarrow C_e:\ \ell t^h=u\ell\}
                       \le\sum_{e\mid n} e^r .
\]
Its prime-power specialization is one, the cyclic cover. For qualifying mod-two homology solid tori this sum is an upper bound; in the once-punctured torus knot case the earlier formula includes the exact homology filter.

Indeed \(G/G''=\mathcal A\rtimes\langle t\rangle\). The preferred longitude lies in \(G''\): its Seifert surface lifts to the infinite cyclic cover, where its boundary is null homologous. Hence one-cusp monodromy in this quotient means that the meridian acts as a full cycle. The subgroup, affine-return and normalization proof for \(\mathbb Z^2\) applies unchanged to \(\mathcal A\). Its square Seifert presentation over \(\mathbb Z[t^{\pm1}]\) has determinant \(\Delta\), where \(\Delta(1)=\pm1\). The presentation matrix is injective integrally and modulo any prime, by its nonzero determinant in the respective Laurent domains; reducing its short exact presentation proves its cokernel has no integral \(p\)-torsion. Over \(\mathbb Q[t^{\pm1}]\) this finitely generated torsion module has finite rational dimension. For a torsion-free abelian group of rational rank \(r\), mod-\(p\) independent elements are rationally independent by clearing and cancelling common factors in any integral relation. Thus \(|\mathcal A/p\mathcal A|\le p^r\), and by successive quotients \(|\mathcal A/e\mathcal A|\le e^r\). This bounds \(|\operatorname{Hom}(\mathcal A,C_e)|\) by \(e^r\). Each epimorphism determines at most one multiplier. [Boden–Friedl, *Metabelian SL(n,C) representations of knot groups*](https://arxiv.org/abs/0803.4329) · [Seifert matrix and Alexander module](https://doi.org/10.1112/TLMS/TLU004)

At degree \(p^k\), for any prime \(p\), the meridian acts as a \(p^k\)-cycle. The image of \(G'\) is abelian and acts regularly modulo its kernel on each of its orbits. These orbits have a common \(p\)-power size by normality. So the abelian image embeds in a product of \(p\)-groups. The full finite monodromy is a \(p\)-group because its quotient by its derived group is generated by the meridian. Every quotient of a knot group has cyclic abelianization, and a finite \(p\)-group with cyclic abelianization is cyclic by the Burnside basis theorem. This proves the prime-power assertion for metabelian monodromy. A transitive solvable group of prime degree embeds in \(\operatorname{AGL}_1(p)\) and is metabelian, so the only one-cusped solvable-monodromy cover in prime degree is again the cyclic one.

The polynomial subgroup growth theorem of Lubotzky, Mann and Segal already bounds the *entire* subgroup growth of this finitely generated solvable finite-rank metabelian quotient polynomially; one may pass to its residually finite quotient, preserving all finite-index subgroups. The divisor sum retains the peripheral condition and gives the exponent from the Alexander module. Natural alternating monodromy remains outside these metabelian results. [Lubotzky–Mann–Segal, *Finitely generated groups of polynomial subgroup growth*](https://ora.ox.ac.uk/objects/uuid%3A2bf5e9ec-fda1-46a6-a777-f2821850dbee)
