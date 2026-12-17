# Summing finite-group tests over all pairings of one fixed plane map

Fix the [one-map presentation](pairing-the-edges-of-one-plane-map-in-the-universal-commutator-sum.md) on \(4m\) darts with rotation \(A\), reversal \(c\), and variable signed edge pairing \(h\). Write \(K=hAhA^{-1}\), \(k(h)=\#\mathrm{cycles}(K)\), and \(Q_h\) for the native group. For every finite group \(G\) of order \(q\) and integer \(s\ge1\), the exact moment
\[
                 M_G(s)=\sum_h (sq)^{k(h)}|\operatorname{Hom}(Q_h,G)|
\]
has an expression with no sum over pairings. On the individual named map it takes \(q^{2m-1}(sq)^{8m}\operatorname{poly}(m,\log(2sq))\) operations given the group table. This is exponential in \(m\) for a fixed target and palette, while the number of pairings is \((2m)!/m!\).

Assign \(z_e\in G\) to every edge, with \(z_{e_*}=1\) on one root, and put \(d_i=z_{e(i)}^{-1}z_{e(A^{-1}i)}\). At each dart \(j\) independently choose \(t_j,v_j\in G\times[s]\). Right multiplication by \(d\in G\) acts on the group coordinate alone. The dart type is
\[
                  D_j=(t_j,v_j,\ t_{Aj}d_{Aj},v_{Aj}).
\]
Its mate type swaps the first pair and the last pair of entries. The map-edge type is the unordered pair of the two dart types. Write \(n_U\) for its multiplicity, \(\bar U\) for its mate, and \(a_U=2\) if its entries agree or \(1\) otherwise.

Sum over these labels. The summand is zero unless \(n_U=n_{\bar U}\) and every self-mate type has even multiplicity. Otherwise use
\[
 \prod_{\{U,\bar U\},\,U\ne\bar U} n_U!\,a_U^{n_U}
          \ \prod_{U=\bar U}(n_U-1)!!\,a_U^{n_U/2}.
\]
Each unordered pair of distinct mate types occurs once. Indeed \(D_{hj}=\overline{D_j}\) is equivalent to \(v_j=t_{hj}\) and \(v_{Ahj}=t_{Aj}d_{Aj}\) at every \(j\). With \(i=Aj\) this gives \(t_{Ki}=t_id_i\). Each orbit has exactly \(sq\) possible starting labels if its ordered product of differences is the identity, and zero otherwise. These are the rooted relators of \(Q_h\), including their order in a nonabelian target. Each compatible \(t\) fixes \(v\) uniquely. Conversely, for fixed labels, distinct mate types pair by bijections, self-mate types pair by perfect matchings, and each edge pair allows \(a_U\) dart alignments. This gives the displayed product.

For a fixed finite simple \(T\), use \(G=H\) and \(s=|T|/|H|\) for each subgroup \(H\le T\). The cycle weight is common. Subgroup-lattice Möbius inversion now gives
\[
 \frac{1}{|\operatorname{Aut}T|}
   \sum_{H\le T}\mu(H,T)\,M_H(|T|/|H|)
       =\sum_h |T|^{k(h)}
                      \frac{|\operatorname{Epi}(Q_h,T)|}{|\operatorname{Aut}T|}.
\]
On the right each distinct kernel with quotient \(T\) is counted once per pairing before applying the weight. These are the surjective returns seen from one specified block of the [two-block action](odd-central-elements-and-two-block-tests-in-the-pairing-sum.md#what-remains-detectable-by-two-block-permutation-actions). For fixed \(T\) the weight lies between one and \(|T|^{4m}\), so it preserves the exponential versus superexponential distinction for any selected set of pairings. The formula measures the first moment of the obstructions. Counting pairings where all obstructions vanish still requires an estimate of their overlap and control of the targets used.

[Direct pairing and inventory checks](verify_fixed_map_finite_group_moment.py)
