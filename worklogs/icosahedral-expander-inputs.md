# Factorially many expanding inputs for the embedded amalgam

The cubic inputs to the [ambient extension problem](icosahedral-amalgam-completions.md) may be required to expand uniformly without losing their factorial count. This is an elementary random-regular-graph argument, not a sphere-extension theorem. Root supplied the proof and literature independently checked it.

For large b there are at least (1-o(1))b!/(2·6^(2b)) unlabelled cubic bipartite multigraphs, with b vertices per part, such that every set S with 0<|S|≤b has at least |S|/800 boundary edges. Multiplicities count.

## Counting the expanding graphs

Choose three independent uniform perfect matchings between labelled b-element parts. Set δ=1/100. For subsets A of one part of size a≤b/2, put t=floor((1+δ)a). The union bound for some such A having all neighbours in some t-element set is
\[
 \binom ba\binom bt
 \left(\frac{\binom ta}{\binom ba}\right)^3
 =\frac{\binom bt\binom ta^3}{\binom ba^2}.
\]
Writing d=t-a≤δa, use
\[
 \frac{\binom bt}{\binom ba}\le(b/a)^d,
 \quad \binom ba\ge(b/a)^a,
 \quad \binom ta\le[e(1+\delta)/\delta]^{\delta a}.
\]
The last inequality is immediate for d=0; otherwise use binom(t,d)≤(et/d)^d and monotonicity of x log(e(1+δ)a/x) for x≤δa. The probability is at most
\[
 [C_\delta(a/b)^{1-\delta}]^a,
 \qquad C_\delta=[e(1+\delta)/\delta]^{3\delta}<1.19.
\]
For a≤sqrt(b), the sum is O(b^(-.495)); for sqrt(b)<a≤b/2 the bases are less than .6, so the remaining sum also tends to zero. Applying this on both parts proves that, with probability 1-o(1), every nonempty subset of either part of size at most b/2 has more than (1+δ) times as many neighbours.

For the edge bound write S=A⊔B, a=|A|≥c=|B|, k=a+c≤b, and Δ=a-c; exchange parts if needed. Regularity gives at least 3Δ cut edges. If Δ≥δk/4, this suffices. Otherwise, when a≤b/2, at least (1+δ)a-c≥δa neighbours of A lie outside B. When a>b/2, expand its complement: at least
\[
 \delta(b-a)-\Delta\ge\delta c-\Delta
 >\delta k(1/4-\delta/8)\ge\delta k/8
\]
neighbours lie in B and give cut edges. Thus the edge expansion constant is at least δ/8=1/800. In particular these graphs are connected.

There are (b!)³ triples of matchings. Forgetting vertex labels, allowing interchange of the two parts and forgetting local edge colours has fibres at most 2(b!)²6^(2b). This generous bound permits parallel edges and proves the claimed factorial count of graph types.

## The actual subgroup actions

Choose a cyclic order at each vertex. On the 3b edges let u rotate the triples at vertices of one part and v rotate those at vertices of the other part. These give transitive actions of P=C3*C3, with both generators products of 3-cycles. Their stabilizers are torsion-free index-3b subgroups. Distinct underlying graph types give distinct conjugacy classes, irrespective of the cyclic orders chosen.

The cubic graph is the quotient of the Bass–Serre tree. The four-regular Schreier graph for u,u^-1,v,v^-1 is its line graph, with multiplicities. For unsigned vertex-edge incidence matrix B, the adjacency matrices satisfy
\[
 A_{\rm cubic}=BB^{\mathsf T}-3I,
 \qquad A_{\rm Schreier}=B^{\mathsf T}B-2I.
\]
It follows that their normalized Laplacian gaps satisfy λ_Schreier=(3/4)λ_cubic. The normalized Cheeger inequality gives, for example, λ_cubic≥1/(18·800²) and λ_Schreier≥1/(24·800²). The constants are only witnesses of uniform expansion.

Pulling back through E=A4*_{C2}A4→P gives the input subgroups K of the compact lattice construction. Their full torsion quotients remain F_(b+1). Thus factorial entropy and expansion coexist in the exact subgroup coordinates. Extending these actions to ambient subgroups with a sufficiently small finite manifold group is still unproved.
