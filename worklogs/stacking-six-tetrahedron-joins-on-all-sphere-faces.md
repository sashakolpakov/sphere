# Stacking six-tetrahedron joins on the faces of unequal spheres

Let \(S_N\) count unlabelled, unoriented generalized triangulations of \(S^3\) with \(N\) tetrahedra and let \(a_n\) count the one-vertex spheres with an ordered tetrahedron. Write \(A(z)=\sum_n a_nz^n\). Using the six-tetrahedron inventory alone, the unrestricted rate satisfies
\[
                     \lambda=\lim_{N\to\infty}S_N^{1/N}>9.4925364182 .
\]
The previous bound was \(9.40949348\). The [four-tetrahedron one-vertex join](four-tetrahedron-joins-at-the-one-vertex-growth-rate.md) feeds improved counts back into this inventory and raises the bound to \(9.8503547747\). A join uses six extra tetrahedra, works on folded faces and allows ordered lists of joins on the *same* face. All input pieces and site choices survive in the uncoloured triangulation. The coefficient formula below applies to trees of arbitrary arity and unequal sizes. The numerical certificate uses a finite part of this family. [Exact certificate](verify_six_tetrahedron_face_joins.py) · [Previous planar-map stock](planar-medial-cores-in-the-unrestricted-growth-bound.md) · [Earlier eight-tetrahedron tree construction](independent-face-ports-in-trees-of-sphere-triangulations.md)

## An arbitrary flagged sphere gives a ball with two triangular boundary faces

Take a flagged sphere \(X\). Call its first three parameter corners \(A,B,C\), in the designated bank of the selected face. Insert a two-tetrahedron pillow there, with new centre \(p\). Its two tetrahedra are cones from \(p\) over the face, with the side faces paired by their formal corner labels. In the internal face \(pAB\) insert a second pillow with centre \(q\). In the internal face \(qpA\) insert a third with centre \(r\). Open the new internal face \(rqp\). Its three vertices are distinct and fresh, so the opened sphere is a ball with two triangular boundary faces. Choose as entry bank the one reached from the original flagged tetrahedron. The ball has exactly \(|X|+6\) tetrahedra. Each tetrahedron has at least one old vertex of \(X\), and all the old vertices remain connected by old edges.

Across one side of the construction the new tetrahedra, in order from the input, are
\[
                     pABC,\qquad qpAB,\qquad rqpA .
\]
On the other side they have the same charts transported through the old face pairing. In the extracted ball the boundary vertices \(r,q,p\) have respectively two, four and six tetrahedron corners. From the designated bank one recovers \(A\) as the fourth formal corner beside \(rqp\). Cross the face opposite \(r\) to recover \(B\), cross opposite \(q\) to recover \(C\), and cross opposite \(p\) to recover the original flagged tetrahedron. Repeating on the other bank gives its old face map. The inverse uses parameter corners even when all of \(A,B,C\) or their side edges agree in the original table.

Insert the ball into any physical face of another sphere. One bank of that face and one of the six bijections of the boundary vertices to its three parameter corners specify the attachment. On the second bank use the old face transport. To see this is a relative ball replacement even at a folded face, first attach the ball to the selected face of an isolated parameter tetrahedron. The union is a ball with the original boundary chart, with the far bank taking the place of that face. Reapply the old outside face maps. The same argument works if the two original bank tetrahedra agree. It also permits a sequence of balls in one physical face. [Regina reconstruction after relabelling](verify_three_pillow_face_join_geometry.py)

## Counting all the sites of a tree

First let all \(k\ge2\) inputs have one vertex. Their original vertices remain distinct, one per piece. Each old tetrahedron is monochromatic, meaning all four of its corners represent that piece's vertex. The six mixed tetrahedra on a tree edge involve exactly its two endpoint vertices. Two have three corners at one end, two have two at each end, and two have three at the other end.

A direct model for the six tetrahedra takes the two copies of the triangular prism in the product of a two-triangle sphere with an interval. Triangulate each prism by the three tetrahedra displayed above and match the rectangular sides of the two prisms. Each of the two ends has two triangular banks and three corner positions of different degrees. This description is symmetric under interchanging ends and reversing the staircase. With the two ends named, its only nonidentity automorphism exchanges the two prisms simultaneously. Thus on two prescribed parameter face sites there are \(12^2/2=72\) distinct attachments relative to the original incidences. Equivalently, take a bank convention at the parent site, six orders there and twelve choices of the bank and order at the child site. The collar inverse distinguishes these choices.

At a vertex piece distribute the incident named tree edges among all its physical faces, as a linearly ordered list at each face. Use a bank convention to read each list. Insert the tree edges successively. Before installing an edge its endpoint pieces belong to distinct connected components. At each end its position among the previously installed neighbours selects the present face in the appropriate list. It still has the original three parameter positions. Applying the ball operation joins the components as spheres and preserves the orders.

For the inverse, each set of mixed tetrahedra involving the same pair of true vertices is exactly one six-tetrahedron product. Its boundary pairs and their three corner transports are intrinsic after its four outside facets have been unpaired. At a given true vertex, start from any surviving monochromatic tetrahedron facet and alternately follow the actual outside pairing and the transport from one bank to the other on the *same end* of a product. This reaches its original monochromatic mate, reads its whole ordered list, and composes the original face map. Thus the tree, the monocolour pieces and all attachments are recovered up to isomorphism. Multiple visits to one physical face and self-pairings between different facets of one tetrahedron preserve the formal incidences used in this inverse.

Let \(s=\sum_i n_i\) and \(t=s+6(k-1)\). The number of fully flagged spheres in this class is at least
\[
 \frac{2^k3^{k-1}t}{k(k-1)}
       {2s+2k-3\choose k-2}\,[z^s]A(z)^k .                     \tag{1}
\]
To count, first give the tree vertices distinct temporary names. For \(x=2n_i\) physical faces and \(d_i\) incident edges, there are \(x^{\overline{d_i}}=x(x+1)\cdots(x+d_i-1)\) ways to distribute the edges in face lists. Indeed one may order all the edges and split the order into \(x\) possibly empty lists. With fixed representatives of the pieces, changing a bank convention reverses the list at that face and preserves the count. The Prüfer word of the labelled tree uses name \(i\) exactly \(d_i-1\) times. Summing over trees gives
\[
   \sum_T\prod_i (2n_i)^{\overline{d_i}}
     =(k-2)!\Big(\prod_i 2n_i\Big){2s+2k-3\choose k-2}.
\]
This is the degree-\((k-2)\) coefficient of \(\prod_i(1-u)^{-(2n_i+1)}\) times the prefactor.

For each piece size \(n_i\) the sum of \(1/|\mathrm{Aut}|\) is \(a_{n_i}/(24n_i)\). Multiply these masses by the site count and \(72^{k-1}\). The action on attachments has the right stabilizers because fixing the pieces and their parameter slots fixes every tetrahedron of every collar. Forget the temporary vertex names at cost at most \(k!\) in this weighted count, then multiply by \(24t\) to flag the output. This gives (1), also when several pieces are isomorphic. For \(k=2\) it gives \(6t[z^s]A(z)^2\). For \(k>2\) the binomial factor counts choices that are lost when each face is allowed just one neighbour.

## Adding the trees to the sphere inventory

Each tree is a core for substitution on embedded triangular rims. A triangle lies inside one original monochromatic piece or has corners on the endpoints of a single tree edge, so there are no faces with three distinct vertices. Each true vertex carries an original loop. Its corner degree is \(4n_i+12d_i\). The face counts by one, two and three distinct true vertices are \(2s+2(k-1),10(k-1),0\). The counts of tetrahedra of patterns \(aaaa,aaab,aabb,aabc,abcd\) are \(s,4(k-1),2(k-1),0,0\).

Apply the existing stellar and pillow decorations and then open the resulting eligible triangular faces to arbitrary framed slit spheres. Stripping the decorations restores the tree base. The genuine degree-two pillow centres disappear first, then the degree-four stellar leaves. All original vertices retain their loops and have degree at least six. For \(t\ge10\) the new stock lies above the earlier raw two-vertex inventory. At \(t=8,9\), the two-piece sources belong to that inventory. Both original vertices carry loops, so neither comes from a one-vertex sphere by a single new-centre move. Subtract the predicted 6,912 and 62,208 flags respectively from the previous coarse two-vertex lower counts and give those flags the full profile weight. This is valid even with lower counts: every such tree admits all choices in the coarse bound, and both its full weight and its excess over that coarse weight have nonnegative coefficients. After pillow stripping a proper stellar descendant has at least three vertices, whereas a coarse-only source has two. The other earlier bases have size at most seven, have only one loop-bearing vertex, or come from the loopless planar medial family. The stellar and pillow inverses for those families therefore separate them after decoration as well. Different tree profiles are disjoint by the recovered piece count and size. [Decoration and weight proof](multivertex-cores-in-the-sphere-growth-certificate.md) · [Native substitution identity](closed-sphere-cores-and-unrestricted-triangular-insertions.md)

The verifier uses the existing lower counts \(a_n\) through 75, the entire two-piece convolution of those counts and all \(k\ge3\) through total size 75. It applies (1) once per profile. With \(z=1/9.4925364182\), the four rational test points for the native fixed-point operator are \(0.45338724637+j(0.0000002)\), \(j=-2,-1,1,2\). The exterior secant bounds and convexity leave a uniform positive margin exceeding \(1.11\times10^{-11}\). The finite-witness and flag-forgetting argument in the native substitution proof gives the strict all-size rate. As an independent check of the multiplicities, the geometry verifier with the `--mass` option enumerates the unlabelled outputs on two and three copies of the one-tetrahedron one-vertex sphere. Summing actual tetrahedron flags gives 6,912 and 2,799,360 respectively, in agreement with (1).

## A volume and vertex-weight inequality for arbitrary inputs

Let \(B(z,y)=\sum b_{n,v}z^ny^v\) count all fully flagged spheres by tetrahedra and true vertices. Regard \(r,b\) as weights for red and blue vertices. At every physical face of a flagged parent, insert an ordered list of children. One option is a bare two-tetrahedron pillow with a single blue interior vertex. The other option is the three-pillow ball from an arbitrary fully flagged sphere, with any of the six corner alignments. Colour all original parent vertices red and all old vertices of each child blue. The fresh boundary vertices of every child become parent vertices on attachment. Then coefficientwise
\[
 \begin{split}
  P(z,b)&=z^2b+6z^6 B(z,b),\\
  B(z,r+b)&\ \succeq\
       B\!\left(\frac{z}{(1-P(z,b))^2},r\right).                \tag{2}
 \end{split}
\]
The root stays in its original parent tetrahedron. The all-red tetrahedra are precisely the parent tetrahedra. The connected components of the graph induced by the blue vertices identify the individual children since the original edges of each child connect its old vertices. Every nonparent tetrahedron contains a blue corner of exactly one component. Extracting these tetrahedra recovers each ball as a parameter table with its own boundary, undoing the vertex identifications made by the parent. Traversing the lists and restoring the parent face charts fixes the bank conventions from the recovered flag. The boundary degrees then recover each of the six alignments and the child flag. The bare pillow is distinguished by its size. This is an injection into flagged spheres with vertex colours. On a flagged sphere every automorphism fixes all tetrahedron slots, so the coefficient of \(r^v b^j\) on the left accounts for exactly the possible vertex subsets.

For one consequence, suppose \(\lambda<\infty\) and put \(R=1/\lambda\). Let \(\lambda_{\le\delta}\) be the limsup exponential rate of the spheres with at most \(\delta n\) true vertices. Writing \(A(z)=[y]B(z,y)\), set
\[
           p=4R^2\bigl(1+6R^4A(R)\bigr).
\]
For \(0<\delta<p/2\) one has
\[
 \lambda_{\le\delta}\ \le\
   \lambda\,\exp\!\left(-\tfrac12 D(2\delta\Vert p)\right),
 \qquad D(x\Vert p)=x\log(x/p)+(1-x)\log((1-x)/(1-p)).         \tag{3}
\]
In particular the assemblies have a strict rate gain over all sequences with sublinear numbers of vertices, even when the allowed number tends to infinity.

Here are details at the radius. Denote the radius of \(B(z,y)\) in \(z\) by \(R(y)\) for \(0<y\le1\). Comparing the coefficients of \(b^1\) in (2) gives
\[
 \partial_y B(z,y)\succeq L B(z,y),\qquad
 L=2z^3(1+6z^4A(z))\,\partial_z .
\]
In fact the \(y^0\) coefficient on the left is \(A(z)\), while \(LB(z,0)=0\). Formal iteration gives \(B(z,y+h)\succeq B(\Phi_h(z),y)\), where \(\Phi\) is the flow of \(d\Phi/dh=2\Phi^3(1+6\Phi^4A(\Phi))\), \(\Phi_0=z\). All coefficients are nonnegative, so this comparison also applies by increasing finite truncation of \(A\). The bare flow alone gives \(R(y)^{-2}\le R^{-2}-4(1-y)\). Since \(y A(z)\preceq B(z,y)\), the radius of \(A\) is strictly larger than \(R\). Therefore \(A(R)\) is finite. For a start point increasing to \(R\), and over elapsed time \(1-y\), the inverse square of the flow decreases at instantaneous rate \(4(1+6\Phi^4 A(\Phi))\). Throughout the trajectory this is at least its initial value. Apply the radius comparison, using polynomial truncations first if necessary, to get
\[
                R(y)^{-2}\le R^{-2}(1-p+p y).
\]
Also \(R(y)^{-1}\) is bounded below by the positive one-vertex rate for all \(y>0\). In particular \(0<p<1\). For \(0<y<1\), the low-vertex count has rate at most \(y^{-\delta}R(y)^{-1}\). Minimizing the last bound gives (3), with the endpoint for sublinear sequences obtained by taking \(y\downarrow0\).

## How much of a finite-rate stock the insertions would occupy

Write \(b_n=\sum_v b_{n,v}\). In an insertion with just one blue true vertex, marking that vertex reconstructs the whole coloured output, including the parent flag and its chosen face. A bare pillow gives its blue vertex two corner occurrences. For a flagged one-vertex child of size \(m\), its blue vertex has \(4m+12\) corners. Weighting the marked vertex by this degree and using \(\sum_v\deg(v)=4N\) in every output gives the unconditional coefficient inequality
\[
 N b_N\ \ge\ (N-2)b_{N-2}
       +12\sum_{n+m+6=N}n b_n(m+3)a_m .
\]
Nonpositive-size terms are taken as zero. Cancelling \(z\partial_z B(z,1)\) after summation for \(0<z<R\) gives the following necessary condition at any positive unrestricted radius.
\[
             R^2+12R^6\sum_{m\ge1}(m+3)a_m R^m\le1 .            \tag{4}
\]
Each side of the comparison counts actual rooted spheres and their marked corners. No typicality assumption enters it.

There is also a density statement for the planted one-vertex spheres. Fix a library of \(\ell\) fully flagged one-vertex children of size \(m\). Call a vertex a copy if extracting all tetrahedra containing it, with their mutual face pairings, gives one of the padded balls, allowing either entry bank. Let \(J\) count distinct such vertices. For a finite \(\lambda\), any \(\delta<12\ell\,\lambda^{-(m+6)}\) gives a strict exponential rate gap for \(J\le\delta n\). To see this, start from that restricted stock and choose \(j\) of its \(2n\) faces for a single insertion each. There are \(\binom{2n}{j}(6\ell)^j\) choices. The resulting number of candidate vertices is at most \(\delta n+6j\). Only the at most five old vertices in the two original bank tetrahedra per insertion can have their induced stars changed, and each insertion adds one new candidate. Choosing the \(j\) intended vertices recovers the flag, the parent and every choice. If \(j=\lfloor\epsilon n\rfloor\), the output size is \(n+j(m+6)\). Stirling's formula for the two binomial factors shows that the log improvement per input tetrahedron over a putative full-rate restricted stock is
\[
      \epsilon\log\!\bigl(12\ell/(\delta\lambda^{m+6})\bigr)+O(\epsilon^2)
\]
for fixed \(\delta>0\). It is positive at sufficiently small fixed \(\epsilon\). The case \(\delta=0\) follows by inclusion. Passing from flags to unmarked inputs costs at most \(24n\). This permits simultaneous density conclusions for every member of a fixed finite collection of libraries. The volume inequality (4) charges all sizes at once.

## The remaining lower-bound step

Take a sparse-vertex stock realizing the optimal rate among \(v=o(n)\) sequences. Adding bare pillows on \(\lfloor\epsilon n\rfloor\) distinct faces supplies \(\binom{2n}{\lfloor\epsilon n\rfloor}\) choices per input. The colours needed to recover it cost only \(\binom{v+\lfloor\epsilon n\rfloor}{v}=\exp(o(n))\) for each fixed \(\epsilon>0\). If these enriched objects could be returned to \(o(n)\) vertices with at most \(C\epsilon n+o(n)\) extra tetrahedra and inverse multiplicity \(\exp(C\epsilon n+o(n))\), uniformly for small fixed \(\epsilon\), the extra \(\epsilon n\log(1/\epsilon)+O(\epsilon n)\) in the log count would contradict any finite sparse rate. The entropy calculation permits a much smaller saving. With \(j=\lfloor\epsilon n\rfloor\) and linear extra cost in \(j\), an inverse toll of
\[
           j\bigl(\log(1/\epsilon)-g(1/\epsilon)\bigr)+O(j)+o(n)
\]
in the logarithm suffices for any \(g(x)\to\infty\), even an iterated logarithm. The constants must be uniform as \(\epsilon\downarrow0\); the \(o(n)\) term can be taken at each fixed \(\epsilon\). Indeed the available entropy is \(j\log(1/\epsilon)+O(j)\), and the size charge against a putative finite rate is only \(O(j)\).

There is a concrete benchmark for this toll. The optimal exponential rate among \(v=o(n)\) inputs equals the one-vertex rate: the [arch construction](../sphere-reduction.md) adds \(v-1=o(n)\) tetrahedra with inverse cost at most \(\binom{n+v-1}{v-1}=\exp(o(n))\). Thus one may begin the sparse experiment on a full-rate subsequence of one-vertex parents. After inserting the \(j\) pillows, one arch in an internal face of each pillow merges its centre into the old vertex. These disjoint moves yield a one-vertex sphere of size \(n+3j\). Specifying the \(j\) arch tetrahedra costs at most \(\log\binom{n+3j}{j}=j\log(1/\epsilon)+O(j)\). The original tetrahedron flag identifies the old vertex after undoing the arches, and each new vertex identifies its pillow. This supplies the geometry at the leading entropy cost. An unbounded saving per selected face on a full-rate stock, including all costs of selecting that stock, is still missing.
