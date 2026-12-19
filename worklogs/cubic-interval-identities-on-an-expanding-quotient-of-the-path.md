# Cubic interval identities and cuts of the paired path

Use the [paired path of the flag mother](interval-differences-for-a-conjugated-matching.md) and its [binary interval substitution](the-binary-rank-of-two-interval-substitutions.md). There are \(s\) increments on \(2s+1\) sites. Let \(W=YXY^{-1}\), \(W_2=YWY^{-1}\). Construct a multigraph \(G\) with vertices the \(Z\)-orbits, an edge for each \(X\)-pair, and an edge for each \(W\)-pair. Weight each vertex by its original site count. This graph is connected because \(X,Z\) alone form a path. Loops and parallel edges are allowed.

Write \(h>0\) for a lower bound such that the number of edges crossing every nontrivial cut is at least \(h\) times the smaller site weight of its two sides. Let \(\ell\) bound the length of cycles generating its binary cycle space, counting loops as length one. Let \(P(t)=t^3+at^2+bt+c\) over \(\mathbb F_2\), and assume \(P(1)=1\). Among passing actions with these parameters and \(\operatorname{rank} P(T)\le R\), the logarithm of the number of numerical assignments is at most
\[
 O\!\left(s\log(2+1/h)+\ell R\log(2s)\right).
\]
A uniform positive \(h\) gives \(\ell=O(\log(2s))\), using fundamental cycles from a breadth-first spanning tree. Indeed every vertex has degree at most four and weight at most two, so a ball of at most half the site weight grows by a factor bounded away from one. In particular a uniform positive \(h\) and \(R=O(s/\log^2(2s))\) give an exponential bound. If \(P(1)=0\), then \(T+I\) is invertible on a pass; dividing out that factor gives the same rank for a polynomial of smaller degree.

## The exact cutspace

For a site set \(D\) write \(\partial_X D\) for its pair parities at \(X\)-stations, with station zero omitted. Write \(\partial_W D=\partial_X(Y^{-1}D)\) using the corresponding station names for the \(W\)-pairs. Any station vector \(f\) has a unique expression \(f=\partial_X D\) with \(D\) a union of full \(Z\)-pairs excluding the singleton: integrate the successive differences along the numerical path. Using instead the complementary \(Z\)-invariant set leaves both boundaries unchanged. In station coordinates,
\[
                  Tf=\partial_W D .
\]
Indeed the selected \(Z\)-pairs encode the increment vector of \(f\), and substituting once takes the endpoints of their \(Y^{-1}\)-images as station potentials. Thus the pairs \((f,Tf)\) are precisely the cuts of \(G\). This also gives the exact rank test below without an expansion assumption.

Let \(F\) be a set of \(M=Y^{-1}ZY\) pairs and \(E\) their endpoints. Let \(I\) be the symmetric difference of their numerical site intervals, where the interval between stations \(i\le j\) is \(\{2i,\ldots,2j-1\}\). Use coefficients as masks in the following symmetric differences:
\[
       J=I\triangle aYE\triangle bY^2E,\qquad
       f=\partial_W J,\qquad g=c\,\partial_X(YE).
\]
As in the two-substitution identity, \(f\) is the station form of \((T^2+aT+bI_s)\) on the sum of the input letters corresponding to \(F\). Here \(I_s\) denotes the identity operator. The vector \(g\) gives the constant term on the same input. Therefore \(P(T)\) vanishes on this input exactly when \((f,g)\) is a cut of \(G\).

## Encoding a zero row sum

Use the four auxiliary trees from the two-substitution argument, including the paths for the order-preserving classes. At a node take \(F\) to be its incident edges. Over each tree the sets \(I\) use each site at most twice and the sets \(E\) use each endpoint at most twice. Consequently \(\sum(|J|+|E|)=O(s)\), and every column in the array of \((f,g)\) occurs at only \(O(1)\) nodes. Test these rows against cycles of length at most \(\ell\) generating the cycle space of \(G\). The matrix of these cycle evaluations has rank at most \(R\) by the exact cutspace test, and each of its columns has support \(O(\ell)\). A column basis therefore bounds the number of exceptional nodes by \(O(\ell R)\). This reasoning also applies when the bounds are trivial because \(\ell R\) is large.

At an ordinary node choose a smaller side \(D\) of the cut with boundaries \(f,g\). Its site count is at most \((|f|+|g|)/h\). The sets
\[
        J\triangle YD,\qquad YD\triangle cY^3E
\]
are invariant under \(W,W_2\), respectively: their corresponding pair parities are \(f+\partial_XD\) and \(g+\partial_WD\). Draw the edges of each known matching inside its invariant set. If \(D\) has odd size, each set has odd size as well; join their unmatched singleton sites \(Y0,Y^20\) by their known \(Y\)-arrow. Attach each endpoint occurrence at \(p\) to the station of \(p\) and, according to \(a,b,c\), to the stations of \(Yp,Y^2p,Y^3p\). Every station now has even degree: after the two copies of \(YD\) cancel, the projection of \(I\) consists precisely of the endpoint stations, including station zero with its actual parity. Each occurrence has odd degree because \(P(1)=1\). This gives a matching of the endpoint occurrences by walks in \(X,Y,W,W_2\).

For the length bound retain the individual sites while joining germs. At a site with matching edges of both kinds and no exceptional germ, continue from one edge to the other at that site. The two sites of an \(X\)-station can be joined by its known \(X\) arrow whenever needed to pair the remaining germs, since the station has even total degree. Apart from \(O(1+|J|+|E|)\) stops, these walks run alternately along the two known matchings. Discard closed walks with no endpoint. Code each alternating segment by its first matching and a self-delimiting binary length. The total segment count is \(O(s)\) and the total uncompressed length is \(O(s+s/h)\). Concavity of the logarithm bounds the code by \(O(s\log(2+1/h))\) bits. Finite choices for other steps and terminal occurrence slots use \(O(s)\) further bits.

The [auxiliary-tree circuit decoding](the-binary-rank-of-two-interval-substitutions.md#recovering-the-true-pairs) now applies verbatim. The walks pair the marked occurrences at ordinary nodes. After joining their two slots, only \(O(\ell R)\) paths go between distinct exceptional nodes, by the cut property of tree edges. Pair their ends explicitly, then read the true noncrossing pairs on the resulting closed circuits. This recovers \(M\), hence \(Z=YMY^{-1}\) and the numerical order. The initial connected plane pair \(X,Y\) costs \(O(s)\) bits.

For \(c=0\) there is a sharper graph choice. Contract all \(W\)-edges of \(G\); its vertices are the joint \(Z,W\) components, weighted by site count. The allowed \(D\)'s are exactly unions of these vertices. The same proof works using the expansion and cycle lengths of this contracted graph, with only the \(X\)-edge parities to test. A single contracted vertex needs no cut correction.

## A bound using only the known alternating orbits

Let \\(C\\) run over the orbits of \\(X,W\\). Independently of the expansion, the walk code above costs
\\[
                 O\\!\\left(s+\\sum_C |C|\\log(1+|C|)\\right)
\\]
bits, with the same further exceptional-node cost. For this alternative always take the side \\(D\\) excluding the \\(Z\\)-singleton. It has even size, so there are no singleton corrections. A segment in a \\(W,W_2\\) orbit follows an alternating path or circle without reusing any matching edge; it has length at most the number of sites in that orbit (or that number plus one). A break belongs to \\(J\\), to an endpoint or to one of its first three \\(Y\\)-images, or to the \\(X\\)-mate of such a site. Each physical site occurs in only a bounded number of these marked sets over all nodes. Hence over one \\(W,W_2\\) orbit there are \\(O(|C|)\\) starting positions counted with their multiplicities, where \\(C\\) is its preimage under \\(Y\\). Encode the length of each such segment in \\(O(\\log(1+|C|))\\) bits. The advertised cost follows. In particular bounded alternating orbit size gives exponential inventory at cubic rank zero even for arbitrarily small expansion.

## An overlap determinant

If \(T(T^2+T+I_s)=0\), then \(\ker T\) and \(\operatorname{im}T\) are complementary. A vector in their intersection is both killed by \(T\) and killed by \(T^2+T+I_s\), hence it is zero. The image is spanned by endpoint differences of the \(M\)-edges on \(X\)-stations. Its quotient records one parity per joint \(X,M\) circuit, omitting the path with the singletons. The kernel has basis the cuts \(\partial_X(YD)\) with \(D\) one such circuit, since \(YD\) runs over the non-root \(Z,W\) circuits. Consequently the square matrix
\[
                   (\,|C\cap YD|\bmod 2\,)_{C,D}
\]
on the non-root \(X,M\) circuits is invertible. Indeed its columns are just the basis of the kernel projected to the quotient by the image. This conclusion needs no expansion.

The [certificate verifier](verify_cubic_path_cut_certificates.py) checks all eight coefficient triples, the two boundaries, both choices of cut side and the parity at every walk station. It tests every permutation on five sites and fixed-seed inputs up to 27 sites.
