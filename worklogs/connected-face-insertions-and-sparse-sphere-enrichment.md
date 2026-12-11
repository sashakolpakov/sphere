# Recording a connected set of faces with one root

Let \(q_n\) count one-vertex sphere triangulations with four-edge-connected dual and an ordered tetrahedron. Designate one face \(f_0\) of that tetrahedron by its corner order. Write \(J(T)\) for the graph of physical triangles of \(T\), with two different triangles adjacent when they have a common physical edge. Distances in this graph can cross arbitrarily many tetrahedron sectors in one step.

For each connected set \(F\) of \(k\) faces containing \(f_0\), there is a one-vertex sphere with four-edge-connected dual and \(n+2k-2\) tetrahedra. The inserted tetrahedra form one connected region touching the flagged bank of \(f_0\). Given the output, at most \(C^{k-1}\) inputs \((T,F)\) can give it, where one may take \(C=1728^2\). In particular, with \(a_k(T)\) the number of these face sets,
\[
       q_{n+2k-2}\ \ge\ C^{1-k}\sum_{|T|=n}a_k(T).                    \tag{1}
\]
Every face in a chosen sparse terminal set can thus be registered at a cost governed by the size of a minimum connected set containing it. The tetrahedron count and the inverse bound are both independent of the degrees of the physical edges used. By [dual promotion](promoting-duals-by-vertex-preserving-pachner-moves.md), unbounded block growth settles the unrestricted lower bound.

## The construction and inverse

For \(k=1\) use the original flagged table. Otherwise, in the bipartite incidence graph on the faces of \(F\) and their physical edges choose a tree rooted at \(f_0\) spanning those faces. Delete unused edge leaves. In case of parallel incidences retain a specified parameter side at each incidence used. All choices can be made from the original flag.

Process its edge nodes in parent-before-child order. Each node is a different original physical edge \(e\), with a parent face \(p\) and one or more child faces. Use a parameter bank in the original tetrahedra at \(p\), on the specified side representing \(e\), as the entrance. Every original tetrahedron and each of its parameter facets survives the construction. Until this edge node is processed, no previous lune has split \(e\). A lune on another edge can insert sectors into its link but preserves the physical edge at the specified old parameter bank. Each child face is still a pairing of its two original banks. Thus the entrance and all children are sites of one current edge on distinct physical triangles.

Starting at the entrance, put the children in cyclic order on this edge. Apply the [ordered native lune construction](reversing-ordered-lune-insertions-with-one-flag.md) to that list. The first lune opens the entrance and the first child. The next entrance is the new bank facing the original forward bank of that child. The remaining children lie on the same daughter as that entrance. Repetition opens each child once, including on folded faces when a side occurs several times. Each new tree edge node can start from either fixed original bank of its parent, including a parent already used for another branch. In the initial step both faces are old. In every subsequent step one opened pairing touches a previously inserted tetrahedron and the fresh child is an untouched old face. Each lune preserves the sphere, its single vertex, and four-edge connectivity since the two current physical faces opened are distinct. There is one lune for each of the \(k-1\) nonroot faces.

The two new tetrahedra of any lune are joined. Opening an adjacency that was internal to the inserted region replaces that adjacency by a path through the new pair. Opening a bank next to the region attaches the new pair to it. Hence all added tetrahedra are connected. The flagged old bank of \(f_0\) always abuts the region. An original bank abuts the region exactly when its restored physical face belongs to \(F\).

For the inverse, start across the flagged bank and describe the added region using a breadth-first search. At each of its \(2k-2\) tetrahedra specify which of its four facets lead to as-yet undiscovered members. Rooted table labels determine a scan order. This takes at most 16 symbols per tetrahedron. Also record the pairing of its four facets into two routes and an affine triangle identification along each route, at most \(3\cdot6^2=108\) symbols. At each lune choose one internal adjacency for each opened face and route its two old banks through that adjacency with their original affine composite. Keeping previously installed route labels gives the [simultaneous old-table inverse](promoting-duals-by-vertex-preserving-pachner-moves.md). Tracing from outside recovers all old pairings and the flag. The old banks next to the deleted region identify precisely \(F\). This gives (1). The [Regina check](verify_connected_face_insertions.py) rebuilds the original affine map at every bank after a random relabelling of the output.

## Connecting independently chosen terminals

Let \(Z_{j,K}(T)\) count the \(j\)-subsets of the \(2n-1\) nonroot faces which, together with \(f_0\), lie in a connected set of at most \(K\) faces. Choose a minimum such set, breaking ties by the flag. Once it has been recovered, its nonroot terminal subset has at most \(\binom{k-1}{j}\) possibilities. For every \(K\ge j+1\),
\[
  \sum_{|T|=n}Z_{j,K}(T)
    \le \sum_{k=j+1}^K \binom{k-1}{j} C^{k-1}q_{n+2k-2}.                    \tag{2}
\]
This is a constructive lower bound on the possible sphere outputs from any input stock with cheaply connected terminals.

Suppose the block rate \(\Lambda=\lim q_n^{1/n}\) is finite. The [ordered sphere words](closing-a-chain-of-sphere-blocks-by-one-lune.md#ordered-block-words-and-the-critical-series) give \(q_n\le\Lambda^{n+9}\) for \(n\ge2\). Take \(T\) uniformly at size \(n\), then choose \(j\) different nonroot faces uniformly. Set \(\Delta_n=n\log\Lambda-\log q_n=o(n)\) at occupied sizes. By (2), the probability that the minimum connected size is at most \(K\) is bounded by
\[
   \frac{K\Lambda^9 e^{\Delta_n}(2C\Lambda^2)^{K-1}}{\binom{2n-1}{j}}.       \tag{3}
\]
In particular choose any fixed small \(\eta>0\) and \(j=\lfloor\eta n\rfloor\). For every \(\gamma\in(0,1)\), taking \(K\le (1-\gamma)j\log(1/\eta)/\log(2C\Lambda^2)\) makes this probability exponentially small in \(n\). It would therefore suffice for the superexponential lower bound to exhibit, for arbitrarily small fixed \(\eta\), events of probability \(\exp(-o(n))\) along unbounded sizes in which the minimum connected size is at most \(\epsilon(\eta)j\log(1/\eta)\) with \(\epsilon(\eta)\to0\). This eliminates the per-terminal positional loss even when the supporting physical edges branch or have folded triangles. The required terminal-distance estimate for the sphere stock remains open.

## A connected set exposing many free choices

Here the connected support can be anywhere in the triangulation. Suppose it has \(h\) faces and meets \(m\) distinct *other* faces by physical edges. Select one such support canonically from the flag, and a distinguished bank in it. For every \(j\)-subset of its exterior neighbours, their union with the support is connected. Apply the construction to this union while retaining the original flag. One additional mark specifying an old bank in the output locates the start of the reconstruction, at most \(4(n+2h+2j)\) choices. The restored input flag identifies the original canonical support, hence the selected neighbours. For \(b_n(h,m)\) counting hosts with such a support and at least \(m\) neighbours, this gives
\[
 b_n(h,m)\binom mj
 \le 4(n+2h+2j) C^{h+j-1} q_{n+2h+2j-2},\qquad 0\le j\le m.
\]
At finite rate sum these inequalities with weights \(x^j\), \(x=(C\Lambda^2)^{-1}\), obtaining
\[
 b_n(h,m)\le \operatorname{poly}(n)\,\Lambda^n\,
               (C\Lambda^2)^h(1+x)^{-m}.                               \tag{4}
\]
The polynomial can depend on \(\Lambda\). Thus a superexponential lower bound also follows if, for arbitrarily large fixed \(D\), some full-rate substock has connected sets exposing \(m\ge\delta_D n\) other faces with \(h\le m/D\), for some fixed \(\delta_D>0\) at each \(D\). Indeed a finite \(\Lambda\) gives a strict exponential loss for all \(D>\log(C\Lambda^2)/\log(1+x)\). Summing over the polynomially many possible \(h,m\) does not change that loss. The fraction \(\delta_D\) can tend to zero arbitrarily quickly. Formula (4) only charges for the faces joining the exposed sites, regardless of where that support is hidden in the original sphere.
