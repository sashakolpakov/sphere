# Shuffling a low cohort into the outer slots of a portal certificate

Take two arbitrary [two-face portal certificates](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md), on consecutive natural blocks of sizes \(m,n\ge1\). Keep each block's internal outer order and choose any stable interleaving. If the high block's active outer prefixes have length at most \(p\) in its given free basis, every interleaving admits a certificate with weighted cost
\[
                     W_{\rm mix}\le W_L+W_H+(6m+2)p .
\]
Thus a single stable interleaving into arbitrarily many high slots carries an additive price controlled by the low block size and the actual high prefix lengths. On a fixed pair of parents the \(\binom{m+n}{m}\) resulting orders are distinct. The identities below retain the local prices when the sampled prefixes are all near a common point in the free group.

Write \(A_i\) for the signed active words, \(B_i\) for the neutral words including \(B_0\), \(Q_i=B_i\cdots B_h\), \(Q_{h+1}=1\), and \(Y\) for the outer-order product of the \(A_i\). The two face equations are equivalent to
\[
 B_0=Y^{-1}Q_1^{-1},\qquad
                    Y=\prod_{i=1}^h Q_i^{-1}A_iQ_i
\]
with the latter product in natural order. Every based band word can be freely recovered from the \(A_i,Q_i\).

Work in the free product of the children's free groups with their given bases. For each low label \(i\) let \(P_i\) be the **inverse** of the product of all high active letters before it in outer order. Put \(P_*=Y_H^{-1}\) and \(P_b=Q_1^H\). For any high-group word \(T\), write \(S_i=P_iT^{-1}\), \(S_*=P_*T^{-1}\), \(S_b=P_bT^{-1}\). Assign the low labels of the enlarged certificate
\[
           A_i=S_i A_i^L S_i^{-1},\qquad Q_i=S_iQ_i^L T .
\]
Keep the high \(A,Q\) words as given, shifting only their label indices. The mixed active product in any outer prefix is
\[
                  T^{-1}Y_L^{\rm prefix}T\,Y_H^{\rm prefix}.
\]
This follows by moving each accumulated high product through the next conjugated low letter. In the natural product of the conjugates, the low factors likewise give \(T^{-1}Y_LT\), then the high factors give \(Y_H\). The two face equations hold. The mixed \(A,Q\) contain the high certificate's \(A,Q\), hence generate the high free factor. Removing high words from the low formulas then gives \(A^L,Q^L\), proving surjectivity. Killing the high active words normally kills the high factor, and the surviving low active words normally kill the low factor. The geometric compiler therefore supplies the connected green cut and the sphere conclusion.

The neutral words, including **both** junction endpoints, are exactly
\[
\begin{aligned}
 B_0&=S_* B_0^L S_1^{-1},\\
 B_i&=S_i B_i^L S_{i+1}^{-1} &&(1\le i<m),\\
 B_m&=S_m B_m^L S_b^{-1},\\
 B_{m+j}&=B_j^H &&(1\le j\le n).
\end{aligned}
\]
In particular the last low neutral need not be trivial. The old high \(B_0^H=P_*P_b^{-1}\) drops out of the inventory. In the right-invariant word metric \(d(U,V)=|UV^{-1}|\), this yields
\[
 W_{\rm mix}\le W_L+W_H+6\sum_{i=1}^{m}d(P_i,T)
    +d(P_*,T)+d(P_b,T)-d(P_*,P_b).
\]
Each low prefix is charged four times for the conjugation of an active word of weight two and twice for its two neutral neighbours. The final three terms equal twice the distance of \(T\) to the geodesic between \(P_*\) and \(P_b\) in the free Cayley tree with this metric. At \(T=1\) they are at most \(2|P_*|\), even when \(Q_1^H\) is long. This proves the opening bound. For the [increasing filling](dual-band-words-of-the-increasing-portal-filling.md) in its global outer prefix basis, \(P_b\) is the inverse active prefix strictly before the least high label. The nonidentity whole prefix and this proper prefix use distinct basis letters. Thus the baseline correction is exactly zero and the bound improves to \(W_L+W_H+6m\).

For \(T=1\) the inverse active prefix in the mixed certificate is the high inverse prefix times the low inverse prefix, evaluated in independent free factors. Its length is the **sum** of their lengths at that location, so the new maximum is at most \(p_H+p_L\). For nontrivial \(T\) the literal mixed inverse prefix is \((Y_H^{\rm prefix})^{-1}T^{-1}(Y_L^{\rm prefix})^{-1}T\). This describes exactly what remains available for another stage. The formulas alone give no fixed prefix bound under arbitrarily many unrestricted shuffles. [Related bounds for direct sums, skew sums and inflation trees](prefix-transport-on-portal-inflation-trees.md)

## Exact potential for repeated singleton insertions

Take a single low label with active word \(x\), a new free generator, and \(Q_1^L=1\). Choose the high prefix \(T\) of its actual slot as the pivot, with the inverse-prefix convention above. In the output, its active word is exactly \(x\). The only changed neutral words are the old baseline \(B_0^H\) replaced by
\[
              B_0'=P_*T^{-1} x^{-1},\qquad B_1'=TP_b^{-1}.
\]
Here the high band labels shift by one place in the natural order. Since \(x\) is private, the resulting certificate price is an equality
\[
      W'-W=3+2\operatorname{dist}(T,[P_*,P_b]).
\]
Writing \(\ell=|B_0|=d(P_*,P_b)\), the two new endpoints are \(P_*'=P_*T^{-1}x^{-1}T\) and \(P_b'=T\), hence \(\ell'=d(P_*,T)+1\). Subtracting the baseline change gives
\[
     W'-W=2+\ell'-\ell+d(T,P_b),\qquad
     W_k=W_0+2k+\ell_k-\ell_0+\sum_{j=1}^{k}d(T_j,P_{b,j-1}).
\]
The preceding equations refer to the exact supplied face-word inventory; the physical compiler can discard additional curves. A chosen slot on the old baseline therefore raises this inventory by three. At other slots the distance accounts exactly for the extra word length.

There is a record of the previous choice in the new metric. Immediately before the newly inserted \(x\), the actual inverse outer prefix is still its former value \(T=P_b'\). Before the next insertion, the distance between this distinguished gap and a candidate's prefix is the reduced length of the intervening outer subword, up to inversion. Each earlier singleton letter in that subword occurs once and is independent of the other singleton letters and the original high words. It survives reduction. In particular the distance pays at least the number of earlier singleton sites passed in the outer order.

For a fixed host of size \(n\), write \(S=\sum_j d(T_j,P_{b,j-1})\). The final order projected to the young labels is determined by the signed changes in the gap rank among already inserted labels: the prior distinguished gap is just before the most recent label. The magnitude at each step is at most the distance just charged. There are at most \(2^k\binom{S+k}{k}\) possible such signed records of total magnitude at most \(S\). Marking which final positions belong to the original host gives at most another \(\binom{n+k}{k}\) interleavings. Thus the number of distinct orders from this fixed-basis singleton operation is at most exponential in \(n+k+S\), and hence in \(n+W_k\), since \(W_0\ge\ell_0\). This counts orders by the literal certificate price above. It does not compare the prices after changing the common free basis or pruning the final curves.

The checker compiles all interleavings of every pair of child orders through total size five. The second version of each example changes the high pivot and right-multiplies the child \(Q\) words by their respective outer products, so the junction checks also include nontrivial last neutral words. It checks both prefix formulas, the baseline subtraction, physical connectedness and the red quotient. An additional eight successive singleton insertions verify the exact telescoping identity and the charge for passing earlier singleton sites. Run `PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_stable_portal_word_shuffles.py`. [Verifier](verify_stable_portal_word_shuffles.py)

## Entropy of sparse insertions into a large host

Take an increasing host certificate in its outer prefix basis and insert \(k\) low entries in natural order. For the low certificate use \(A_i=X_{i-1}^{-1}X_i\), \(X_0=1\), all \(Q_i=1\). Its weighted cost is \(4k-1\) and its own prefix bound is one. The mixed certificate adds at most \(10k-1\) to the host word cost. Including the \(6k\) new fixed crossings, its tetrahedron budget exceeds the host certificate's budget by at most \(128k\). There are \(\binom{h+k}{k}\) choices on each size-\(h\) host, and restriction to the high labels recovers the old order. For \(k=o(h)\) the registered gain per additional tetrahedron budget is at least \(\log(h/k)/128\). Counting unmarked spheres over a common budget loses only a polynomial factor from the output size and the register inverse.

In particular suppose such a host stock has \(\log |\mathcal H_h|\ge\alpha h+o(h)\) and uses at most \(Ch+o(h)\) downstairs crossings. With \(k=\lfloor\epsilon h\rfloor\), the certified logarithmic count per tetrahedron is at least
\[
   \frac{\alpha+(1+\epsilon)\log(1+\epsilon)-\epsilon\log\epsilon}
        {8(C+16\epsilon)}
\]
in the limit inferior along the stock sizes, with the tetrahedron count understood as a cumulative budget. For every sufficiently small fixed \(\epsilon>0\) this strictly improves the original certificate \(\alpha/(8C)\), since the new entropy has leading term \(\epsilon\log(1/\epsilon)\) and the added cost is linear in \(\epsilon\). The \(h\) original entries still consume their full budget. Repeating this improvement at an unbounded total rate would require control of the new prefix costs over successive generations.
