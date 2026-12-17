# Counting returns by four face readings

In the [one-shore count](one-marked-sheet-and-one-conjugated-matching.md), fix the two permutations on the first side of a bipartite tetrahedron table. There are \(m\) tetrahedra on each side. Write \(c\) for the number of alternating polygons of the two matchings \(u,w\), and \(h\) for the binary rank of their incidence columns in the \(4m\) paired faces. A column records face passages with multiplicity reduced modulo two. On a connected table the native return group has binary first Betti number \(2m+1-h\).

## A finite sum on face inventories

Give every flag a colour in \([s]\) and an element of a finite group \(G\) of order \(q\). Across either matching the colour stays constant and the element is inverted. Around each \(\gamma\)-triple the three elements, in cyclic order, multiply to one. Let \(Z_G\) count the group labellings on a given table. There are \(s^c Z_G\) combined labellings.

On one tetrahedron every edge has its own colour. Its group transports come from four vertex potentials \(p_a\in G\), with \(p_0=1\). The flag \((a,b,c,d)\) carries \(p_b^{-1}p_a\). Its next two flags around \(\gamma\) carry the transports from \(a\) to \(c\) and from \(c\) to \(b\). Conversely the triangle equations recover the potentials by propagation. The tetrahedron has \(s^6q^3\) states. Let \(F_{s,G}(\mathbf X)\) sum one monomial per state, with four factors recording the cyclic types of its four ordered face readings. On the other shore use the same template on the named flags. Conjugation by the unknown registration takes its matching to \(w\) and commutes with \(\gamma\). Inversion on the opposite physical flags reverses both the triangle order and the directed transports.

For an inventory \(T=(T_\tau)\) of \(4m\) cyclic face types write \(A_T=[\mathbf X^T]F_{s,G}^m\). The number \(l_\tau\) of distinct rotations of a type is one or three. Two readings can register exactly when their inventories agree. The number of registrations between them is \(\prod_\tau T_\tau!(3/l_\tau)^{T_\tau}\). Thus the raw sum over the \(W_m=3^{4m}(4m)!\) registrations is
\[
 B_m(s,G)=\sum_T A_T^2\prod_\tau T_\tau! (3/l_\tau)^{T_\tau},
 \qquad \mathbb E[s^c Z_G]=B_m(s,G)/W_m .
\]
A uniform registration induces a uniform matching. Every connected component contains equal numbers of tetrahedra from the two sides since each side supplies the same number of faces. The raw connected sum is consequently
\[
 (m!)^2[z^m]\log\!\left(1+\sum_{k\ge1} B_k(s,G)z^k/(k!)^2\right).
\]
This uses two independent label sets of tetrahedra. Fixing a left root and subtracting its proper component gives the same formula.

For \(G=\mathbb F_2^j\), the vectors are constant on each polygon and satisfy the face equations given by its incidence column. Hence \(Z_G=2^{j(c-h)}\). Interpolation in \(s\) and \(2^j\) recovers the joint distribution of \((c,h)\), including its connected restriction.

For general \(G\), these labels are flat edge connections of the primal complex. With \(v\) primal vertices and \(X\) the complex including those vertices, normalizing on a spanning tree gives, in the connected case,
\[
             Z_G=q^{v-1}|\operatorname {Hom}(\pi_1(X),G)|.
\]
Other edges may be loops, and a triangle may visit the same edge repeatedly. To apply this to the native group \(Q\), first restrict to \(h=2m+1\). The vertex-truncated orientable manifold then has zero binary first homology. By duality the image of its boundary in first homology has dimension half the boundary's first Betti number. Thus all vertex links are spheres, \(\pi_1(X)=Q\), and \(v=c-2m\) by Euler characteristic. [Native group and link criterion](fixed-closed-manifold-groups-in-the-six-return-count.md)

Taking \(G=\mathbb F_2^j\times D^k\) computes the moments of \(|\operatorname{Hom}(Q,D)|\) on each connected full-rank stratum. After interpolation in \(s,2^j\), divide by \(|D|^{k(c-2m-1)}\). The positive integer whose moments are obtained is at most \(|D|^{2m+1}\) by the generator count. Its histogram is therefore determined. For fixed \(m\), increasing \(D=S_d\) eventually leaves exactly the sphere count in the bin with one homomorphism: every nontrivial closed three-manifold group here has a nontrivial finite image, which embeds in a symmetric group. The cutoff degree can depend on \(m\). [Residual finiteness, assertion C.25](https://www.mi.uni-koeln.de/~stfriedl/papers/3-manifold-groups-v3.pdf)

## A uniform estimate on the finite-group sum

For every fixed finite group of order \(q\), including nonabelian groups,
\[
        \mathbb E Z_G=1+\frac{q-1}{18m}+O_G(m^{-2}).
\]
This also holds conditionally on connectivity. Uniformly over groups of order \(q\le m^\eta\) for any fixed \(0<\eta<1/9\), both means are \(1+o(1)\). Here \(s=1\).

To control the large inventories, give the \(q^3\) local states any distribution. Write \(A\) for the random state, \(U_i\) for its ordered reading on face \(i\), and \(E_{ij}\) for the shared edge transport of faces \(i,j\) in a fixed reference direction. Any two faces determine the state. Their mutual information is at least the entropy of the shared transport, a function of either. Hence
\[
   H(U_i)+H(U_j)\ge H(A)+H(E_{ij}).
\]
A uniform spanning tree of the tetrahedron contains each edge with probability one half. Its three transports determine \(A\), so \(\sum_{i<j}H(E_{ij})\ge2H(A)\). Summing the six face-pair inequalities now gives \(3\sum_i H(U_i)\ge8H(A)\). Let \(F\) be a uniform face with an independently uniform cyclic starting point, retaining its ordered reading. Concavity gives \(H(F)\ge\sum_i H(U_i)/4\). In particular
\[
                        2H(A)\le3H(F).
\]
In the inventory sum the numerator chooses two state histograms, while the denominator distributes \(4m\) faces. For fixed \(T\), its coefficient \(A_T\) is at most \((m+1)^{q^3}\exp(m\max H(A))\) over empirical distributions producing it. Its orbit has size \((4m)!\prod_\tau l_\tau^{T_\tau}/T_\tau!\ge(4m+1)^{-q^2}\exp(4mH(F))\) by the multinomial bound. There are at most \((4m+1)^{q^2}\) inventories, since the first two elements determine the third. Thus the contribution from any set of inventories is at most \(\exp(O(q^3\log(m+1))-m\inf H(F))\), with absolute implicit constant.

Let \(k\) count faces with reading different from \((1,1,1)\). Each nonconstant triple has three rotations and contributes no atom exceeding \(1/3\). A constant nonidentity triple uses an element \(g\) of order three. Sites labelled \(g\) and \(g^{-1}\) are equinumerous since \(u\) pairs inverses, so this atom has mass at most \(1/2\). The largest atom of \(F\) has mass at most \(\max(1-k/(4m),1/2)\). Hence \(mH(F)\ge(\log 2)k/4\).

For sparse inventories retain just the set of \(k\) occupied faces. A nonconstant tetrahedral state has three occupied faces when exactly one vertex potential differs from the other three, and four otherwise. The polynomial enumerating these possibilities is
\[
    L(x)=1+4(q-1)x^3+(q^3-1-4(q-1))x^4 .
\]
At fixed \(k\) the contribution is at most \(([x^k]L(x)^m)^2/\binom{4m}{k}\), since the two supports must register. For \(1\le k\le m\) and \(q\ge2\), substituting \(x=(k/(mq^3))^{1/3}\) and using \(\binom{4m}{k}\ge(4m/k)^k\) bounds this by \((Cq^2(k/m)^{1/3})^k\) with absolute \(C\).

For fixed \(q\) the entropy bound handles all \(k\ge C_G\log(m+1)\) with aggregate \(O_G(m^{-2})\). Below that cutoff the sparse bound sums to \(O_G(m^{-2})\) for \(k\ge6\): check \(6,7,8\) separately and use \(m^{-k/4}\) from 9 onwards. At \(k=4\) there is just one active tetrahedron per side, giving \(O_G(m^{-2})\). The values 1, 2 and 5 are impossible. For \(k=3\), fixing the nonidentity potential difference \(a\) from an ordinary corner to the exceptional corner gives four choices per tetrahedron and three copies of the cyclic type \([(1,a,a^{-1})]\). These types are distinct for distinct \(a\), each with three rotations. Their contribution is exactly
\[
        (q-1)\frac{16m^2}{3^3\binom{4m}{3}}
          =\frac{q-1}{18m}+O_G(m^{-2}).
\]
For growing \(q\) choose \(3\eta<b<1-6\eta\). The sparse bound sums to \(o(1)\) through \(k\le m^b\), and above that cutoff the entropy bound is \(\exp(-\Omega(m^b))\). The identity labelling contributes one.

The probability of disconnection is \(O(m^{-2})\) by summing \(\binom mj^2/\binom{4m}{4j}\) through \(j\le m/2\). Each term is at most \(\binom mj^{-2}\). For fixed \(G\) the contribution to the mean on disconnected tables obeys the same bound times \(\sup_k (\mathbb E Z_G(k))^2<\infty\) by independence on the separated parts. For growing \(G\) use \(Z_G\ge1\) and the unconditional estimate.

For binary labels every occupied face is a rotation of 011, so in this case the entire mean equals
\[
                \sum_{k=0}^{4m}
          \frac{([x^k](1+4x^3+3x^4)^m)^2}{3^k\binom{4m}{k}} .
\]
In particular the incidence columns are independent with probability \(1-O(1/m)\). This is full column rank. The sphere condition needs rank \(2m+1\), which also demands enough columns.

A connected sphere with at least \(v_0\) vertices contributes at least \(q^{v_0-1}\) states. Taking a cyclic group of order \(\lfloor m^\eta\rfloor\) gives upper probability \((1+o(1))\lfloor m^\eta\rfloor^{1-v_0}\). At one vertex every sphere contributes just the identity. This estimate alone cannot give the target probability at that stratum.

## Exact probabilities on small tables

Write \(R_{2m}\) for the number of bipartite sphere triangulations rooted at an ordered tetrahedron. Each unmarked sphere contributes \(48m/|\operatorname{Aut}(T)|\). Choosing an orientation and dual shore instead gives mass \(4/|\operatorname{Aut}(T)|\), with stabilizers retained. Fixing the named tetrahedral table multiplies this latter sum by \(12^m m!\). Thus
\[
  \#\{\text{successful named matchings}\}=12^{m-1}(m-1)!R_{2m},
  \qquad \#\{\text{all named matchings}\}=3^{4m}(4m)!/(12^m m!).
\]

| Tetrahedra | Unmarked bipartite spheres | Rooted | Successful matchings | All matchings | Sphere probability |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 | 162 | 1/162 |
| 4 | 2 | 7 | 84 | 918,540 | 1/10,935 |
| 6 | 5 | 79 | 22,752 | 24,552,574,200 | 316/341,007,975 |
| 8 | 26 | 1,165 | 12,078,720 | 1,809,770,244,282,000 | 1,864/279,285,531,525 |

The [unpurged census](count_one_shore_return_probabilities.py) enumerates all closed orientable gluings of the connected bipartite facet pairings. Independent direct matching enumeration gives 162 connected, 26 with enough polygons, and 9 with full binary rank at two tetrahedra. At four tetrahedra these three counts are 892,296, 21,192 and 2,772. The six-tetrahedron manifold census has 8,007 rooted binary homology spheres and 79 rooted integral homology spheres, all 79 sphere roots. At eight tetrahedra the sphere census exhausted 26 bipartite facet pairings and all 7,128 connected orientable closed manifold triangulations admitted by them. The [inventory verifier](verify_face_inventory_moments.py) compares the connected formula with explicit matchings for four choices of palette and binary group through four tetrahedra. It also verifies a nonabelian \(S_3\) mean of \(118/27\) at two tetrahedra.

For unrestricted spheres the exponential upper bound is equivalent to \(P_m\le m^{-2m}e^{O(m)}\). A subsequence with \((\log P_m+2m\log m)/m\) unbounded above would give the superexponential lower bound. Both directions follow from the flag transfer and the labelled mass formula. The finite-group estimate controls a specific weight inside this comparison.

## A positive coefficient sufficient for the general upper bound

At each tetrahedral edge allow one unselected colour and \(t\) selected colours. Use \(G=\mathbb F_2^j\) of size \(q=2^j\), and require the group element to vanish on every unselected edge. Run the same four-face inventory and connected-component extraction as above. Divide by \(W_m\), the total number of registrations. The resulting values are those of a polynomial
\[
 \mathcal I_m(t,q)=\mathbb E\!\left[
    \mathbf1_{\rm connected}\sum_{J\subseteq\{1,\ldots,c\}}
       t^{|J|}q^{|J|-\operatorname{rank}_2 M_J}\right],
\]
where \(M_J\) consists of the selected polygon columns. Indeed an ordinary colour selects entire polygons independently, and the permitted group vectors belong to the kernel on the selected columns. Both variable degrees are at most \(6m\), since every polygon occupies at least two flags. Integer palettes and powers of two therefore determine this polynomial exactly.

Set \(d=2m+1\). The one coefficient \(B=[t^d q^0]\mathcal I_m\) counts independent sets of \(d\) polygons in expectation. Only binary incidence ranks enter this coefficient. More precisely, if \(U_m\) is the probability of a connected table with zero binary first Betti number of the native group, then
\[
               P_m\le U_m\le B\le \binom{6m}{d}U_m .
\]
Full rank gives at least one basis; rank deficiency gives none. Thus a bound \(B\le m^{-2m}e^{O(m)}\) is equivalent to the exponential bound for the binary homology sphere class and suffices for the unrestricted sphere upper bound. This positive-coefficient estimate can allow every perfect group in the [large-witness family](sharp-permutation-witness-degrees-for-brieskorn-return-groups.md).

There is also an exact interpretation of the multiplicity. For any connected full-rank table, the binary kernel of the face-by-polygon matrix is the space of edge labellings with zero sum around the triangles. Its dimension is \(c-d=v-1\). It contains all vertex coboundaries, a space of dimension \(v-1\), so they are equal. A chosen set \(J\) of \(d\) columns is independent exactly when the complementary primal edges support a connected spanning graph: any disconnection gives a nonzero vertex cut supported in \(J\). The complement has \(v-1\) edges and is therefore a spanning tree, with loops and parallel edges allowed in the original graph. Thus \(B\) weights each accepted table by its number of primal spanning trees. One-vertex inputs have weight exactly one. The verifier checks the selected-edge polynomial against explicit subsets as well as computing the basis totals.

Direct column enumeration gives 40 and 16,704 bases over all named connected matchings for two and four tetrahedra. Independently the primal matrix-tree census gives the same totals and 18,510,336 at six tetrahedra. Divide by the corresponding all-matching counts in the table to obtain the coefficients in probability normalization.
