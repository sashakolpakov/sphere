# Uniform later crossing changes preserve a factorial stock

In the [rectangular construction](insertion-digits-from-one-meridian-class.md) the position \(d_i\) of the current donor among the previously processed ones is the number of earlier ranks below its rank \(r_i\). A later slit may separate the two directions used to close an old probe. There is substantial room for the resulting linking changes. Even **one signed unit at every future crossing** can preserve the full order.

Use \(M=2p\) donors. Put the \(p\) informative donors in the first \(p\) chronological positions, in any order of the even ranks \(2,4,\ldots,2p\). Process all the odd ranks afterward in a fixed order. There are \(p!\) inputs. Suppose the final reading for informative probe \(i\), after subtracting any known offset, is
\[
 v_i=d_i+a_i\#\{j>i:r_j<r_i\}
            +b_i\#\{j>i:r_j>r_i\}.
\]
Here \(a_i,b_i\) are integers. For this one probe the change caused by a later release depends only on the side of the old rank where that release occurs. The coefficients can vary with \(i\). They can either be known from the reading or belong to a fixed finite set of possibilities per probe. The statement is conditional on this incidence rule for the actual charts.

Put \(k_i=a_i-b_i\). There are exactly \(r_i-1-d_i\) later smaller ranks, so
\[
 v_i-b_i(M-i)=(1-k_i)d_i+k_i(r_i-1).
\]
For every \(k_i\ne0\), given all earlier absolute ranks this quantity uniquely determines \(r_i\). To see this compare two unused candidates \(2s<2(s+h)\). At most \(h-1\) earlier ranks lie strictly between them, since all earlier ranks are even and neither candidate has occurred. If their difference in \(d_i\) is \(j\), the difference in the displayed quantity is \(2k_i h+(1-k_i)j\) with \(0\le j\le h-1\). It is positive for \(k_i\ge1\) and negative for \(k_i\le-1\). In particular knowing a negative crossing sign is just as usable as knowing a positive one. When \(k_i=0\), the equation gives \(d_i\) itself.

If every \(k_i\ne0\), recover all ranks in forward order. If every \(k_i=0\), start with the set of even ranks and read backwards. At time \(i\) the \(d_i\)-th remaining rank, numbering from zero, has to be the current one. Either case recovers all \(p!\) inputs for given coefficients. For instance adding one unit per later smaller rank reads the absolute rank minus one. Subtracting one reads \(2d_i-r_i+1\); on the even ranks this too determines each successive absolute rank.

The mixed case also keeps superexponential information. Let \(s\) of the \(p\) probes have \(k_i\ne0\). Guess the absolute ranks on the smaller of the two position sets. If the zero positions were guessed, read forward, using the strict monotonicity at every other position. If the nonzero positions were guessed, read backward, removing their specified ranks and using the insertion positions at the others. There are at most \(p^{\min(s,p-s)}\le p^{p/2}\) feasible inputs for the given readings and coefficients. Guessing coefficients from a fixed set costs only \(\exp(O(p))\). A bounded total error \(O(p)\) across all scalar readings costs a further \(\exp(O(p))\) choices for the signed error vector by stars and bars. Thus even in the mixed case the log number of distinct readings is at least
\[
                    \tfrac12p\log p-O(p).
\]
This leaves a superexponential sphere lower bound if there are \(o(p\log p)\) tetrahedra and at most \(\exp(O(N+p))\) readings on an \(N\)-tetrahedron sphere.

The [two-lookup chart](two-sparse-lookups-across-a-marked-rear-hub-reset.md) exhibits the two physical directions at issue. Turning a later separation into the displayed correction rule requires identifying the routed measuring cycle, the signed change in the probe, and the absence of further changes depending on older strands. A test that merely places two directions on different sides of a slit does not give those linking numbers.

An exhaustive arithmetic check took all permutations of one through six informative ranks and all vectors with entries in \(-1,0,1\) for the coefficients \(k_i\). For every coefficient vector it verified that the readings and the guessed smaller set of ranks uniquely recovered every permutation. This gives 556,167 permutation and coefficient pairs.

## The charge of dropping one bridge

Consider a supported height-two exchange with front \(F\), intermediate pole \(Z\) and fresh terminal \(t\). An old probe passes once through \(Z\), and its two germs remain on material edges outside the interior of the new slit. If they lie on opposite sectors, give the cut-open probe the bridge \(Z_L,t,Z_R\). This bridge follows the two copies of the old physical edge \(Zt\). In the original chart it traces that edge out and back, so it is a lift of the old turn through the slit when the measuring chain misses the slit disk. More explicitly one can first extend the turn out and back on arbitrarily close parallel arcs along \(Zt\), then separate them on the two banks. When both germs lie on the same sector the lift needs no bridge.

The [rung merger](net-tetrahedron-cost-of-sparse-fan-towers.md) identifies \(Z_L,Z_R\). The two edges of the bridge then form a cycle \(e_L-e_R\), up to the chosen orientation. Suppose the [private annulus and cap](peripheral-annuli-of-the-released-support-loops.md) give the embedded disk \(E\) spanning this pair: its parts are the seam triangle \([Z,\ell]\), the annulus from \(\ell\) to the current cuff and the cap. In the closed oriented sphere, the change in the linking number on dropping the bridge is exactly the signed intersection of the measuring chain with \(E\), up to the orientation of the bridge. This is the definition of linking by a spanning two-chain and remains valid for an integral measuring cycle whose strands meet one another.

There is an incidence criterion for the magnitude to be one. The seam triangle has true vertices \(Z,t\), the annulus uses \(t\) and the current private cuff, and the cap uses its private filling vertices. If the earlier measuring strands are subcomplexes missing those vertices, they miss the entire disk even if they all pass through the same rear pole \(w\). Require one signed transverse intersection of the current strand with the cap and no other intersection with \(E\). Then the bridge charge is one in absolute value, independently of how much earlier flow goes through \(w\). Perturbations realizing transverse intersection can be confined to the cap neighbourhood.

If the short probe after the merger meets \(E\) only at its boundary vertex \(Z\), a local isotope of the current measuring strand around a free side can avoid that probe. Join the piercing to an interior point of the chosen boundary edge of \(E\) by an arc on the disk missing \(Z\). Two close collar copies of this arc and a small turn around the edge midpoint lie off the short probe. This assertion concerns the isotope; retaining its linking through a subsequent face flattening also requires the probe and the measuring cycle to have disjoint surviving representatives implementing that transport. Earlier work gives the [physical marked bypass](bypassing-a-released-disk-with-the-support-face-intact.md). Applying the calculation to all old probes needs the material incidence hypotheses above at successive releases, the signed sector-order rule, and an identifiable set of probes after the surgeries.
