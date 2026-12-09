# Homology-restricted counts near cyclic extensions of virtually free groups

Let \(\Gamma\) be fixed and finitely presented. Let fixed words \(w_j\) give a quotient
\[
 Q=\Gamma/\langle\!\langle w_j\rangle\!\rangle,
 \qquad 1\longrightarrow\langle z\rangle\cong\mathbb Z
       \longrightarrow Q\longrightarrow B\longrightarrow1,
\]
where \(B\) is virtually free. For an actual index-\(n\) subgroup \(H\), put
\(k(H)=\sum_j|\operatorname{supp}\rho_H(w_j)|\) in its coset action. For every field \(F\), \(n\ge2\) and \(b,k\ge0\),
\[
 \#\{H:[\Gamma:H]=n,\ b_1(H;F)\le b,\ k(H)\le k\}
                  \le e^{Cn}(n+1)^{b+Ck}.                 \tag{1}
\]
The constant depends on the fixed presentation, words and extension. Also,
\[
 \sum_{\substack{[\Gamma:H]=n\\k(H)\le k}}
          q^{-b_1(H;F)}\le e^{Cn}(n+1)^{Ck},\qquad q\ge n+1. \tag{2}
\]

This extends the [product and sign-action theorem](homology-near-seifert-product.md). It includes fixed Seifert groups with nonempty boundary and infinite fibre, including exceptional fibres, since their base orbifold groups are virtually free. It does not require a nearby exact action of \(Q\). Such a repair need not exist: already \(F_2\times\mathbb Z\) is not stable in permutations. The repair below acts on the set of fibre cycles and uses stability of \(B\). [Lazarovich--Levit, introduction, Theorem A and Remark 7.1](https://ems.press/content/serial-article-files/30267?nt=1)

## A linear-algebra comparison

Fix a finite presentation of \(\Gamma\). Suppose \(U,W\) are rational \(\Gamma\)-modules, with linear maps \(j:W\to U\), \(p:U\to W\), \(pj=1\), not necessarily module maps. If, for every generator, both errors
\[
        \rho_U(s)j-j\rho_W(s),\qquad
        p\rho_U(s)-\rho_W(s)p
\]
have rank at most \(t\), then
\[
                 h^1(\Gamma;W)\le h^1(\Gamma;U)+C_\Gamma t. \tag{3}
\]
Use the generator and Fox cochain matrices \(D^0,D^1\), applying \(j,p\) in every coordinate to obtain \(J^i,P^i\). Telescoping fixed words gives
\[
 \operatorname{rank}(D_U^1J^1-J^2D_W^1)\le C_1t,\qquad
 \operatorname{rank}(P^1D_U^0-D_W^0P^0)\le C_2t.
\]
Restrict \(Z^1(W)\) to the kernel of the first error, losing at most \(C_1t\) dimensions. Its image under \(J^1\) consists of cocycles. If \(J^1v=D_U^0u\), applying \(P^1\) shows that \(v\) lies in \(B^1(W)+\operatorname{im}(P^1D_U^0-D_W^0P^0)\). Thus the kernel of its map to \(H^1(\Gamma;U)\) has dimension at most \(\dim B^1(W)+C_2t\). This proves (3). No asphericity is needed in degree one.

## Permutations of the fibre cycles

Choose a finite presentation \(B=\langle x_1,\ldots,x_r\mid r_1,\ldots,r_v\rangle\) and lifts to \(Q\). Conjugation on \(\langle z\rangle\) has signs \(\epsilon_i\in\{1,-1\}\). The lifted base relators are powers of \(z\), giving
\[
 Q=\langle z,x_1,\ldots,x_r\mid
 x_i z x_i^{-1}=z^{\epsilon_i},\quad r_j(x)=z^{a_j}\rangle. \tag{4}
\]
Indeed the displayed group maps onto \(Q\), has cyclic kernel over \(B\), and maps injectively on this kernel because the image of \(z\) has infinite order.

Lift these generators to \(\Gamma\), supplementing them by finitely many generators \(t_j\) mapping to the identity in \(Q\): subtract from each original generator a word in the chosen lifts with the same image. Every \(t_j\) and lifted relation in (4) is a fixed product of conjugates of the \(w_j^{\pm1}\). Their total supports in the original exact action are therefore \(O(k)\).

Let \(c\le n\) count the cycles of \(\rho(z)\). A source cycle on which \(x_i z=z^{\epsilon_i}x_i\) holds at every sheet maps bijectively onto an entire cycle of the same length, with cyclic order preserved or reversed. Each \(x_i\) gives a partial bijection on the cycles, missing \(O(k)\) source and target vertices. Complete it arbitrarily to a permutation \(\alpha_i\).

These permutations violate each base relator on only \(O(k)\) cycle vertices. At most \(O(k)\) initial cycles encounter an artificially completed step along its fixed word. On every other cycle the path follows the original sheet permutations; if it ends at a different cycle, the lifted word \(r_j(x)z^{-a_j}\) moves every sheet of that initial cycle. There are at most \(O(k)\) such cycles. Linear permutation stability of the fixed virtually free group repairs \(\alpha\) to an exact, possibly disconnected \(B\)-action \(\beta\) on the same \(c\) vertices, changing \(O(k)\) generator entries. For \(k\) comparable to or larger than \(c\), comparison with the trivial action gives this bound directly. [Lazarovich--Levit, Theorem A and Remark 7.1](https://ems.press/content/serial-article-files/30267?nt=1#page=16)

## The homology bound stays on the original subgroup

Put \(U=\mathbb Q^n_\rho\) and \(W=\mathbb Q^c_\beta\), the latter a \(\Gamma\)-module through \(\Gamma\to B\). Let \(j\) assign a constant value to every sheet in a fibre cycle, and let \(p\) average over that cycle. Then \(pj=1\).

Outside \(O(k)\) exceptional source and target cycles, a generator \(x_i\) bijects whole equal-length cycles as prescribed by \(\beta_i\). Both inclusion of constants and averaging intertwine there. In the inclusion error only \(O(k)\) cycle columns can be nonzero, and in the averaging error only \(O(k)\) cycle rows can be nonzero. Their ranks are \(O(k)\), regardless of the lengths of these cycles. The errors for \(z\) vanish. For \(t_j\) their ranks are at most its support.

Apply (3), Shapiro to the original transitive action, and injectivity of inflation along \(\Gamma\twoheadrightarrow B\). Shapiro on the separate \(\beta\)-orbits gives
\[
 \sum_{O\in B\backslash\{1,\ldots,c\}}b_1(B_{o_O};\mathbb Q)
 =h^1(B;W)\le h^1(\Gamma;W)
 \le b_1(H;\mathbb Q)+Ck.                              \tag{5}
\]
This compares actions on different sets. It does not pass to a finite-index subgroup of \(H\) or assume that first homology remains small in such a cover.

## Reconstruction and counting

A fixed virtually free group has at most \(C^a(a+1)^h\) actual index-\(a\) subgroups with rational first Betti number at most \(h\). Its possibly disconnected actions on \(c\) points with total orbit-stabilizer Betti number at most \(h\) consequently admit an unlabelled encoding with at most \(e^{Cc}(c+1)^h\) records. Order the orbit sizes and allocate their Betti numbers, whose actual total is \(O(c)\). Choose a fixed numbered representative for each connected orbit. Compositions and allocations cost exponentially, and no factorial is added. [Virtually free bound](finitely-presented-homology-growth.md)

Record \(\beta\) using (5), assign positive cycle lengths \(l_v\) with sum \(n\), and give each cycle coordinates modulo its length. These length assignments cost exponentially. Mark the exceptional source cycles. For every nonexceptional cycle the target under \(x_i\) is prescribed by \(\beta_i\); the original map needs only an offset and the fixed sign. All these offsets cost at most \(\prod_v l_v^r\le e^{rn}\).

An exceptional cycle that still maps as a whole cycle needs a target vertex and an offset, at cost at most \((n+1)^2\). There are \(O(k)\) such cycles. On a cycle with \(d>0\) failures of the sign-correct adjacent-arrow relation, cut after those failures. Each of its \(d\) nonempty cyclic intervals maps to consecutive coordinates in one target cycle. A run is determined by source start, length, target cycle and target start. Their total number is \(O(k)\), so their records and ordering cost \((n+1)^{O(k)}\). The moved entries of the \(t_j\) have the same cost. Exceptional sets, size choices and a distinguished sheet cost \(e^{O(n)}\); there are only \(O(n)\) possible runs and exceptional entries.

These records reconstruct all original generator permutations when the intervals are consistent. Discard records that fail to give an exact transitive action. Marking a sheet specifies the actual subgroup. This proves (1) over \(\mathbb Q\). For every field \(F\), \(b_1(H;\mathbb Q)\le b_1(H;F)\), so the same cutoff holds. Summing the \(O_\Gamma(n)\) Betti strata gives (2).

## Scope for sphere counting

The [ordered-pair theorem](adjoint-boundary-count.md) forces the sum of the supports of two meridian squares and all other meridians to be \(O_K(1+D/m)\), where \(D\) is the adjoint first cohomology dimension. If the corresponding fixed two-arc order-two quotient is virtually free or an extension as above, its actual degree-\(m\) count with \(D\le A m^2/\log(m+1)\) is \(\exp(C_{K,A}m)\). There are finitely many pairs for a fixed parent. The estimate uses the original point-stabilizer homology bound and includes nonnormal actions.

The extension criterion is algebraic. General hyperbolic two-string quotients and the large-adjoint sector remain outside the estimate, as do the separate issues in transferring a one-boundary count to the universal parent. The unrestricted exponential sphere bound remains open.

### Finite extensions and Seifert-fibered tangle doubles

The estimate also applies whenever the fixed quotient \(Q\) has a finite-index subgroup \(P\cong\mathbb Z\times F_r\). For \(r\ge2\) take \(A=\operatorname{core}_Q(P)\), a finite-index normal subgroup lying in \(P\). The projection of \(A\) onto \(F_r\) has finite index. It contains powers of two distinct free generators, whose centralizers intersect trivially. It follows that
\[
    Z(A)=A\cap(\mathbb Z\times1)\cong\mathbb Z,
    \qquad A/Z(A)\cong\operatorname{pr}_{F_r}(A).
\]
The center is characteristic in \(A\) and therefore normal in \(Q\). Since \(A/Z(A)\) is free of finite index in \(Q/Z(A)\), the hypotheses of (1) hold for \(Q\) itself. For \(r=0,1\) the quotient is virtually polycyclic and the corresponding sparse-relator estimate holds even without a homology cutoff. [Virtually polycyclic quotients](sparse-relations-polycyclic-count.md)

In particular suppose the double cover \(M_2\) of the ball branched on the two selected arcs is Seifert fibered. Its boundary is a torus. A compact orientable Seifert manifold with nonempty torus boundary is finitely covered by \(S^1\times\Sigma\), where \(\Sigma\) has nonempty boundary. Indeed one can take a genuine orientable surface cover of the Seifert base, remove any fibre-orientation character by a further double cover, and use \(H^2(\Sigma;\mathbb Z)=0\) to trivialize the circle bundle. The disk and annulus cases give the low ranks already covered. The sign character sending the two order-two arc meridians to the nontrivial element of \(C_2\) gives an index-two inclusion \(\pi_1(M_2)\le Q\) for the order-two tangle orbifold. Therefore this full orbifold quotient is virtually \(\mathbb Z\times F_r\), and the exponential estimate in the preceding section applies. No finite-cover estimate for the Betti number of the original point stabilizer is needed. [Aschenbrenner–Friedl–Wilton, *Decision problems for 3-manifolds and their fundamental groups*, Seifert case](https://www.mat.univie.ac.at/~maschenbrenner/pdf/decision_problems_052314_submitted%20version.pdf#page=20)
