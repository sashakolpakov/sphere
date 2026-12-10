# A single variable band records every word in its disk visits

For \(b,k\ge1\), choose any word of length \(b\) on \(k\) letters. There is a knot in the actual three-sphere with fusion number one whose ribbon disk has a presentation with \(b+k\) ribbon intersections. Its disk Alexander polynomial distinguishes all \(k^b\) words for fixed \(b,k\). Its boundary Alexander polynomial distinguishes at least
\[
                        k^b/2^{b+k-1}                             \tag{1}
\]
of them. With one final known letter and a fixed modification to the return band, the boundary polynomial determines the entire word exactly. The number of ribbon intersections stays linear in \(b+k\).

In particular, if \(R_1(r)\) counts distinct Alexander polynomials of fusion-number-one knots of ribbon number at most \(r\), then
\[
       r\log r-r\log\log r-O(r)
        \ \le\ \log R_1(r)\ \le\ r\log r+O(r).                    \tag{2}
\]
The leading coefficient is one. Fusion number counts bands in a presentation with the fewest bands. Ribbon number counts intersections in a presentation with the fewest such intersections. The two minima can use different presentations of the same knot.

## The two disk trees

Use disks indexed by \(0,L_1,\ldots,L_b,R_1,\ldots,R_k\). One branch of the attachment tree runs \(L_1,L_2,\ldots,L_b,0\). Every \(R_j\) has parent \(0\). Orient each band from its child \(v\) to its parent \(p\). For a word \(a_1,\ldots,a_b\) in \(\{1,\ldots,k\}\), give band \(L_i\) the single positive passage through \(R_{a_i}\). Give band \(R_j\) one positive passage through \(R_{j+1}\) for \(j<k\). On band \(R_k\) the passage is through \(L_1\). These are \(b+k\) ribbon arcs. Disjoint band cores can be joined between the prescribed local crossing charts in three-space and thickened to ribbons. The parameter surface is a disk because the attachment graph is a tree.

The relation of a band marked \(u\) is \(x_v x_u x_p^{-1} x_u^{-1}\). Its evaluated Fox row is \(e_v-t e_p+(t-1)e_u\), with \(e_0=0\) after deleting the root column. To compute the determinant, eliminate the right variables using their unit diagonal entries, beginning at \(R_k\). Their equations give \(R_j=(1-t)^{k-j+1}L_1\). The left equations successively give \(L_i=tL_{i+1}+(1-t)R_{a_i}\), with \(L_{b+1}=0\). All these eliminations have unit pivots, leaving
\[
 f(t)=1-P(t),\qquad P(t)=\sum_{i=1}^b t^{i-1}(1-t)^{r_i+2},
              \qquad r_i=k-a_i.                                  \tag{3}
\]
The sign is fixed by \(f(1)=1\). The root column is minus the sum of the remaining columns, so the determinant gives the disk polynomial up to its usual monomial unit. The boundary polynomial is its reciprocal norm. [Disk groups, Fox rows and the ribbon norm](https://arxiv.org/html/2409.12910v1#S5.SS3)

After subtracting terms \(1,\ldots,i-1\) of (3), the coefficient of \(t^i\) in the remaining \(P\) is
\[
                          -(r_i+2)+[i<b].
\]
Only the current and next terms contribute. This recovers every \(a_i\) in order, with no restriction on repeated letters. The fixed representative \(f\) has exactly one factor of \(t\), since \(f(0)=0\) and \(f'(0)=r_1+2-[b>1]>0\). Thus its normalized representative \(g=f/t\) also recovers the word, and \(\deg g\le b+k-1\).

For (1), a fixed reciprocal norm has at most \(2^{\deg g}\) possible integral factors \(g\) of the required normalization. Factor \(g\) over the integers into primitive irreducibles, pairing each with its reciprocal. A self-reciprocal factor has forced multiplicity. A distinct pair with combined multiplicity \(e\) allows \(e+1\le2^e\) choices, and accounts for at least \(e\) degrees of \(g\). The constant and monomial units are fixed by \(g(0)>0\) and \(g(1)=1\). This proves (1). Taking \(k=\lfloor r/\log r\rfloor\), \(b=r-k\), gives the lower bound in (2). The upper bound follows from the signed disk-label count for all ribbon codes with at most \(r\) marks. [Code count](sparse-ribbon-polynomials-and-sphere-fillings.md#an-actual-ribbon-disk-and-its-knot-group-data)

## Fusion number one

No band pierces the interior of \(D_{L_2},\ldots,D_{L_b}\). Each of these disks has two feet, so its disk and adjacent band ends can be treated as part of one longer embedded band. This simply suppresses a disk of valence two in the presentation. The resulting single variable band runs from \(D_{L_1}\) to \(D_0\) and successively passes through \(D_{R_{a_i}}\). All other bands and all their disk passages are fixed.

Delete the variable band. The remaining boundary link consists of the circle of \(D_{L_1}\) and the boundary of the component containing \(D_0\). The disk \(D_{R_1}\) is unpierced. Together with its attached band, it is an embedded disk attached to \(D_0\) along a single interval. Its interior misses the remaining boundary link. Other band boundaries miss this leaf disk, and this band's own passages are through the interiors of the other disks, away from their rims. Isotope the boundary arc across the attached disk to its short foot on \(D_0\). The new boundary link is the one obtained by omitting this leaf and band. Now \(D_{R_2}\) is unpierced. Induction removes all the right leaves, including the last band passing through \(D_{L_1}\). What remains is the two-component unlink bounded by \(D_0,D_{L_1}\).

Transporting the deleted band by the same ambient isotopy exhibits the knot as one band fusing a two-component unlink. Its Alexander polynomial is nonconstant. Indeed \(P\) is divisible by \((1-t)^2\), so \(f\ne t\), and \(g\) has nonzero constant term. Fusion number is therefore exactly one. The isotopy need not preserve a short chart for the transported band.

## Reading the complete word from the boundary polynomial

Append a known final letter \(1\) and let \(b\) now denote the length including this last letter. Then \(\deg P=b+k\). Only the last term of (3) reaches that degree. Set \(M=b+k+1\). Replace the word on the last right band by \(x_0^M x_{L_1}\), retaining its root foot. Its reduced Fox row has coefficient \((t-1)t^M\) at \(L_1\), since the root column is deleted. Now the disk polynomial is \(F(t)=1-t^M P(t)\), with \(F(0)=F(1)=1\). The symmetric Laurent normalization of the boundary polynomial is
\[
 \Delta(t)=1-t^M P(t)-t^{-M}P(t^{-1})+P(t)P(t^{-1}).
\]
The last summand is supported in degrees \([-(b+k),b+k]\). All coefficients of \(\Delta\) in degrees \(M\) and above are exactly those of \(-t^MP(t)\). This recovers \(P\) and then the word by (3). The top degree \(2(b+k)+1\) gives \(b+k\). The split into \(b,k\) can be prescribed. In particular, taking \(b=k=m\), and restricting to permutations with \(\pi(m)=1\), gives \((m-1)!\) distinct boundary polynomials with \(4m+1\) ribbon intersections and with \(m\) itself recoverable. Any permutation on \(n\) letters gives one of these on \(m=n+1\) by increasing its letters by one and appending \(1\). The extra \(M\) root passages lie in one local region of the fixed stock and have linear cell cost. The same unpierced-leaf proof still applies.

With \(a=x_0\) and \(b_0=x_{L_1}\), put \(q_0=a^M b_0\) (use \(M=0\) in the original construction) and \(q_{r+1}=q_r a q_r^{-1}\). Then \(x_{R_j}=q_{k-j+1}\). With \(Q=\prod_{i=1}^b q_{k-a_i+1}\) in chronological order, the disk exterior has group
\[
                        \langle a,b_0\mid b_0=Q a Q^{-1}\rangle .
\]
These substitutions are the actual right and left band relations. The recursive description has linear size when each \(q_r\) is stored once. The two-generator group is the disk exterior group in the four-ball.

## A sufficient construction using only a two-component unlink

Fix two unlink disks, one short foot on each, and fixed paths for basing their meridians \(a,b_0\). A proper band between them specifies a word \(Q\) in the free group \(F(a,b_0)\). Arbitrary band knotting is allowed. Let \(e:F\to\mathbb Z\) send both generators to one, and put \(P_Q(t)=(\partial Q/\partial b_0)|_{a,b_0\mapsto t}\). The disk exterior relator \(b_0 Q a^{-1}Q^{-1}\) gives the single reduced Fox entry
\[
                            1+(t-1)P_Q(t).
\]
In the previous construction \(P_{q_0}=t^M\), \(P_{q_{r+1}}=(1-t)P_{q_r}\), and \(e(q_{r+1})=1\). Thus it suffices to realize, by an actual band on this fixed unlink, the single Laurent coordinate
\[
            P_Q(t)=t^M\sum_{i=1}^b t^{i-1}(1-t)^{k-a_i+1}.       \tag{4a}
\]
The polynomial need not be carried by a literal visit to each named right disk. Formula (4a) is unchanged by modifying the based path by an element of \([\ker e,\ker e]\). Indeed \(\ker e\) is free on \(a^n(b_0a^{-1})a^{-n}\), \(n\in\mathbb Z\), and its abelianization sends these generators to \(t^n\). On all of \(F\), \(P_{UV}=P_U+t^{e(U)}P_V\). Right multiplication by \(a^j\) also leaves \(P_Q\) unchanged. The exponent and the Laurent coordinate together give the quotient \(\mathbb Z[t,t^{-1}]\rtimes\mathbb Z\). This allows arbitrary deviations invisible to the specified coordinate.

If such a based band core and the two unlink circles with attaching feet are already material in a sphere of \(T\) tetrahedra with the specified meridian basing, a narrow ribbon and the band-summed boundary knot cost \(O(T)\) tetrahedra by derived tube and foot refinement. The disk interiors can be chosen as topology witnesses. This is a sufficient condition on a full sphere chart. The two-generator presentation by itself supplies no such size bound.

## The sphere cost

For a supplied permutation port of size \(T\), the sphere can be meshed at cost \(O(T+m)\), including the appended site and the extra root marks. Put the left disks in chronological order beside one bank, the right disks in target order beside the other, and \(D_0\) along a free boundary strip. The left bands move to their prescribed target disks and return on parallel lanes of the supplied private strands. Neighbouring left feet are joined locally. Right bands use adjacent right slots except for one return to \(L_1\) outside the banks. A constant number of additional boundary arcs, including the sentinel, use their own lanes. The added root marks use one narrow strip by the last right band's start. Signed transverse passage, rim return and foot charts are private and have bounded size per occurrence. Ordered marks can be put along the same disk at linear total cost. The union of the local strips, subdivided strand tubes, and untouched sphere exterior gives the claimed triangulation.

For general words one can give a port with \(b\) target intervals grouped into \(k\) successive disk charts. A stable binary partition by letter needs at most \(\lceil\log_2 k\rceil\) layers of linear total width each. At the output, each occurrence has a private short crossing with its letter's disk. Empty letters use only the corresponding fixed stock. With the return modification included, the total is \(O(b\log(k+1)+k)\) tetrahedra. [Relative binary partition meshes](radial-braid-mesh-for-the-actual-offset-lift.md#controlled-sorting-meshes)

In particular a sphere of size \(n\) gives a registered Euler matching on \(2n\) sites of cost \(O(n)\). Apply the sentinel permutation construction. Its boundary polynomial recovers the matching, leaving at most \(24^n6^{2n}\) original face tables. Conversely each sphere of size \(N\) has at most \(2^{6N}\) edge subsets for a knot. Thus the exponential-versus-superexponential question at the original tetrahedron scale is equivalent, up to a constant rescaling and an exponential factor, to counting these particular **fusion-number-one** knot polynomials on sphere edges. [Sphere-to-port transfer and inverse multiplicity](sparse-ribbon-polynomials-and-sphere-fillings.md#linear-size-handlebody-and-the-cost-of-closing-it)

To prove the sphere lower bound by the word family it suffices, for arbitrarily large \(k\), to realize \(\exp(c b\log k)\) recoverable words with \(A(k)b+B(k)\) tetrahedra for arbitrarily large \(b\), where \(c>0\) is absolute and \(A(k)=o(\log k)\). The additive cost of a fixed stock is absorbed by taking \(b\) large. So is the exponential cost of erasing the marked knot, once \(\log k/A(k)\) is unbounded. The independent variables are the visits of just one band to \(k\) disks with a fixed succession of markings. The known routing cost per visit still scales as \(\log(k+1)\). [Exact arithmetic checks for all three readouts](verify_sparse_ribbon_polynomials.py)

## Compressing long runs by based winding patterns

Write the word, including the final known letter when using the exact boundary-polynomial inverse, as
\[
             a_1^{\ell_1}a_2^{\ell_2}\cdots a_R^{\ell_R},
       \qquad a_i\ne a_{i+1},\quad \ell_i\ge1,\quad
                     \sum_i\ell_i=b.
\]
Let \(s\) be its number of used letters. There is a possibly different fusion-number-one knot in a triangulated \(S^3\) with the same disk and boundary Alexander polynomials as the construction above, at cost
\[
 N=O\!\left(k+R\log(s+1)+\sum_{i=1}^R\log(\ell_i+1)\right),
              \qquad s\le\min(k,R).                              \tag{4}
\]
The return modification \(x_0^M x_{L_1}\), with \(M=b+k+1\), is included. This bound charges the material knot and its actual ambient sphere. It does not assert that the alternative mesh contains a ribbon disk with only \(b+k\), or \(b+k+M\), physical intersections.

Here is the based local construction. Before attaching any of the fixed right bands, keep all the original disk-boundary circles, including those of \(D_0,D_{L_1}\). Their complement has free fundamental group on their meridians. Near a free boundary interval of \(D_{R_j}\), place a small meridian circle \(\mu\) crossing that disk once positively. Its tube meets no other initial disk. A short attaching arc of \(\mu\) is exposed to a common access ball disjoint from all the disks. With this access path as basing, the core of the tube represents exactly \(x_{R_j}\).

Use a separate parallel meridian and tube for each run of letter \(j\). These meridians occupy successive free intervals near the same disk boundary; their total local chart has size linear in the number of runs there. Reserve the fixed right-band corridors elsewhere. The short unknotted winding-\(\ell\) pattern has a fixed meridian/longitude boundary chart and an exposed attaching arc, and costs \(O(1+\log(\ell+1))\) cells. Substitute it inside this tube and cut its exposed arc to obtain the proper core of the run band. The rest of the pattern stays inside the tube. [The winding pattern and its actual attaching port](binary-gap-linking-registers-via-torus-patterns.md#a-short-unknotted-pattern-with-arbitrary-winding)

The based inclusion of the tube sends its fundamental-group generator to \(x_{R_j}\). Since the tube group is \(\mathbb Z\), the substituted pattern, closed by its short attaching arc, represents exactly \(x_{R_j}^{\ell}\) in the free group of **all** original disk-boundary circles. This is stronger than a linking-number calculation. Any extra physical passages cross only \(D_{R_j}\), and their signed word reduces to that same power. The outside connections lie in the disk-disjoint access ball, so they introduce no other letters or conjugating paths. Adding the fixed right bands afterwards imposes their usual relations on an already equal pair of free-group words. The disk presentation and its Fox polynomial therefore remain unchanged.

All these substitutions replace solid tori by solid tori with the same actual peripheral maps. The ambient manifold remains \(S^3\). The original disk meets a run tube in a meridian disk; extend its unchanged outside portion using any meridian disk of the replacement torus. These replacements lie in disjoint tubes and therefore keep all the spanning disks disjoint. They are topology witnesses, not an additional meshed surface system. Thicken the open pattern cores to orientable bands using their prepared attaching frames; any additional full band twists do not affect the disk relation. The substituted tubes and the connecting strand tubes are disjoint, and the fixed bands avoid them. Taking the bands transverse to the spanning disks gives a ribbon presentation, although its disk interiors and all its intersection arcs need not be material in the inexpensive mesh. Deleting the variable band leaves precisely the fixed stock, so the unpierced-leaf argument still proves fusion number one. The same argument works when the fixed return band itself uses the winding substitution described next.

The run-level access has a separate registration cost. Lay out the \(k\) fixed disk pockets in their original order, allocating the requested number of run ports at each used pocket. The whole stock and its common access frontier have \(O(k+R)\) cells. Sort the \(R\) chronological run ports stably by their rank among the \(s\) used labels, using \(O(R\log(s+1))\) cells. At the target end, these groups already occur in increasing original disk-label order. A monotone collar matches them to the actual pocket ports, traversing unused label intervals once in the common frontier; its cost is \(O(k+R)\), not \(Rk\). The lengths of the patterns are assigned after this matching, so no further permutation of equal-letter ports is requested. Two parallel copies of each strand bring the run out to its pattern and back, and consecutive runs join locally at the chronological bank. This supplies one variable band with the required based product word.

For the return guard, use one additional private meridian tube around a free interval of \(\partial D_0\), avoiding every other disk and band corridor. The winding-\(M\) pattern there represents \(x_0^M\) by the same free-group argument, and the remaining fixed passage gives \(x_{L_1}\). This costs \(O(\log(M+1))\), instead of meshing \(M\) separate root passages. It is absorbed in (4): \(\prod_i(\ell_i+1)\ge b+1\), and \(\log(b+k+2)=O(k+\log(b+1))\). Thus the exact boundary-polynomial decoder remains available even when the run lengths are large; one need not pay the reciprocal-factor ambiguity in (1).

For comparison, the number of length-\(b\) words with exactly \(R\) runs is \(k(k-1)^{R-1}\binom{b-1}{R-1}\), with the usual single-letter degeneracy. Its logarithm is of order at most \(R\log(k+1)+R\log(1+b/R)\). Formula (4) gives an actual improvement for long runs, but those two terms respectively price the run labels and their lengths. This particular run compression does not by itself supply an unbounded information rate per tetrahedron.
