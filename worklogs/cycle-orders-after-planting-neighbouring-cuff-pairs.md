# How many numerical permutations survive prescribed neighbouring pairs?

Use the registered surface product on \(2m\) positions with the backward clock on the \(O\) positions and permutation \(v\) on the \(A\) positions. Its size is \(212m\) tetrahedra before truncating the poles. Truncation, the registered collar, and the handlebody with meridians at the cuffs all take \(O(m)\) tetrahedra. The numerical matching \(v\) can be recovered from fixed finite marks in the retained product. Put \(m=Lr\) and take all \(L\) cycles of \(v\) to have length \(r\). The handlebody genus is \(h=m-L\). [Product and inverse](the-surface-product-inside-the-private-beta-fillings.md) · [Cuffs and primitive circuits](two-private-color-hubs-and-the-central-punctured-sphere.md)

Fix \(0\le t\le\lfloor r/2\rfloor\) and \(s=Lt\). Designate the first \(2s\) numerical indices in \(s\) consecutive pairs. Require both indices of each pair to lie in the same cycle of \(v\), with exactly \(t\) pairs per cycle. The rest of the indices can appear anywhere. The exact number of permutations is
\[
 B_{m,r,t}=
 \frac{s!\,(m-2s)!}{(t!)^L((r-2t)!)^L L!}\,((r-1)!)^L.
\]
Indeed, name the colors temporarily and distribute the \(s\) named pairs into colors with \(t\) pairs apiece. Distribute the remaining singleton indices into the same colors. A cycle on a specified \(r\)-set has \((r-1)!\) choices. Forgetting the color names divides by \(L!\) since every color occurs.

Without the pairing constraint the count is \(B_0=m!/(r^L L!)\). For \(a\ge0\), Stirling's bounds, with the zero case taken directly, give
\[
 \log ((La)!/(a!)^L)=La\log L+
 O\bigl(L\log(a+1)+\log(La+1)\bigr).
\]
Apply this at \(t,r-2t,r\) in the ratio \(B_{m,r,t}/B_0\). Uniformly in the parameters,
\[
 \log B_{m,r,t}=(m-L)\log m-s\log L+O(m).
\]
Here \(\log B_0=(m-L)\log m-(m-L)+O(\log(m+1))\), since the factor \(r^L\) cancels the change from \(L\log L\) to \(L\log m\). All logarithms are natural.

## Spending the retained order on primitive circles

The \(s\) designated pairs have mutually disjoint short arcs on the central punctured sphere at the numerical hub, using successive cuff sectors. Each closes to a primitive circle if the two holes can be joined on its own private punctured sphere. Keeping the initial product inside distinguishes all original \(v\)'s. Suppose a subfamily of size at least \(B_{m,r,t}e^{-D}\) supports at least \(q\le s\) such simultaneous primitive circles per input. Use exactly \(q\) and let \(T\ge m\) bound the actual tetrahedron count including the operations. Assume the remaining handlebody has a complete boundary meridian chart of size \(O(T)\), uniformly. Its genus is \(h'=m-L-q\). For \(0\le h'\le m\), including \(h'=0\),
\[
 \log((2h'-1)!!)=h'\log m+O(m).
\]
This follows from Stirling and \(h'\log(m/h')=O(m)\), with the empty matching counted once. Thus the logarithm of the stock in excess of the matching charge is at least
\[
 q\log m-s\log L-D-O(m).
\]
If this expression divided by \(T\) tends to infinity, the registered-handlebody amplification yields superexponentially many sphere triangulations. For all \(q=s\), \(t=r/2\), the leading term is \((m/2)\log r\). For \(q<s\) the leading term is \(s\log r-(s-q)\log m\). Both formulas count the internal cyclic orders of the colors. They apply even when the surviving circles depend on the input. [Sphere counting from a meridian chart](amplifying-handlebody-inventories-with-short-boundary-meridians.md)

## Cost of insisting on a noncrossing private order

Consider retaining all \(s\) pairs by requiring that, in the circular order at one prescribed private hub per color, their marked endpoints form noncrossing chords. In a uniform cyclic order the induced matching on the \(2t\) cyclic places is uniform over the \((2t-1)!!\) perfect matchings. This follows by rooting the circular order at a designated paired endpoint and allowing all other endpoint orders equally. The color conditions only fix membership, so the \(L\) private orders are independent. The exact fraction satisfying the test is
\[
 \left(\frac{\operatorname{Cat}(t)}{(2t-1)!!}\right)^L,\qquad
 \operatorname{Cat}(t)=\frac1{t+1}\binom{2t}{t}.
\]
Take this fraction to be \(1\) at \(t=0\). At \(t\ge1\) its log loss is \(s\log t+O(s)\). Even granting linear mesh and every designated cancellation, the corresponding stock surplus is only \(s\log(r/t)+O(m)=O(m)\). The last estimate is the uniform inequality \(x\log(1/x)\le1/e\) with \(x=t/r\). Allowing any fixed number \(b\) of noncrossing pages changes this estimate by at most \(O_b(m)\). For given \(2t\) places, label each place by a page, then select a noncrossing matching on the places of each page. There are at most \(b^{2t}4^t\) such descriptions, and one page alone already gives \(\operatorname{Cat}(t)\) matchings. Choosing the pages adaptively has the same bound.

The missing geometric estimate for the full stock concerns simultaneous routes in a private chart with an arbitrary cyclic order, or a three-dimensional operation preserving those orders in the interior. For a full half-density planting with per-color charge \(K(r)\), the size bound \(T=O(m+LK(r))\) would suffice if \(K(r)=o(r\log r)\) on a subfamily of log loss \(o(m\log r)\). Existence of disjoint arcs in an abstract punctured sphere alone gives no such bound relative to its marked chart.
