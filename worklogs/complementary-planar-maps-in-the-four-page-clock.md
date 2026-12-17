# Complementary planar maps in the four-page clock

Fix the named full cycle \(D\) on \(h\) sheets. Let \(b,m\) lie on transposition geodesics from the identity to \(D\). They need not be on the same geodesic. Write \(T=\sigma^{-1}\) and impose the positive cycle words of the four permutations \(T,TD,Tb,Tm\) on the \(h\) sheet generators. Count all triples \((T,b,m)\) with zero binary abelianization, including every success for the actual group. Let \(c(P)\) count cycles and \(|P|=h-c(P)\). Define
\[
 p=c(T),\quad q=c(TD),\qquad
 \delta=\frac{|Tb|+|Tm|-|b^{-1}m|}{2}.
\]
For any \(s\ge0\), the number of these triples satisfying
\[
                         \min\{p+q-2,\delta\}\le s
\]
is at most \(C^h\lfloor s\rfloor!\) for an absolute \(C\). In particular their number is exponential at \(s=O(h/\log(h+1))\). This estimate allows all the two noncrossing pages and all four positive-word families. Any superexponential lower construction in this clock must supply successes beyond both thresholds. [Positive cycle words on varying geodesic stages](two-adaptive-geodesics-certify-every-permutation.md)

## The rank supplied by a single page

Let \(o(P_1,\ldots,P_j)\) count the joint orbits. For the page \(b\) put
\[
 b'=D^{-1}b,\qquad u_b=c(Tb),\qquad
 s_b=o(T,b),\qquad s'_b=o(TD,b').
\]
Use the same notation for \(m\). Write \(U(P)\) for the subspace of binary vectors constant on the individual cycles of \(P\). It is precisely the row space of the abelianized positive cycle words of \(P\). The dimension of \(U(T)+U(TD)\) is \(p+q-1\), since \(T,TD\) generate a transitive action.

Consider any three-row dependence \(A+B+C=0\) with \(A\in U(T), B\in U(Tb), C\in U(TD)\). Comparing the coordinates at \(i,Tb(i)\) gives
\[
                    A_i+A_{b(i)}=C_i+C_{b'(i)}=:w_i.
\]
Build a bipartite graph with one vertex per cycle of \(b\) or \(b'\) on its respective shore, and an edge \(i\) joining the two cycles containing \(i\). It is connected since \(b,b'\) generate a group containing \(D\), and it has \(c(b)+c(b')=h+1\) vertices by geodesicity. It is a tree. The sum of the \(w_i\)'s at every vertex is zero by cancellation. Pruning leaves gives \(w=0\). Now \(A\) is constant on \(\langle T,b\rangle\)-orbits and \(C\) on \(\langle TD,b'\rangle\)-orbits. Conversely any such \(A,C\) give a dependence by setting \(B=A+C\). Thus adding \(U(Tb)\) increases the two-row dimension by exactly
\[
                          u_b-s_b-s'_b+1 .                 \tag{2}
\]

For a pair \(P,V\), let \(g(P,V)\) be the sum of the orientable genera of the bipartite maps with rotations \(P\) and \(V\). Equivalently \(2g(P,V)=h+2o(P,V)-c(P)-c(V)-c(PV)\), a nonnegative even integer on each component summed over all components. Put \(g=(h+1-p-q)/2\), the genus of the full-cycle map with rotations \(T\) and \(D\). Substitution in (2) gives
\[
                u_b-s_b-s'_b+1=g-g(T,b)-g(TD,b').
\]
The initial two-row codimension is \(2g\). Two pages can span it only if each contributes \(g\) itself and their new subspaces are independent modulo the initial two-row span. In particular all four pairs \((T,b),(T,m),(TD,b'),(TD,m')\) have planar components. This is a necessary test on every actual success and uses only the binary row spaces.

## Registering all but the forest edges

At the first endpoint set
\[
 t=o(b,m),\qquad f=o(T,b,m),\qquad
 r_1=p-s_b-s_m+f,\qquad r_2=t-f,\qquad r=r_1+r_2.
\]
The inventory for this endpoint costs \(C^h r!\) on the stratum with these parameters. Here is an encoder, including the ordering when some charts disconnect.

1. On the known \(D\) circle record \(b,m\) as noncrossing partitions with their induced cyclic rotations. Both together have at most \(16^h\) possibilities. Order their \(t\) joint components by first sheet. Mark one such component for each of the \(f\) eventual triple components, at most \(h\) bits. These selected components order the \(f\) triple records.
2. Inside each triple component form a bipartite multigraph with the connected maps of \((T,b)\) on one side and those of \((T,m)\) on the other. One incidence edge corresponds to each common \(T\)-cycle. Across all components it has \(p\) edges and \(s_b+s_m\) vertices. The \(f\) connected components are exactly the joint \((T,b,m)\) components. Root a spanning tree in each and take its children in the order of their incidence ports in the rooted local map. Give the resulting ordered trees in the triple-record order chosen in step 1.
3. Record the rooted planar pair at each vertex in tree traversal order, flag its tree ports, and specify the parent port at each nonroot. Rooted planar permutation maps of total size \(2h\) have exponential ordered-list inventory, including all choices of sizes. This follows, for example, by coding a rooted plane spanning tree and the noncrossing edge pairing in its complementary disk, with colours and roots. The sum of the incidence degrees is \(2p\), so the parent ordinals and tree-port flags also cost exponentially. The tree shape, parent ports and child sequences determine both ends of every tree edge. Match all remaining left ports to right ports of their recorded triple, respecting cycle length. There are at most \(r_1!\) choices in total since exactly \(r_1\) incidences are missing. To identify the two copies of each matched cycle specify one origin image. The product of these cycle lengths is at most \(2^h\). This constructs the rooted triples.
4. For each triple give its internal common \((b,m)\) component corresponding to the anchor chosen in step 1. This costs at most the product of the triple sizes. Register the remaining \(r_2\) components with the unselected targets of the same types, using at most \(r_2!\) bijections. On each connected common component the image of one sheet determines its isomorphism. Their size factors multiply to at most \(2^h\). This transports \(T\) onto the original named \(D\)-circle.

The factorial product is at most \(r!\). Summing over all integer parameters costs a polynomial factor. The same encoding at the second endpoint gives \(C^h(r')!\), replacing \((T,b,m)\) by \((TD,b',m')\). Here the complements \(b',m'\) are noncrossing on the reversed full-cycle order, and \((TD)b'=Tb\), \((TD)m'=Tm\). Regaining \(T\) from \(TD\) costs nothing.

## The two factorial budgets

At the first endpoint \(r_1\le p-1\), since both shores of every nonempty triple component have a vertex. To show \(r_2\le q-1\), denote by \([i]\) the \((b,m)\)-component of a sheet. Over \(\mathbf F_2\) assign the generator at \(i\) the vector \(e_{[T^{-1}i]}+e_{[i]}\), where \(e\) denotes the standard basis on the \(t\) components. The image spans a space of dimension \(t-f\) by the incidence rank of the graph joining \([T^{-1}i]\) to \([i]\), whose components are the joint triple components. The cycle relations of \(T,Tb,Tm\) telescope under this assignment. The \(q\) remaining cycle rows of \(TD\) must span the image if binary homology is zero. Their sum is zero because every generator is read once and the two lists of component names coincide. This proves \(r\le p+q-2\).

Finally put \(t'=o(b',m')\). The \((b,m)\) map with *opposite* shore rotations is planar. Draw each noncrossing partition on its own side of the \(D\)-circle and join its block vertices through the sheet occurrences on the circle. The same construction works for \(b',m'\) on the reversed circle. Euler and \(c(b)+c(b')=c(m)+c(m')=h+1\) give \(t+t'=1+c(b^{-1}m)\). Planarity of the four endpoint pairs, already proved, gives
\[
      s_b+s'_b=u_b+1-g,\qquad s_m+s'_m=u_m+1-g .
\]
Substitute in \(r=p-s_b-s_m+t\) and its second-endpoint counterpart. The result is
\[
           r+r'=h+c(b^{-1}m)-u_b-u_m
                 =|Tb|+|Tm|-|b^{-1}m|=2\delta .
\]
At least one endpoint therefore costs at most \(C^h\delta!\). Choosing the cheaper decoder and including one bit for the endpoint proves the stated count.

The [finite checker](verify_four_page_registration.py) compared (2) to direct binary elimination on 113,977 choices, including every unordered page pair and every \(T\) through five sheets and seeded samples at sizes six through eight. All four planarities and both factorial inequalities held on the 52,980 choices with zero binary homology.
