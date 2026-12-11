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
