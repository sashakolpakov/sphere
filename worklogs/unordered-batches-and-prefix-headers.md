# Unordered batches and self-delimiting structural records

This is a sufficient counting target for the active counterexample search, not a sphere construction. It drops the requirement to retain every insertion's chronological position. The geometric problem is to retain membership in batches while reusing the same targets.

## What can be forgotten

There are q target vertices and m batch vertices. Each batch selects k distinct targets. Give only the two vertex classes different roles; do not name or order vertices within either class. There are

\[
R(q,k)^m,\qquad R(q,k)=\binom qk,
\]

labelled incidence matrices. Every isomorphism orbit under the two independent relabellings has size at most m!q!. Consequently at least

\[
\frac{\binom qk^m}{m!q!}
\tag{1}
\]

different bipartite incidence graphs remain. Repeated rows and unused targets cause no problem for this lower bound. The graph need not be connected; the ambient sphere must be.

Set m=q and k=ceil(log q), with natural logarithms. Stirling's estimate gives

\[
\log\frac{\binom qk^q}{(q!)^2}
=q(\log q)^2-q\log q\log\log q+O(q\log q).
\tag{2}
\]

Thus both complete batch order and all target names can be discarded. Their combined factorial ambiguity is of smaller order than the retained information. The incidence graph has E=qk=Theta(q log q) edges.

Suppose every such graph can be recovered from a triangulated S^3 of at most M(q) tetrahedra using a fixed finite palette on simplex flags. The palette may identify the two kinds of vertices, the selected true edges, and boundedly many structural roles. It must not have q or m colours. With a constant C, an unmarked triangulation of N tetrahedra has at most C^N such markings. Hence

\[
\sum_{N\le M(q)} S_N
\ge \frac{\binom qk^q}{(q!)^2 C^{M(q)}}.
\tag{3}
\]

The marked adjacency relation can equivalently be read from the corresponding subgroup's actual vertex and edge orbits. Supplying insertion histories externally is not allowed.

Any full cost M(q)=o(q(log q)^2) proves the desired counterexample through (2)–(3). For example M(q)=O(q log q log log q) would give unbounded logarithmic count per tetrahedron of order at least log q/log log q. Even M(q)=O(q(log q)^2/log* q) would suffice; here log* is the number of base-two logarithm iterations needed to reach a value at most one, not the sum of iterated logarithms. The entire initial carrier and every reset, complement and record are included in M(q). Unlike the ordered-word criterion with a fixed alphabet followed by arbitrarily long words, this particular m=q choice does not amortize an arbitrarily large unspecified B(q).

The current five-tetrahedron deposit does not realize this graph family: it supplies separate beads with no intrinsic batch membership. A private star, a private edge cycle, or another boundedly marked connected record could supply that membership if its construction and cumulative cost are proved. Giving each batch its own q-target copy costs order q^2 and is insufficient for this parameter choice. Co-facial grouping at the old common pole must also respect its planar vertex link.

### First fix the density

Take \(0<p<1/2\), let \(m=q\), and set \(k=\lfloor pq\rfloor\). As \(q\) tends to infinity at fixed \(p\), the logarithm in (1) is \(q^2 H(p)-O_p(q\log q)\), where \(H(p)=-p\log p-(1-p)\log(1-p)\). Suppose the whole mesh has setup cost \(O_p(q\log q)\) and each batch costs at most \(a(p)k+B(p)\), including its share of all resets and interfaces. The term \(q B(p)\) disappears at order \(q^2\) for each fixed \(p\), however large the finite constant \(B(p)\). The resulting lower rate is at least \(H(p)/(p a(p))-\log C\), with \(C\) the fixed role-mark ambiguity per tetrahedron in (3). Letting \(p\) subsequently decrease, \(H(p)/p=\log(1/p)+1+O(p)\). Thus \(a(p)=o(\log(1/p))\) suffices. This permits density-dependent preparation once per batch; an \(O(q)\) full bank copied per batch contributes \(O(1/p)\) per incidence and does not meet this test.

There is also a pair-only target. Given \(n\) true target vertices, take \(m=n\lceil\log n\rceil\) unordered batches of size two and require the target pairs to be distinct. The recorded data are a simple graph, possibly with isolated vertices. There are at least \(\binom{\binom n2}{m}/n!\) isomorphism classes, with logarithm \((1+o(1))m\log n\). A private bead joined to the two target vertices, with finite marks selecting those spokes, records one complete batch. A construction producing all these graphs with total cost \(o(m\log n)\) therefore suffices. Both target incidences of each bead must persist to the final chart. This version needs neither a multi-bead grouping structure nor an ordering of the batch vertices.

Even m=2n distinct pairs suffice: log[binom(binomial(n,2),2n)/n!]=n log n+O(n). In this version a total o(n log n) sphere mesh would work, but independently naming all n targets with O(log n)-bit tags would spend the desired gain. The unlabelled graph quotient and a fixed finite role palette are sufficient for its inverse. The larger m=n ceil(log n) choice leaves room for O(n log n) independent names if they help the geometry.

Four attachment sites at each target are enough for an explicit factorial source. Take bipartite target classes L_i,R_i, i=1,...,q, and four perfect matchings with transports id, c=(1 ... q), sigma, tau. Matching colours are a fixed palette of four. The first two matchings make the graph connected. An isomorphism preserving the bipartition and matching colours must relabel both fibres in the same way and commute with c, so each isomorphism class contains at most q of the (q!)^2 input pairs (sigma,tau). Hence there are at least (q!)^2/q marked graph types, using 2q targets and 4q pair records. Parallel target pairs are allowed; every target has degree four. Forgetting the four matching colours loses at most 4^(4q), and forgetting the bipartition costs at most two since the graph is connected. The factorial information remains. This is the same elementary permutation-action dictionary as a graph-cover source, now with four physical attachments per target.

This bounded-degree source motivates testing a fixed number of branched-cover sheets, with one matching assigned to each sheet and each target used only once in that sheet. A fixed sheet count keeps the known initializer linear in q. It does not itself prove independent sheet mutations or supply the required shared target attachments. For a branch circle equal to the join factor C_q, the cover is S^1_(2L)*C_q: the two rails in one cut sector have different lifted endpoint vertices. Taking the full lift of a cut sphere may act on every sheet together. A successful construction must establish a genuinely sheet-local ball and its actual caps.

## Prefix codes for the structural information

The user's coding suggestion is useful for variable-size batches and recursive records: their structural boundaries and lengths must be recoverable from the final object. It is not necessary to encode every incidence bit by a separate tetrahedron.

An explicit option for a positive integer n is the Elias omega prefix code. Start with the word 0. While n>1, prepend the ordinary binary expansion of n and replace n by floor(log_2 n). To decode, start with r=1. Read the next bit; 0 terminates and returns r. A 1 begins a block of r+1 bits including that 1; read the other r bits, replace r by the resulting integer, and continue. This gives an unambiguous concatenation of integer headers and establishes the prefix property directly. [Allison et al., On Universal Codes for Integers](https://www.allisons.org/ll/Publications/2021DCC/paper.pdf)

Its length is

\[
L_\omega(n)=1+\sum_{j:n_j>1}(\lfloor\log_2 n_j\rfloor+1),
\quad n_0=n,\quad n_{j+1}=\lfloor\log_2 n_j\rfloor.
\]

Thus it pays the successive logarithmic terms, together with a constant per recursion level. A fixed set of binary and delimiter roles can represent a header by an ordered chain of bounded-size ball pieces, with O(L_omega(n)) tetrahedra if physical tags are needed. Such a chain can be inserted by connected sums with finitely marked sphere pieces at a supplied attachment tetrahedron; this preserves S^3. The tag construction is conditional on an actual attachment port in the proposed batch construction, and does not furnish the missing batch incidence edges. Alternatively a construction may already make k recoverable as a degree, in which case its header can be omitted.

One header per batch for k, and one global header each for q and m, cost

\[
O\left(m L_\omega(k)+L_\omega(q)+L_\omega(m)\right).
\]

For m=q and k=ceil(log q), this is O(q log log q), well below the target in (2). Header bits and their delimiters are therefore compatible with a thin gain, provided the geometric incidences themselves remain cheap. Copying these headers per incidence, or encoding the complete subset ranks as separate bit gadgets, is a different accounting and cannot be silently substituted.

If naming every target and batch independently simplifies the geometry, attaching distinct prefix tags for their indices costs O(q log q) in total when m=q. This is affordable in both regimes above. Such tags can replace a common ordering register only if their actual attachment ports survive the construction. They do not permit a growing colour palette for free, and they do not provide edges from a batch to its selected targets.

There is also no unavoidable depth factor for the arity headers of a recursive tree. For a rooted tree with no unary internal vertices and L leaves, sum_v(k_v-1)=L-1. Since L_omega(k)=O(k-1) for k>=2, encoding each internal arity once costs O(L) bits in total. A preorder parse with a fixed leaf marker recovers the tree. Unary nodes, if used, must be charged separately. This observation pays for a recursive parsing structure, not for arbitrary shared references or for the high-entropy incidence data.

### Matching records with a surviving cyclic order

The five-pole single-write construction supplies an independent cyclic station order. If that order and all completed records survive a repeated construction on 2n real stations, a single perfect matching suffices. There are

\[
 (2n-1)!!=\frac{(2n)!}{2^n n!}
\]

matchings of the indexed circle. Passing to an unrooted, unoriented circle loses at most its dihedral order 4n. Consequently the logarithm of the number of resulting marked circle-and-matching types is at least

\[
 \log\frac{(2n-1)!!}{4n}=n\log n+O(n).
\]

This count uses neither chronological labels on the writes nor independent integer names on the stations. The original cyclic order must be recoverable from the final triangulation, as it is after the one presently verified write.

Suppose an iteration realizes every such type with at most M(n) tetrahedra and a fixed flag palette, including the initial carrier, repairs and any physical parsing tags. With a constant C, forgetting the palette gives

\[
 \log\left(\sum_{N\le M(n)}S_N\right)
 \ge n\log n-O(n)-M(n)\log C.
\]

Hence **M(n)=o(n log n) is sufficient**. Linear cost per arbitrary write is stronger than necessary. If a repair schedule can be represented by a rooted tree with O(n) leaves and no unary internal nodes, its arity headers add only O(n) bits by the preceding prefix-code calculation. They are not to be copied at every descendant. This leaves room for, for example, a fully proved O(n log log n) geometric construction, or any other o(n log n) total. A parsing tree does not itself supply the physical shared repairs: their actual attachment maps, retained records and total number of tetrahedra remain to be established.

Cost is measured in the **final triangulation**. Replacing an old triangulated ball by another filling of the same boundary does not require retaining the discarded interior tetrahedra. To use this observation in the matching construction, one must exhibit bounded-boundary record regions and replacements that preserve the marked arc and the next usable ports. The existence of a boundary homeomorphism by itself does not establish those properties.

## Accumulating a small improvement

An alternative to a single family satisfying (3) is a repeatable increase in the exponential rate. The accounting is explicit. If a family has log count at least hN, an enrichment gives exp(gN) choices, its inverse has multiplicity at most exp(lN), and the final size is at most (1+epsilon)N+o(N), then the certified new rate is at least

\[
h'=\frac{h+g-l}{1+\epsilon}.
\]

The improvement condition is g-l>epsilon*h. A positive increment can be arbitrarily small; to refute an exponential bound the iterated certified rates must nevertheless be unbounded. Prefix parsing can reduce or account for l, and shared infrastructure can reduce epsilon. Neither contribution may be assumed without the corresponding final-object inverse and geometric construction.

No batch realization or rate amplifier meeting these costs has yet been proved. The point of this target is that a complete chronological tether is stronger than the information the lower bound actually needs.
