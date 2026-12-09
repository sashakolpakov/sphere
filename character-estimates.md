# Character estimates for the prescribed vertex-link count

The symmetric-group formula for oriented gluings uses the relative position of two centralizers on the set of perfect matchings. For the two actual vectors in that formula, almost all of the squared norm lies on irreducible representations well beyond the first-row cutoff used in the counting estimate. The character bounds of Fomin–Lulov and Larsen–Shalev estimate traces of individual permutations. Applying them to the two fixed rotations does not bound this matrix coefficient. [Exact count and first-row estimate](character-count.md)

## The character average at a prescribed link

Write \(d=12N\), \(S=S_d\), \(H=C_S(b)\), \(K=C_S(a_*)\) and \(L=C_S(t_*)\). The pair \((a_*,b)\) gives \(N\) copies of the regular \(A_4\)-action. The set \(\Omega=S/L\) consists of the perfect matchings on the darts. Choose \(g\in S\) with \(gt_*g^{-1}=t\), the matching of the prescribed links. Write \(A_N\) for the number of admissible \(a\) at fixed \(b\), \(T_N=|K\cdot t_*|\), and \(\overline F=A_NT_N/|\Omega|=\exp(O(N))N^{-N}\).

Each even-row partition \(\nu\) contributes once to \(\mathbf C[\Omega]\). Write \(f^\nu\) for its dimension. The projection onto \(L\)-fixed vectors on this constituent has rank one, with unit spanning vector \(u\). Its spherical function is
\[
 \langle u,\rho_\nu(x)u\rangle
 =\operatorname{tr}(\rho_\nu(x)P_L)
 =|L|^{-1}\sum_{\ell\in L}\chi^\nu(x\ell).
\]
The central projection in the matching basis has diagonal \(f^\nu/|\Omega|\), so the contribution to \(F(b,t)\) is exactly
\[
 F_\nu(b,t)=\overline F f^\nu\,\mathbb E\,\chi^\nu(g^{-1}hk\ell),
\]
for independent uniform \(h\in H,k\in K,\ell\in L\). Replacing \(g\) by \(g\ell_0\) for \(\ell_0\in L\) preserves the expectation by the trace identity. A second identity on the same irreducible is \(\|P_HP_K\|_{\rm HS}^2=\operatorname{tr}(P_HP_K)=\mathbb E_{h,k}\chi^\nu(hk)\). This expectation bounds the operator norm squared and omits the prescribed matching. The first expectation retains it. [Perfect-matching representation](https://alco.centre-mersenne.org/articles/10.5802/alco.104/)

For \(f^\nu=N^{(\beta+o(1))N}\) with \(\beta>1.49\), an argument bounding every \(|F_\nu|\) by \(N^{(.49+o(1))N}\) would need the signed expectation to be at most \(N^{-(\beta-1.49+o(1))N}\) in absolute value. Cancellation between different partitions is a separate possibility.

## Consequences and scope of the published bounds

* For \(d=mr\) and \(x\) of cycle type \(m^r\), Fomin–Lulov give \(|\chi^\nu(x)|\le r!m^r(d!)^{-1/m}(f^\nu)^{1/m}\). In particular \(|\chi^\nu(a_*)|,|\chi^\nu(b)|=O(d^{1/3}(f^\nu)^{1/3})\). The average of a **whole conjugacy class** is scalar \(\chi^\nu(x)/f^\nu\) on the irreducible. The averages over \(H\) and \(K\) are projections onto their respective fixed spaces and have eigenvalue one whenever those spaces are nonzero. [Fomin–Lulov, Theorem 1.1](https://www.mathnet.ru/links/986d2ea73d3e3788882c7621f2f373ad/znsl4388.pdf#page=2) · [Liebeck–Shalev, Theorem 2.8](https://www.ma.imperial.ac.uk/~mwl/fuchs.pdf#page=17)
* Larsen–Shalev bound \(|\chi^\nu(x)|\) in terms of the cycle structure of \(x\). For fixed \(m\), at most \(d^{o(1)}\) cycles shorter than \(m\) give exponent \(1/m+o(1)\) on \(f^\nu\). Applying this bound inside the displayed expectation requires the distribution of the **product** \(g^{-1}hk\ell\), including exceptional values. Even at \(g=1\), all three subgroups contain the identity, and their elements can have many different cycle types. [Larsen–Shalev, *Characters of symmetric groups*, Theorem 1.1 and its corollaries](https://doi.org/10.1007/s00222-008-0145-7)
* Liebeck–Shalev’s Theorem 1.14 studies products of independent uniform elements of almost homogeneous conjugacy classes of orders \(m_i\), with fixed number \(r\) of classes and \(\sum 1/m_i<r-2\). Their proof multiplies the scalar class averages and sums the resulting normalized characters. Our three subgroup averages retain their relative positions. Averaging over their independent conjugates would change the count for a prescribed link. [Liebeck–Shalev, Theorem 1.14 and §9](https://www.ma.imperial.ac.uk/~mwl/fuchs.pdf#page=12)

There is an elementary quantitative limitation on distributions close to uniform. Every irreducible character of \(S_d\) satisfies
\[
 \mathbb E_{x\in S_d}|\chi^\nu(x)|\ge d^{-\sqrt d}.
\]
Take the conjugacy class whose cycle lengths are the principal hook lengths \(h_1>\cdots>h_s\) of \(\nu\). Successively removing a rim hook of the largest possible size is unique at every step, leaving the inner Young diagram after each removal. The Murnaghan–Nakayama rule therefore gives character value \(\pm1\). The probability of the class is \(1/\prod h_i\ge d^{-\sqrt d}\), since \(s^2\le d\). Nevertheless every nontrivial irreducible has zero *signed* uniform mean. Consequently even replacing the product measure by exact uniform measure does not yield the required factorial saving by taking absolute values inside the expectation. This example gives no lower bound on the absolute expectation under the actual product measure. [Murnaghan–Nakayama rule, Theorem 4.1](https://msp.org/ant/2025/19-2/ant-v19-n2-p05-p.pdf#page=9)

## The large first-row defects occur in both vectors

Let \(E_{\le\alpha N}\) project onto constituents with first-row defect \(j=d-\nu_1\le\alpha N\). The tableau estimate \(f^\nu\le {d\choose j}\sqrt{j!}\) and the subexponential number of partitions give \(\sum_{j\le\alpha N} f^\nu\le e^{O(N)}N^{\alpha N/2}\). For any nonempty subset \(O\) of matchings write \(v_O=|O|^{-1/2}\sum_{s\in O}\delta_s\). Orthogonal projection and the triangle inequality give
\[
 \|E_{\le\alpha N}v_O\|^2\le |O|\,\frac{\sum_{j\le\alpha N} f^\nu}{|\Omega|}.
\]
For \(O=K\cdot t_*\) we have \(|O|=e^{O(N)}N^{2N}\). With \(|\Omega|=e^{O(N)}N^{6N}\), the squared norm on the left is at most \(e^{O(N)}N^{(\alpha/2-4)N}\). For \(O=H\cdot t\) we have \(|O|\le |H|=3^{4N}(4N)!=e^{O(N)}N^{4N}\), giving \(e^{O(N)}N^{(\alpha/2-2)N}\). For every \(\epsilon>0\), the normalized input therefore has asymptotically all of its squared norm at defect greater than \((8-\epsilon)N\). The normalized vector of any prescribed link has asymptotically all its squared norm at defect greater than \((4-\epsilon)N\). These are statements about the vectors individually. Their inner product is sensitive to the relative position of the centralizers.

There are also large centralizer-fixed spaces at high defect. The dimension of \(\mathbf C[\Omega]^H\) is the number of \(H\)-orbits, at least \(|\Omega|/|H|=e^{O(N)}N^{2N}\). Some even-row constituent consequently has \(H\)-fixed dimension at least \(e^{-O(N)}N^{2N}\), forcing \(j\ge(4-o(1))N\). Taking \(K=H\) for comparison would give operator norm one there. The actual regular \(A_4\)-action specifies which distinct conjugates \(H,K\) occur, information absent from character bounds at \(a_*\) and \(b\) individually.

## A bound for partitions covered mostly by a few rows and columns

For any \(r,c\ge0\) with \(r+c\ge1\), remove the first \(r\) rows and the first \(c\) columns of \(\nu\), leaving a Young diagram of size \(m=\sum_{i>r}(\nu_i-c)_+\). Encode a standard tableau by its \(m\) residual entries, their standardized tableau, and, for each remaining entry, its row among the first \(r\) rows or its column among the first \(c\) columns below those rows. Each row or column in this last list is reconstructed by sorting its entries. The code therefore gives
\[
 f^\nu\le {d\choose m}(r+c)^{d-m}\sqrt{m!}.
\]
In particular, for any fixed bound on \(r+c\), all even-row partitions with \(m\le\eta N\) have combined absolute contribution to \(F(b,t)\) at most \(e^{O(N)}N^{(\eta/2-1)N}\), regardless of first-row defect. This follows from \(|F_\nu|\le\overline F f^\nu\) and the subexponential number of partitions. It includes diagrams with two long rows or long columns whose first-row defect exceeds \(2.98N\).

More generally, if each partition admits some \(r+c\le C N^\gamma\) and \(m\le\eta N\), where \(0\le\gamma\le1/2\), their combined absolute contribution is at most
\[
 e^{O(N)}N^{[12\gamma+(1/2-\gamma)\eta-1]N} .
\]
A diagram with Durfee square of side \(h\) is covered by its first \(h\) rows and first \(h\) columns. Taking \(m=0\) controls in particular all diagrams with \(h\le N^{1.49/12-\epsilon}\) for every fixed \(\epsilon>0\), with upper coefficient strictly below \(.49\). Balanced diagrams with \(h\) of order \(\sqrt N\) remain. This is a bound on the indicated portion of the character sum.

## A lower bound on the norm after omitting the low-defect summands

There is a bound on the norm of the product from below for the **actual** tetrahedral pair. Fix \(\alpha<8/3\), let \(E_>=1-E_{\le\alpha N}\), and specialize to the link with trivial automorphism group at \(N=3q+1\) having exactly \((q-1)!\) oriented realizations. The absolute sum of the complementary contributions is at most \(e^{O(N)}N^{(\alpha/2-1)N}\), negligible compared with \((q-1)!\). The high-defect matrix coefficient on the unit orbit vectors satisfies
\[
 \big|\langle v_{H\cdot t}, E_>v_{K\cdot t_*}\rangle\big|
 =\frac{\sqrt{|H\cdot t|T_N}}{A_NT_N}
    \left|\sum_{j>\alpha N}F_\nu(b,t)\right|
 \ge e^{-O(N)}N^{-5N/3}.
\]
Here \(|H\cdot t|=|H|\) by the trivial link automorphism group, and \(A_N=e^{O(N)}N^{3N}\). This bounds \(\|P_HE_>P_K\|\) from below along the explicit sequence. The interval of defect cutoffs in this argument is limited by the verified factorial lower bound on link realizations. The remaining terms at cutoff \(2.98N\) are uncontrolled by this character-norm argument. The [planar vertex-link separator argument](planar-link-growth.md) independently determines the overall leading coefficient \(1/3\). [Explicit spherical link](link-arch-family.md) · [Absolute sum for low defect](character-count.md)
