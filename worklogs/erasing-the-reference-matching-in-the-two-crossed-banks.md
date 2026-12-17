# Erasing the reference matching in the two crossed banks

In the [entirely crossed bank model](reusable-hub-count-for-two-entirely-crossed-banks.md), identify the two edge sets by their registration. There are now four permutations on \(m\) common sites. Take \(A,B\) to be \(p,b\) of the left bank, and \(C,D\) to be the inverses of \(b,p\) of the right bank in that order, transported to the left names. Thus (a) the connected banks are the incidence maps of the cycles of \((A,B)\) and \((C,D)\), and (b) the two planar endpoint tracks come from \((B,C)\) and \((D,A)\). Write \(k_{XY}\) for the number of \(\langle X,Y\rangle\)-orbits. The quotient graph has \(v=k_{BC}+k_{DA}\) vertices. All four adjacent pairs satisfy
\[
 c(X)+c(Y)+c(X^{-1}Y)=m+2k_{XY},\qquad k_{AB}=k_{CD}=1.
\]

Take the ordinary four-colour graph with matchings from \(+i\) to \(-X(i)\) for \(X=A,B,C,D\), forgetting the identity matching between copies of the same site. Equip each positive vertex with the cyclic colour order \(A,B,C,D\) and each negative vertex with its reverse. This rotation surface is often called a jacket. Let \(k\) be its number of connected components and \(G\) their total genus. **Every homology-surjective registration has \(G=0\), even with arbitrarily many components.** The two separate bank embeddings and the endpoint track embeddings alone need not give this fifth planar drawing.

### Exact genus accounting

Use binary cycle spaces of the two connected banks on their common named edges and put \(U=Z(L)\cap Z(R)\). Let \(b_1\) be the dimension of the quotient of \(H_1(Q;\mathbb F_2)\) by the two images. Every bank edge occurs once in \(Q\), so these two images identify with their original binary cycle subspaces on precisely the same coordinates. Then
\[
                    b_1=G+\dim U-(k-1),\qquad \dim U\ge k-1.
\]

Indeed the four-colour surface has \(2m\) vertices, \(4m\) edges and \(\sum_{XY}c(X^{-1}Y)\) faces, with the sum on the four adjacent pairs. Substituting the four Euler equations gives \(G=k-2-m-v+\sum_X c(X)\). The rank of \(Q\) is \(m-v+1\), whereas the two bank ranks sum to \(2m+2-\sum_Xc(X)\). Subtract the dimension of their sum to obtain the identity.

A potential \(\lambda\) on the \(k\) four-colour components gives the vector \(w_i=\lambda(+i)-\lambda(-i)\). Its sum on every cycle of every row is zero: on that row \(\lambda(+i)=\lambda(-X(i))\), so the sum telescopes. Thus \(w\) is a circulation on both banks, since the four boundary conditions defining \(U\) are precisely these cyclic sums. The map to \(w\) has only the constant potentials in its kernel: restoring the identity matching gives a connected graph already on the rows \(I,A,B\). This proves the lower bound for \(\dim U\). In particular vanishing homology means that the ordinary jacket is planar and that these component differences give the whole common cycle space.

### Information retained after deletion

In each resulting plane component, connect opposite \(AB\) and \(CD\) face centres through every ordinary graph vertex. This gives a plane bipartite map \(P\); connecting \(BC\) and \(DA\) centres gives its geometric dual. Each old vertex becomes an edge of \(P\), with the cyclic four-colour chart as its medial graph. The missing identity pairs these edges, and the two endpoint tracks in \(P\) are precisely the connected \(IAB\) and \(ICD\) residues. Thus the vertex quotient in \(P\) has just one vertex of each colour; the incidences at the dual vertices retain the other two plane track tests.

For a fixed ordinary four-colour graph let \(f_{XY}=c(X^{-1}Y)\) on any adjacent colour pair. All identity matchings giving a planar \(IXY\) residue have at most \(e^{O(m)}f_{XY}!\) possibilities on named vertices. Contract each alternating \(XY\) polygon to a vertex disk with its \(2s\) marked slots in cyclic order. The identity pairs give the edge bands of a plane map, with faces the \(IX\) and \(IY\) polygons. Record its rooted component list, name the vertex disks, and align each disk by a marked slot and orientation. The rotations, choices of roots and product of alignment costs are exponential; only the vertex names cost the factorial. Taking the minimum over the four face families gives a conditional exponential bound when one face count is \(O(m/\log(m+2))\). The planar ordinary graph by itself leaves the identity matching to recover.

The [verifier](verify_erased_reference_jacket.py) compares the genus and cycle-space formula with an independent spanning-tree computation of the binary cone homology through four sites, exhausting the first row up to simultaneous conjugacy and all choices for the other three.
