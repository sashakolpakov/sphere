# Counting alternating ordinary folds on the original ports

Start with a fully paired sphere datum of genus \(r\ge1\), with \(r\) labels and two connected plane maps. Take any sequence of legal repaired ordinary folds on either side, interspersed with admissible rainbow-tree interchanges. Write \(m\) for the number of erased labels and \(n=r-m\) for the residual rank. The following inverse bound is independent of the number of interchanges. It uses the genus of a single marked map built on the original ports. [Geometric fold repair](native-two-polygon-tree-presentations.md#repairing-an-ordinary-fold-by-moving-one-interval-of-the-first-circle) · [Rainbow-tree interchange](native-two-polygon-tree-presentations.md#interchanging-the-two-planar-maps-and-counting-signed-forests-on-either-side)

**Theorem.** For a fixed unlabelled residual datum, the number of initial data of rank \(r\) admitting such a history with marked-map genus at most \(g\) is at most
\[
                       C^r(4g-1)!! ,
\]
with \((-1)!!=1\). In particular the inverse is exponential uniformly for \(g\log(g+1)=O(r)\). The bound counts initial data, allowing several histories and several choices of rainbow trees for the same datum.

### A permutation on the original ports

Let \(\sigma\) be the common vertex rotation on the \(4r\) original ports. Let \(\alpha\) and \(\beta\) pair the two ends of each edge in the original \(A\) and \(F\), respectively. Each label occupies a four-element orbit on which \(\alpha,\beta\) are different perfect matchings. A bare interchange exchanges the names of the two maps and leaves both uncoloured edge pairings and the common rotation in place. Choices of the new red tree can change the next geometric repair.

At a particular fold use the local roles \(B,\bar B,R,\bar R\) of the repair theorem. Write \(\operatorname{res}_L\) for first return of a permutation to a subset \(L\), discarding cycles disjoint from \(L\). On deleting the four sites the repaired vertex rotation is obtained by right multiplying by
\[
        \delta_i=(R\,\bar R)(B\,\bar B\,\bar R)=(B\,\bar B\,R\,\bar R)
\]
and taking first return to the remaining sites. With the outside rotation \((B\,R\,\bar B\,\bar R)\), the local edge pairings are \((B\,\bar B)(R\,\bar R)\) and \((R\,\bar R)(B\,R\,\bar B\,\bar R)=(B\,\bar R)(\bar B\,R)\). Thus \(\delta_i^2=\alpha_i\beta_i\). Both possible four-cycles squaring to this third matching are inverses, and either has \(\alpha_i,\beta_i\) as its two noncrossing smoothings. This description applies with the two maps interchanged.

Let \(L\) now denote the ultimate surviving ports. With all products on the original port set put
\[
               \kappa=\sigma\prod_{i\ {\rm erased}}\delta_i .
\]
The final vertex rotation on \(L\) is exactly \(\operatorname{res}_L\kappa\). Indeed for a permutation \(h\) supported on a current live set \(J\), one has \(\operatorname{res}_J(ph)=(\operatorname{res}_Jp)h\): first apply \(h\), then follow \(p\) past all retired sites. First returns to nested sets compose. The \(\delta_i\) have disjoint supports, so induction proves the formula without needing a removal order. Conditional on the physical quartets, each erased quartet requires only its choice of one of two local four-cycles. The formula does not grant an identification between independently supplied plane maps.

### The marked map and its genus

Retain the original \(r+1\) vertex disks with rotation \(\sigma\). For each erased quartet add a vertex disk with rotation \(\delta_i\) and a spoke to each of its four old ports. For each surviving \(\beta\)-edge add the edge itself at its two old ports. Cap every boundary contour of the resulting oriented ribbon to obtain a cellular map \(K\). It is connected: smoothing each erased four-star by its original \(\beta\)-pairing gives all edges of the original connected \(F\), and every new vertex is incident to an old one.

If \(n>0\), let \(z\) be the number of cycles of \(\kappa\) containing only retired ports. The other cycles give the \(n+1\) vertices of the final datum. Extend the surviving \(\beta\)-edge involution \(\beta_L\) by the identity on retired ports. The faces of \(K\) are exactly the cycles of \(\kappa\beta_L\). At a retired port the contour goes round its four-star to the next spoke and advances in the old rotation. At a live port it crosses the surviving edge and advances in the old rotation. The \(z\) wholly retired contours persist, and on live ports the first-return permutation is \((\operatorname{res}_L\kappa)\beta_L\). This is the face permutation of the connected plane map comprising the surviving original \(\beta\)-edges, whichever side of the residual chart it occupies. Its \(n+1\) vertices and \(2n\) edges give \(n+1\) faces. Thus
\[
       V(K)=r+1+m,\qquad E(K)=4m+2n,\qquad f(K)=z+n+1,\qquad
       g(K)=m-z/2 .
\]
For \(n=0\) all original ports are retired. Write \(b=\#\mathrm{cyc}(\kappa)\). The connected map has \(2r+1\) vertices, \(4r\) edges and \(b\) faces, giving \(g(K)=(2r+1-b)/2\).

### Inverse and enumeration

Mark old vertices and erased stars, and mark on each erased star which of its two noncrossing smoothings is the original \(\beta\)-pairing. This recovers \(\sigma\), every erased quartet and both pairings there, and all physical \(\beta\)-edges on surviving ports. The four-star rotations recover \(\kappa\). If \(n>0\), apply its first return to construct the connected residual plane map on those identified \(\beta\)-ports. Specify which of the two residual maps it is, the image of one root dart, and an orientation if necessary. An isomorphism of connected oriented maps is determined by one dart, so at most \(8n\) choices then identify all surviving ports. The given residual datum supplies the remaining quartets and the other edge pairing on them. No alignment is needed for \(n=0\). Finite marks select the original red spanning tree, root and local roles, thereby recovering the original first-circle contour and outside rotations. All these marks and alignment choices together cost \(C_0^r\).

For completeness, a connected orientable cellular map with \(e\) edges and genus \(j\) has at most \(C_1^e(4j-1)!!\) rooted types. Delete a spanning tree of its dual, successively merging pairs of disk faces. The resulting connected unicellular map \(U\) retains every vertex. Select a primal spanning tree of \(U\). Its plane tree and its ordered corners cost \(C_2^e\), and \(U\) has exactly \(2j\) edges outside that tree. Distribute their \(4j\) ends, in order, among the tree corners and give their pairing. The ordered distribution costs \(C_3^e\) by interleaving the ends with the tree contour. Its pairing costs \((4j-1)!!\). A tree consisting of one vertex has one available corner. The edges earlier removed from the dual tree reinsert as disjoint chords in the disk face of \(U\). Their ends can likewise be interleaved with its boundary corners in \(C_4^e\) ways, and their noncrossing pairing costs at most \(4^e\). Root and orientation choices are absorbed in the exponential factor. Summing over \(j\le g\) and \(e\le4r\), and using the finite marks above, proves the theorem. For marked-map genus proportional to the initial rank, the displayed upper bound has factorial order.

### A terminal signed reduction

Suppose a mixed sequence of repaired ordinary folds and rainbow-tree interchanges ends on \(n\) labels, and the canonical raw unit and signed two-visit closure of that residual chart leaves \(q\) representatives. For histories with marked-map genus at most \(g\), the number of initial sphere data of rank \(r\) is at most
\[
                         C^r(4g-1)!!\,q! .
\]
Indeed the signed-closure theorem gives at most \(C_1^n q!\) unlabelled residual data, and the marked-map theorem bounds the initial data over each one. Summing over \(0\le n\le r\) is absorbed in \(C^r\). Consequently there is an exponential bound whenever \(g\log(g+1)+q\log(q+1)=O(r)\). With no ordinary folds the marked map is the original plane \(F\) and \(g=0\). An empty ordinary residual has \(n=q=0\), with \(0!=(-1)!!=1\). This estimate permits the whole signed-closure procedure after the ordinary folds and swaps. [Raw signed closure and its count](native-signed-reduction-closure.md#the-full-quotient-and-the-count)
