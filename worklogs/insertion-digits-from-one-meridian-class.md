# One meridian class reads the rectangular insertion digits

Use the [common-hub rectangular surface](two-common-hub-stars-for-factorial-donors.md). Donor \(j\) is a small private hole at \((t_j,j)\), with \(t_1,\ldots,t_m\) a permutation of the columns. Its red spoke runs to the bottom and its green spoke to the right. Join these spokes by the bank around the southeast corner. Use the short corner on the private cuff that excludes its centre. Orient the resulting simple closed curve \(\gamma_j\) positively around the southeast region.

Let \(w:H_1(D;\mathbb Z)\to\mathbb Z\) on the punctured rectangle \(D\) take each positive private meridian to \(1\). Then
\[
                     w([\gamma_j])=\#\{i<j:t_i>t_j\}.
\]
Those are exactly the holes in the southeast rectangle. The oriented region with those little disks removed identifies its positive outer boundary with the sum of their positive meridians. No other hole touches the two straight sides.

Read the probes in decreasing column order. At step \(s\), their integer gives the number of the preceding \(s-1\) donors of smaller spatial rank than the new one. Insert the new donor at this position in the sorted list of the preceding donors, starting positions at zero. This recovers the entire permutation. The independent digit ranges are \(0,\ldots,s-1\). Only the red chronological order of the probes is needed.

The same test has a forward reading. The signed common-hub crossing rule, with the common sign taken positive, gives \(c_j=\sum_i |R_j\cap G_i|=\#\{i<j:t_i<t_j\}\). These are the insertion positions in *increasing* column order, and \(c_j+w([\gamma_j])=j-1\). Thus even the identity of the individual green spoke at a crossing is unnecessary if all the aggregate evaluations survive. The original ordered crossings are checked in the [native star verifier](verify_common_hub_donor_stars.py).

There is a realization of \(w\) before compression. Embed \(D\times I\) as a thickened planar surface in the sphere. Cap its boundary circles in the middle level sphere. Put one positively directed through-segment in the complementary tube at each private cap, with return multiplicity \(m\) through the outer tube. Join their ends in the two complementary balls by coning to one star centre on each side. The resulting integral one-cycle \(Z\) can be oriented to have intersection \(+1\) with each private cap disk. It lies off the parameter handlebody, and its linking functional there equals \(w\) by the meridian basis. This cycle has \(O(m)\) edge passages even counting the outer return with multiplicity. The construction supplies the measuring cycle in the standard closure; the intervening permutation filling still needs to be priced.

Only the aggregate cycle is required. Re-pairing directed half-strands with the same total one-chain leaves its linking with a disjoint probe unchanged. After private cap crushing and material-forest contraction, both the aggregate and the probes can pass through the same true vertex. Linking is then undefined without a specified displacement. This criterion requires a construction preserving disjoint representatives or compatible displacements at a charged decoding cost. The internal released pole loop and the exterior through-cycle play different roles. The rectangle identity here uses the exterior \(Z\).

Recording only the residues modulo \(d\), \(2\le d\le m\), distinguishes exactly
\[
                      \prod_{s=1}^m\min(s,d)=d!\,d^{m-d}
\]
digit lists. This follows from the independent insertion ranges. A construction retaining these residues at size \(o(m\log d)\) and with \(\exp(o(m\log d))\) readings per unlabelled output would also suffice for \(d\to\infty\). Taking a cyclic cover alone gives no such estimate.

There is a weaker metric target at linear size. Suppose a charged reading of the final mesh gives integer estimates of the \(m\) insertion positions with total absolute error at most \(D_m\), uniformly over the source. At most \(2^m\binom{D_m+m}{m}\) digit lists fit one reading: specify the signs and the weak composition of the error budget, with unused budget allowed. If \(N_m=O(m)\) and there are at most \(\exp(O(m))\) readings per mesh, the log count at sizes up to \(N_m\) is at least
\[
                   m\log\!\left(\frac{m}{1+D_m/m}\right)-O(m).
\]
In particular **any uniform \(D_m=o(m^2)\) suffices**. The mean error can grow almost linearly in \(m\). For example mean error at most \(m/\exp(\log^*m)\) leaves a log count of at least \(m\log^*m-O(m)\). This counting estimate does not supply a displacement of the aggregate or a geometric error bound for one.

An aggregate routed along the edges of a marked graph can also have unknown integral weights. For fixed boundary flow its possible probe readings lie in a coset of the image of its cycle group under linking. Both the rational rank and the integral periods of that image give lower-count tests when a disjoint geometric realization exists. [Insertion digits with ambiguous pole flows](insertion-digits-modulo-uncertain-pole-flows.md)
