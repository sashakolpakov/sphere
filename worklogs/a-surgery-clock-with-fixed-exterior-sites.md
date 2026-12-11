# A surgery clock with fixed exterior sites

Let \(i_1,\ldots,i_m\) be a word on \(q\) ordered sites and put \(c_j=\#\{t:i_t=j\}\). There is a triangulated three-sphere with a distinguished unknot \(E\), \(m\) surgery cores \(J_t\), and \(q\) curves \(K_j\) through fixed exterior site arcs, satisfying

\[
 |\operatorname{lk}(E,J_t)|=2^{m-t},\qquad
 |\operatorname{lk}(E,K_j)|=\sum_{t:i_t=j}2^{m-t}.
\]

All these curves are material. The clock and its chronological bank require \(O(m+1)\) tetrahedra. Including the site arcs and their registration, the total is

\[
 O\!\left(q+m+1+\sum_{j:c_j>0}c_j\log_2(m/c_j)\right).                 \tag{1}
\]

The exterior site arcs and their ordering can be chosen once for each \(q\). The input and output banks of the intervening routing ball depend only on \(m,q\). In particular, the decoder uses ordinary integer linking and the fixed sites. It has no need of a marked surgery history or component names for the \(J_t\).

## The framed surgery shell

Begin with a standard product solid torus \(V\) around \(E\), with oriented meridian \(\mu\) and preferred zero longitude \(\lambda\). Choose a smaller concentric \(V'\subset V\). In the shell take a \((1,1)\) parallel \(C\) of \(E\), oriented with winding \(+1\) and linking \(+1\) with \(E\). In particular \(C,E\) form a Hopf link. Drill \(C\) and fill along \(\mu_C-\lambda_C\), using the *preferred* longitude of \(C\) in the current sphere. Save the filling core as \(J\). The filling is \(-1\) surgery on an unknot, so the result is a sphere. Moreover \(E\) is a core of the complementary solid torus to \(C\). After filling it remains a core of a genus-one splitting of the sphere and hence an unknot. Every surgery is disjoint from the same embedded carrier \(E\).

For disjoint oriented \(D,F\) in the exterior of \(C\), the new linking number is

\[
 \operatorname{lk}'(D,F)=\operatorname{lk}(D,F)
       +\operatorname{lk}(D,C)\operatorname{lk}(C,F).
\]

Indeed in the exterior of \(C\cup F\), the preferred \(\lambda_C\) represents \(\operatorname{lk}(C,F)\mu_F\). Filling makes \(\mu_C=\lambda_C\), giving the formula by eliminating \(\mu_C\) from the meridian expansion of \(D\). [Surgery linking formula, Cha–Ko](https://www.maths.ed.ac.uk/~v1ranick/papers/chako2.pdf#page=8)

Each previously saved curve \(D\) is outside \(V\). Then \(\operatorname{lk}(D,C)=\operatorname{lk}(D,E)\) by winding one inside \(V\), so its linking with \(E\) doubles. The new \(J\) can be oriented as \(\lambda_C\), since that slope intersects the filling meridian once. This representative has old linking zero with \(C\) and old linking one with \(E\), giving \(\operatorname{lk}'(E,J)=1\).

The inner longitude requires an actual change of chart. Its old preferred representative on \(\partial V'\) has linking one with \(C\). Its linking with \(E\) therefore rises from zero to one. The preferred basis for the next stage is \((\mu,\lambda-\mu)\) on \(\partial V'\). This correction is a single fixed meridional twist. The preferred slope of \(C\) is also fixed in the model, since the input is always the same zero-framed unknot chart. Choose once a finite PL triangulation of this filled shell with the outer chart, the corrected inner chart, \(J\), and one small parallel \(J^+\) as subcomplexes. Fixed collars transport the boundary charts to two copies of the same parametrized model. Stacking \(m\) copies and adding the standard exterior and innermost core solid tori costs \(O(m+1)\). The parallel \(J_t^+\) has the same linking with \(E\) as \(J_t\), initially and after all subsequent surgeries.

## Access and registration

In the fixed filled shell choose a simple PL arc from a specified outer chart point to the corresponding inner point, disjoint from both \(J\) and \(J^+\). Run a short band stem from a subarc of \(J^+\) to one side of a narrow tube around this access arc. The stem exists since the complement of finitely many curves in the connected shell is path connected. An embedded path can be thickened locally. Include the tube, its chosen longitudinal side strip, and the stem in the fixed template. Boundary end disks and side strips agree under stacking. Their union is one ball \(B\) along the concatenated arc, disjoint from the core curves, with one material band foot on its side per shell. The longitudinal side strip puts those \(m\) feet on a disk in chronological order. The frontier and collars of \(B\) have \(O(m+1)\) triangles, with no earlier shell refined by a later one.

At the outer end enlarge \(B\) by a standard ball along a single disk. On the other bank of the enlarged ball place \(q\) ordered pairs of adjacent terminals. Outside it keep one short oriented arc \(A_j\) joining each pair and cap off the exterior. These arcs are in a ball disjoint from \(E\) in the outer chart. Initially close each by a short return arc inside the bank, producing disjoint null-linking site circles. A rim with a marked first site and direction orders the fixed \(A_j\). This reference site stock costs \(O(q+1)\). The input bank of the replacement contains the \(m\) time feet, and its output bank retains these same \(q\) pairs. Boundary disks can be matched to the respective ordered rims by linear fan collars. Replacing the interior of this ball relative to its boundary preserves the sphere and the fixed exterior arcs.

Route the time feet by successive stable binary partitions, until the feet of each site are consecutive and site blocks occur in site order. One stable partition on \(r\) terminals costs \(O(r+1)\) tetrahedra with both ordered boundary disks included. Different child blocks continue inside disjoint disk products. Equivalently attach each child routing ball along its own subdisk of the parent's output, so their union is a ball with consecutive leaf output intervals on its frontier. The costs of the interval collars are linear in the local number of terminals. [Relative stable-partition balls](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

For \(m>0\) use an ordered binary tree on the positive-count sites. Split \([0,1]\) into consecutive intervals of lengths \(p_j=c_j/m\). Each contains a dyadic subinterval of length at least \(p_j/4\). Choose the largest dyadic length at most \(p_j/2\) and an interval of that length starting at the next grid point. The resulting dyadic words are prefix-free and occur in the required order. Remove unary nodes in their finite prefix tree. Each time foot for site \(j\) visits at most \(2+\log_2(1/p_j)\) splitting nodes. The number of internal nodes is less than the number of occupied sites. This proves the routing budget in (1), including the case of a single occupied site.

In an end disk the consecutive block for site \(j\) faces its two fixed exterior endpoints. Use disjoint planar fans in the common site order, including the empty sites. In each fan isotope the return arc of its site circle to run along the row of \(c_j\) feet, with one disjoint attaching interval per foot. This uses \(O(m+q)\) triangles because each fan is one polygon whose perimeter is linear in its block size plus one. Extend each routed foot as a narrow oriented band to \(J_t^+\) using its old stem. A fixed derived neighbourhood of the disjoint material routing strands meshes both band edges in linear aggregate cost. Private end boxes fix the orientation. For every \(j\) the result is an iterated band sum \(K_j\) of its old site circle with the distinct \(J_t^+\) assigned to it. The fixed exterior arc \(A_j\) remains literally in \(K_j\). All bands miss \(E\), so their oriented pair-of-pants relations give the displayed binary sum. For \(m=0\) the original site circles suffice. The knot types of the band sums are immaterial to this readout.

## One attachment per end of a constant run

Let \(r_j\) be the number of maximal constant runs taking value \(j\), and \(r=\sum r_j\). The same output linking numbers have total cost

\[
 O\!\left(q+m+1+\sum_{j:r_j>0}r_j\log_2(r/r_j)\right).
\]

Begin one shell earlier, giving an additional core \(J_0\) of final weight \(2^m\). A run from \(a\) through \(b\) contributes

\[
 \sum_{t=a}^b2^{m-t}=2^{m-a+1}-2^{m-b}.
\]

Use an oriented parallel of \(J_{a-1}\) and an oppositely oriented parallel of \(J_b\) at its two band feet. At a switch, the two adjacent runs use two disjoint parallels of the same core. Thus every shell needs at most two stems, and the router sorts \(2r\) feet with \(2r_j\) destined for site \(j\). Its input can omit the unused positions on the chronological rim at \(O(m+1)\) collar cost. The band sum realizes the stated signed difference in the complement of \(E\). Each final site linking number is nonnegative and its binary digits still specify all times at that site. In particular registration costs \(O(q+m)\) whenever \(r\log_2(q+1)=O(m+q)\), even if individual runs use any of the \(q\) fixed sites.

The [earlier dyadic construction](ordinary-linking-numbers-recover-the-whole-euler-matching.md) obtained powers of two by taking successive winding-two cables and attaching bands to meridians. Here the carrier itself persists through surgery and the filling cores date their own births. This differs also from the [disjoint Hopf-fibre surgeries](constant-cost-hopf-fibre-surgeries-and-passive-shell-records.md) whose private records commute across original cusps. For equidistributed single-letter runs the routing estimate still reaches \(O(m\log q+q)\). A uniform saving below the word entropy for a sufficiently rich family of choices remains open.
