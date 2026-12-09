# Counting matched edges across large cuts

Fix a degree bound \(\Delta\), a radius \(R\) and \(0<\epsilon<1/2\). Recursively split a connected graph into two connected induced subgraphs, each containing at least an \(\epsilon\) fraction of its parent's vertices, stopping at bounded order. At one split write \(a,b\) for the two shore orders, \(k\) for the number of cut edges, and give every cut edge a distinct half-edge slot on each shore. Two slots on the same shore are close if their endpoints have distance at most \(R\) **inside that shore**. This includes distinct slots at a common endpoint. Write \(u,v\) for the number of components of the two proximity graphs on the used slots. Write \(c\) for the number of components after intersecting their edge sets using the *actual* port matching.

Conditional on both child graphs, an upper bound for the number of assemblies with these parameters is
\[
 C^k\binom{\Delta a}{u}\binom{\Delta b}{v}\,c!.
\]
To prove this, allow \(\Delta\) possible slots at each vertex and fix arbitrary canonical numberings of the child graphs and slots. The proximity graph on *all* possible slots of either shore has bounded degree depending only on \(\Delta,R\). To describe the used port set on the first shore select its \(u\) component roots among these slots. In increasing root order give each component a rooted ordered spanning tree and specify each child by its local neighbour number. The tree shapes and their sizes cost \(C^k\) in total. Do the same on the second shore. To specify the matching choose one root pair per component of the intersection graph. The root sets on the two already known \(k\)-element port sets cost at most \(4^k\), and their bijection costs at most \(c!\). Each component is a connected set of pairs in the direct product of the two proximity graphs. Reading a rooted ordered spanning tree, record a bounded-choice step in each coordinate for every edge. This recovers every matched pair, at total cost \(C^k\). Discard incompatible records.

For the whole hierarchy, the plane binary tree and bounded terminal graphs cost \(\exp(O(n))\). Each actual graph edge crosses a split only at the lowest common ancestor of its two endpoints. Thus \(\sum k\le \Delta n/2\), even when individual cuts have order linear in \(n\). The integer parameters at each split cost \(C^k\), for instance in unary. Consequently the graphs admitting a hierarchy whose total
\[
 \sum_{\rm splits}\left[
   \log\binom{\Delta a}{u}+\log\binom{\Delta b}{v}+\log(c!)
 \right]
\]
is at most \(D\) have count at most \(\exp(O(n)+D)\). In particular a connected common proximity graph at every cut suffices for exponential counting, without a cutwidth hypothesis. In this case \(u=v=c=1\). Charge the cost \(O(\log m)\) at order \(m=a+b\) evenly to its \(m\) vertices. The orders along a vertex's branch grow by at least a factor \(1/(1-\epsilon)>1\) upwards, so the per-vertex charges sum to \(O_\epsilon(1)\).

## What short spanning cycles prove at one cut

Suppose the cycles of length at most \(L\) span \(H_1\) of the graph being split, and take \(R=L-2\). Orient the \(k\) cut edges from one shore to the other. Their coordinates in circulations span the whole hyperplane of coordinate sum zero, since both shores are connected. A short cycle crosses the cut in consecutive pairs joined on the first shore by paths of length at most \(L-2\). Its cut vector is a sum of signed differences of close pairs. The dimension of all such differences is \(k-u\). This forces \(u=1\), and the other shore gives \(v=1\). Cycles crossing exactly twice give close pairs on *both* shores. If the projected span of those cycles has codimension \(d\) in the cut hyperplane, then \(c\le d+1\). This argument works over any field. Timár's Lemma 1 is a closely related cutset-connectivity statement for arbitrary cycle-space generating sets. It gives an odd crossing with either side of any nontrivial partition of a bond. His Lemma 2 uses an ambient supergraph to connect the exposed boundary. [Timár, Lemmas 1–2](https://arxiv.org/pdf/0711.1713#page=3)

Thus the cost of specifying a possibly large matching at such a cut is bounded by \(C^k\Delta^2ab(d+1)!\). Full short span of the entire graph does not automatically supply it in every recursively induced part. Even at a single cut in a graph with trivial local cover, the common proximity graph can have linearly many components, as follows.

## A balanced matching of two cycles in a graph with identity 8-local cover

Let \(p\) be a positive integer, \(q=p^2+1\), and \(k=2q\). On the torus \(\mathbb R^2/\mathbb Z^2\) take the two horizontal lines \(y=\pm1/4\) and the two slope lines \(qx-py=\pm1/4\bmod1\). Each is a simple closed circle since \(p,q\) are coprime. The involution \(z\mapsto-z\) exchanges the circles within each family. Their images in the quotient sphere are two simple circles \(A,B\) meeting in \(k\) points. The complement consists of disks having at most four sides. Indeed the torus arrangement is the preimage of a \(2\)-by-\(2\) rectangular grid under the torus covering \((x,y)\mapsto(y,qx-py)\). In the sphere quotient a rectangle is either paired with another or is preserved by a half-turn, in which case it gives a bigon.

Split each crossing into two vertices, one on each circle, and put a new matching edge between them. This gives a simple cubic graph \(G_p\) with \(2k\) vertices whose two induced shores are precisely the length-\(k\) cycles. Contracting the matching is a homotopy equivalence of graphs. Each of the facial walks in the sphere arrangement lifts along the circle edges and the matching edges to a walk of length at most eight. Since the facial walks normally generate, \(G_p\) has identity 8-local cover. It is cyclically four-edge-connected. If each cycle has vertices on both sides of a cut then at least four cycle edges cross. If just one cycle is split and the whole other cycle is on one side, at least two cycle edges and one matching edge per vertex on the smaller shore disjoint from that whole cycle cross. A cut of size at most three then isolates a vertex. The cut separating the two whole cycles has size \(k\).

Here is the actual port ordering. Label the crossings along \(A\) by \(i\bmod 2q\) using \(y=1/4,\ x=x_0+i/(2q)\), where \(x_0=(p+1)/(4q)\). For positions \(j\bmod2q\) on \(B\), follow \(qx-py=1/4\) from \((x_0,1/4)\) in direction \((p,q)\), in steps \(1/(2q)\). For even \(j\) the point lies on \(y=1/4\bmod1\). For odd \(j\) negate it to get there. Consequently
\[
 i(j)=
 \begin{cases}
   pj & j\ {\rm even},\\
   -(p+1)-pj & j\ {\rm odd}
 \end{cases}
 \pmod{2q}.
\]
This is bijective, since each of the two parity classes covers its corresponding parity class exactly once. Fix \(R\) and take \(p>2R+2\). A nonzero even offset \(\ell\) with \(|\ell|\le R\) changes \(i\) by \(\pm p\ell\), whose cyclic absolute value exceeds \(R\). For an odd offset, \(i(j+\ell)=-i(j)-(p+1)\pm p\ell\bmod 2q\). Distance at most \(R\) on \(A\) restricts \(2i(j)\) to at most \(2R+1\) residues for each sign and offset. Each such residue has at most two preimages. Summing over offsets shows that only \(O(R^2)\) ports have even one neighbour in the common proximity graph. Each separate proximity graph is connected for \(R\ge1\). The common graph has at least \(k-O(R^2)\) components on this equal-size split.

In particular, requiring common connectivity on *every* balanced bond would exclude genuine graphs counted at the universal cutoff eight. The example tests one specified split; the possibility of choosing an efficient hierarchy for those graphs, or for the whole class, remains open.
