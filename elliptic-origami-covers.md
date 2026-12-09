# Counting bundle covers using the elliptic involution

Here “hyperelliptic” refers to the capped origami with the complex structure pulled back from the square torus. The involution must be compatible with the covering map, as proved below; choosing a topological hyperelliptic involution on the abstract surface alone does not meet the hypothesis.

Let \(M\) be a fixed oriented once-punctured torus bundle with \(b_1(M;\mathbb F_2)=1\). Write its capped torus monodromy as the linear map \(A\) fixing the origin \(O\). Its reduction modulo two permutes the three nonzero points of order two cyclically. Consider an odd-degree, one-cusped cover \(Y\to M\) whose coset monodromy is the natural \(A_n\), \(n\ge5\). The normal fibre image equals \(A_n\) because its quotient is cyclic. The capped connected fibre thus gives an origami \(p:X\to T^2\) with trivial deck group, since the centralizer of the natural \(A_n\) in \(S_n\) is trivial. Peripheral transitivity gives a common longitude width \(w\) and \(s=n/w\) points over \(O\), permuted in one cycle by the return. Both \(w,s\) are odd. The fibre genus is \(g=1+(n-s)/2\); \(w=1\) would factor the fibre through an abelian group, so \(g\ge1+n/3\). [Fibre monodromy and the width calculation](odd-one-cusp-fiber-counts.md)

Assume the elliptic involution \(-I:T^2\to T^2\) lifts to \(X\), and write \(h\) for the genus of its quotient. The number of actual index-\(n\) subgroups of this type with quotient genus at most \(h\) is at most
\[
                         C^n(n+1)^{2h}.
\]
In particular, \(h=O(n/\log(n+1))\) gives an exponential upper bound. The estimate includes every hyperelliptic origami in the stated class. The exact mod-two homology test below uses only the quotient surface and the permutation of the branch points of its double cover.

## Recovering the cover from a pillowcase map

Pass to the punctured torus to choose the linear representative of the monodromy. Changes by twists about the compact fibre's boundary disappear after shrinking the boundary to a puncture. They preserve the bundle cover up to the corresponding identification and preserve its peripheral orbits and capped return. The lift \(\iota\) of \(-I\) is unique and satisfies \(\iota^2=1\) since its square is a deck transformation. The lift \(F:X\to X\) of \(A\) defining the return is unique for the same reason. Since \(A\) commutes with \(-I\), the lift \(F\iota F^{-1}\) equals \(\iota\). Existence of \(F\) alone imposes no such lifting assumption for \(-I\).

Set \(S=X/\iota\). The induced map \(S\to T^2/\{\pm I\}\) has degree \(n\) and at most four branch values, the four prescribed pillowcase corners. Over their complement, the map \(X\to S\times_{T^2/\{\pm I\}}T^2\) is an isomorphism: exactly one point in an \(\iota\)-pair projects to each of the two torus lifts. Reinserting punctures with the covering multiplicities recovers \(p\) uniquely. Consequently an unbased pillowcase map determines at most one unbased bundle cover. Each yields at most \(n\) actual subgroups. On a hyperelliptic origami the hyperelliptic involution negates the holomorphic form \(p^*dz\), since invariant holomorphic forms descend to the quotient sphere. Integrating shows that it covers \(z\mapsto-z+c\); the unique torus branch value \(O\) forces \(c=0\).

Lift a fixed tetrahedral triangulation of the pillowcase sphere whose vertices are the four marked corners. The lifted cellular map has \(6n\) edges, and labels of the triangles and their sides from a fixed finite alphabet recover the covering map up to equivalence. Connected rooted maps with \(e\) edges and orientable genus \(j\) number at most \(C_0^e(2e)^{2j}\). Choose a spanning tree and delete a disjoint dual spanning tree. Euler's formula leaves \(2j\) edges in addition to the primal tree. The plane tree and the positions of the \(4j\) additional ends cost an exponential in \(e\); their pairing costs at most \((2e)^{2j}\). The deleted edges reappear as noncrossing chords in the remaining disk face, again at exponential cost. Summing for \(j\le h\), absorbing constant factors since \(j=O(n)\), gives the claimed bound. [Detailed map encoding](graph-manifold-homology-subgroups.md)

## All bundle covers with an elliptic fibre quotient of bounded genus

Let \(M\) now be any fixed oriented once-punctured torus bundle. For all \(n\) and \(h\), the number of actual index-\(n\) subgroups whose connected fibre cover admits an order-two lift of \(-I\) with quotient genus at most \(h\) is at most \(C^n(n+1)^{2h}\). This counts every cusp number, permutation group and first Betti number. The ambient return may permute the possible lifts of \(-I\).

Write \(\pi_1(M)=F_2\rtimes_f\langle t\rangle\), let \(d\) be the index of the time image of the subgroup, and set \(e=n/d\). Its intersection \(B\) with \(F_2\) is the subgroup of a connected degree-\(e\) fibre cover. The pillowcase reconstruction counts at most \(C_0^e(e+1)^{2h}\) unbased fibre covers admitting at least one such involution: each quotient map reconstructs its fibre cover, even if the same cover admits several choices. In fact each unbased fibre cover contributes either zero or exactly \(e\) actual bundle subgroups for this \(d\). To see this, set \(D=N_{F_2}(B)/B\). There are \(e/|D|\) conjugates of \(B\) in \(F_2\). If \(f^d(B)\) is conjugate to \(B\), the elements \(g\) with \(gf^d(B)g^{-1}=B\) form the set \(N_{F_2}(B)g_0\) for any one solution \(g_0\), so there are exactly \(|D|\) possible return cosets \(Bg\) for each conjugate. They yield exactly the subgroups \(\langle B,gt^d\rangle\) with the given intersection; otherwise there are none. Summing \(eC_0^e(e+1)^{2h}\) over \(e\mid n\) proves the estimate. [Fibre and time subgroup correspondence](odd-one-cusp-fiber-counts.md)

In particular all covers whose capped connected fibre is hyperelliptic of genus at least two satisfy the exponential bound \(C^n\). Its hyperelliptic involution covers \(-I\) by the holomorphic-form argument above. Every affine return \(F\) commutes with it: \(F\iota F^{-1}\) has derivative \(-I\) in translation charts, so it extends holomorphically across the cone points. Its quotient has genus zero by topological conjugacy, and the holomorphic hyperelliptic involution of a curve of genus at least two is unique. The exact homology test below uses the odd one-cusp hypotheses and the return action on torus two-torsion from the first section.

### Return orbits and an exact positive series

The cancellation of deck-group factors has a general formulation. Let \(F\) be any finitely generated group, \(f\in\operatorname{Aut}(F)\), and \(G=F\rtimes_f\mathbb Z\). Write \(b_e(f^d)\) for the number of \(F\)-conjugacy classes of index-\(e\) subgroups fixed by \(f^d\). The same fibre and return-coset argument gives
\[
                    a_n(G)=\sum_{ed=n}e\,b_e(f^d),
\]
where \(a_n\) counts actual subgroups. If \(o_{e,\ell}\) counts the \(f\)-orbits of length \(\ell\) on these conjugacy classes, then \(b_e(f^d)=\sum_{\ell\mid d}\ell o_{e,\ell}\), so as formal series
\[
 \exp\!\left(\sum_{n\ge1}\frac{a_n(G)}n z^n\right)
              =\prod_{e,\ell\ge1}(1-z^{e\ell})^{-o_{e,\ell}}.
\]
Each coefficient is a finite calculation. Equivalently, the coefficient of \(z^n\) on the left is \(|\operatorname{Hom}(G,S_n)|/n!\). For each conjugacy class of an \(F\)-action fixed by \(f\), the choices of an intertwining permutation form a torsor for its centralizer; its normalized contribution is one. Such an action contains every transitive type in an \(f\)-orbit with the same multiplicity, giving the product directly.

Both identities retain any \(f\)-invariant class of connected \(F\)-covers by keeping only its transitive types. The existence of an order-two lift of \(-I\) with a given quotient-genus bound is invariant under the torus mapping class, since it commutes with \(-I\). The pillowcase estimate above therefore controls an explicit subseries of this positive product. A first-homology condition on the total bundle cover also depends on the return lift and is not imposed merely by deleting fibre orbits from this product; the separate homology test below retains that condition.

## The mod-two homology test

Let \(D\subset S\) be the branch set of \(X\to S\), identified with \(\operatorname{Fix}(\iota)\). The return descends to \(\bar F:S\to S\), inducing a permutation \(P\) of \(D\). Put \(\chi_V(t)=\det(tI-F_*|V)\), using the appropriate return on each space, over \(\mathbb F_2\). Then
\[
 \chi_{H_1(X)}(t)=\chi_{H_1(S)}(t)^2\frac{\prod_{c\text{ cycle of }P}(t^{|c|}-1)}{(t-1)^2}.
\]
For the proof, give \(S\) a cellular structure with all branch points as vertices. The transfer on relative chains sums the two lifts of every cell away from \(D\). Over \(\mathbb F_2\) this gives a natural exact sequence
\[
 0\to C_*(S,D)\longrightarrow C_*(X)\longrightarrow C_*(S)\to0.
\]
Cellular subdivision yields natural maps on homology for the commuting homeomorphisms. Equivalently the sequence uses singular simplices subordinate to lifted triangulations and common refinements for the two triangulations related by the return. The pushforward of the absolute fundamental class has degree two and vanishes. Since \(D\ne\varnothing\), the long exact sequence yields \(0\to H_2(S)\to H_1(S,D)\to H_1(X)\to H_1(S)\to0\). Using also the exact sequence of \((S,D)\) gives the displayed identity, with one trivial factor removed for each of \(H_2(S),H_0(S)\).

On the \(s\) points above \(O\), the involution commutes with a full odd cycle, hence fixes each point. Over each of the three other torus points of order two it acts on \(n\) regular points and has an odd number \(v\) of fixed points. The value of \(v\) is the same over all three, by the cyclic action of \(A\). Every fixed point occurs over one of these four values. The branch permutation therefore has the one odd cycle of length \(s\) over \(O\), and permutes the other \(3v\) points separately. Riemann–Hurwitz gives
\[
              |D|=s+3v=2g+2-4h,\qquad 3v=n-2s+4-4h.
\]
In characteristic two a permutation cycle of length \(j\) contributes precisely \(2^{v_2(j)}\) to the multiplicity of the eigenvalue one. Consequently \(F_*\) on \(H_1(X;\mathbb F_2)\) has zero fixed-vector space exactly when both of the following hold.

1. \(\bar F_*\) has zero fixed-vector space on \(H_1(S;\mathbb F_2)\).
2. All the \(3v\) points over nonzero torus two-torsion form a single cycle. Equivalently, \(F^3\) acts transitively on the \(v\) fixed points over any one of those torus points.

Indeed a nonempty permutation of the odd-sized set of remaining points contributes at least one, and it contributes exactly one precisely for a single odd cycle. In the punctured fibre the extra boundary homology is the permutation module on the \(s\) punctures modulo its constant vector. Its characteristic polynomial at one is nonzero since the length-\(s\) cycle is odd. The mapping-torus sequence now makes conditions 1 and 2 equivalent to \(b_1(Y;\mathbb F_2)=1\). For hyperelliptic \(X\) the second condition suffices. In the full-width case \(s=1\) the integer \(v\) forces \(h\equiv n+2\pmod3\), so hyperelliptic full-width covers require \(n\equiv1\pmod3\), even before the homology test.

## Full width and the Goulden–Jackson formula

If \(h=0\) and \(w=n\), the number of qualifying actual subgroups is zero unless \(n=3k+1\), and in that residue class is at most
\[
               n^2\operatorname{Cat}_k^3=O(4^n n^{-5/2}),
            \qquad \operatorname{Cat}_k=\frac{(2k)!}{k!(k+1)!}.
\]
The expression counts **all** rooted pillowcase maps with the required four ramification profiles exactly. The return and mod-two requirements select a subset.

At the unique point over the origin the descended map has local degree \(n\): taking the double quotient divides by the same local factor two on each side. The other three corners have profiles \(1^{k+1}2^k\), since \(v=(n+2)/3=k+1\). Their three monodromies are involutions. Place an edge for each transposition and colour by its corner. Transitivity and the total of \(3k=n-1\) edges make this a tree with each colour a matching. Conversely, the product of such three involutions is a full cycle: in multiplying its constituent transpositions in colour order, each new edge joins two different components of the preceding forest, thus merges two cycles. The colours and tree with a marked sheet determine the monodromy triple up to pointed isomorphism.

Equivalently the marked sheet and successive powers of that full cycle give the unique labelling fixing its product as \((1,2,\dots,n)\) and its root as \(1\). This is exactly the minimal-factorization connection coefficient of Goulden and Jackson. In their formula each profile contributes \((2k)!/((k+1)!k!)\), and the three ordered factors supply \(n^2\). A choice of basepoint on the punctured torus over the pillowcase basepoint identifies the marked sheet before and after normalized base change, so the count applies directly to actual bundle subgroups. [Goulden–Jackson, *The combinatorial relationship between trees, cacti and certain connection coefficients for the symmetric group*, §3](https://www-users.cse.umn.edu/~reiner/Classes/Math8680Fall2014Papers/GouldenJacksonOnCacti.pdf#page=6) · [Zagier's character-theoretic proof, equation (29)](https://people.mpim-bonn.mpg.de/zagier/files/tex/ApplRepTheoryFiniteGroups/fulltext.pdf#page=14)

Thus the majorant can be evaluated without knowing which trees admit the specified hyperbolic return. Whether infinitely many qualifying degrees occur for a single fixed hyperbolic return in this sector is left open here.

## Relation to origami enumeration

Schmithüsen's Proposition 1 tests lifting by stabilizing the conjugacy class of the free subgroup for the origami. The fixed-point distribution over the four torus two-torsion points is the classical Hubert–Lelièvre–Kani invariant in the hyperelliptic setting. The permutation of those points by the return is additional data for the mapping torus. [Schmithüsen, *An algorithm for finding the Veech group of an origami*](https://arxiv.org/pdf/math/0401185) · [Jeffreys–Matheus, §1](https://seis.bristol.ac.uk/~pk20963/pdf/SL2Z_euler_chars.pdf)

Jeffreys–Matheus, Corollary 4.2, exclude a fixed hyperbolic matrix from origami Veech groups at sufficiently large degree in a fixed stratum in their setting. Here the varying fibre genus is at least \(1+n/3\). Eskin–Okounkov's pillowcase quasi-modularity theorem treats weighted coverings with specified ramification profiles. Its hypotheses do not impose a lift of the specified return and its action on mod-two homology. The elementary map count above is uniform in the quotient genus. It gives no exponential upper for fibres without an elliptic lift or with unrestricted quotient genus. [Jeffreys–Matheus, Corollary 4.2](https://seis.bristol.ac.uk/~pk20963/pdf/SL2Z_euler_chars.pdf#page=12) · [Eskin–Okounkov, *Pillowcases and quasimodular forms*](https://arxiv.org/abs/math/0505545)
