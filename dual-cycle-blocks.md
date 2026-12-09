# A dual cycle-rank estimate for repeated triples of primal edges

Start with the original simple dual circuits around primal edges, the elementary fragments selected from nonsimple primal edge walks, and the baseline weights \(w_f\) of [the fragment estimate](fragment-upper-bound.md). Fix a constant \(D\). For each triple \(P\) of distinct original circuits whose common dual edges form a nonempty matching \(M_P\) with \(2|M_P|\le D\), take the subgraph \(B_P\) induced on the endpoints of that matching. Triples containing a circuit of length one are excluded; a loop turn belongs to just one original.

Enlarge the witness family by all simple cycles in all these \(B_P\), writing \(q_f^*\) for the new last-face union probability. Costs of encoding the old witness paths sum to at most \(6N\); for the marks using the new witnesses, each path has length at most \(D\) and there are at most \(2N\) marks. The exponential path encoding therefore still applies for fixed \(D\).

For any fixed order on the paired faces, the number of edges of a subgraph \(B\) that are last on some cycle inside \(B\) is exactly \(\rho(B)=|E(B)|-|V(B)|+c(B)\), where \(c(B)\) counts its connected components. Scanning in the order, the edges that join previously separate components form a spanning forest. Every other edge completes a simple cycle. In particular \(\sum_{f\in E(B_P)}q_f^*\ge\rho(B_P)\).

At a tetrahedron incident to a matched halfedge, that halfedge determines the triple: the three original circuits must use its three different turns. Thus a tetrahedron belongs to at most four indexed subgraphs, and each dual edge lies in at most four of their edge sets, even when distinct triples induce the same subgraph. Since \(q_f^*\ge w_f\), summing over subgraphs with positive surplus gives

\[
\sum_f(q_f^*-w_f)\ge\frac14\sum_P\left(\rho(B_P)-\sum_{f\in E(B_P)}w_f\right)_+ .
\]

There is a lower bound for each summand before taking its positive part. Put \(t=|M_P|\) and \(b=|\partial B_P|\), counting the dual edges from its vertex set to the outside. Its \(2t\) tetrahedra contain \(4t-b/2\) internal dual edges. At each of them the three original circuits each visit once, using the matched halfedge three times in all and each other halfedge once. Hence the three originals use \(6t-b/2\) incidences of internal dual edges, and every outgoing edge is used once. There are at most \(3(4t-b/2)-(6t-b/2)=6t-b\) remaining incidences. No internal dual edge is a loop, since it is used by one of the three simple circuits already containing an edge of \(M_P\). Every other object on these internal edges therefore has length at least two, and contributes at most \(1/4\) per incidence to \(w_f\). The three specified originals together contribute at most \(3/2\). As \(\rho(B_P)\ge2t-b/2+1\), subtraction yields

\[
\rho(B_P)-\sum_{f\in E(B_P)}w_f\ge (t-1)/2-b/4 .
\]

For instance, three originals of lengths \(6,6,7\) with three common matching edges have only one outside tetrahedron visit across the three circuits. Thus \(b\le2\), yielding at least \(1/2\) per such subgraph and \(1/8\) after the fourfold multiplicity loss. Each such subgraph corresponds to three common faces. This gives a surplus of at least \(1/24\) per such face, when summing over all triples of this type. This local estimate uses the original baseline; a universal improvement beyond [the \(99/200\) coefficient](fragment-overlap.md) would require estimates for the remaining face types.
