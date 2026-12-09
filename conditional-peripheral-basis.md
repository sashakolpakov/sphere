# The peripheral basis event after partial face exposure

In the common-\(C_3\) amalgam law, exposing \(s\) disjoint self-face pairs in \(s\) tetrahedra can increase the probability of observing the full return basis by \(N^s\), up to exponential factors relative to the uniform wreath benchmark. The rest of the face matching, every cyclic shift and all fibre transports are still random. Exposing transports as well gives a different result: over \(\mathbb F_2\), once slightly more than \((751/570)\log_2 N\) independent graph-cycle voltages have been exposed, with high probability **every** completion misses the basis event. These estimates leave the marginal \(C^N N^{181N/570}\) homology count unchanged. [Positive event](positive-homology-count.md) · [Unconditional count](joint-four-slot-meridian-packing.md#combination-with-larger-bounded-pivot-blocks)

## Fixing part of the projected matching

Put \(n=12N\), \(r=N+1\), \(A=\mathbb F_\ell^r\) for a prime \(\ell\), and \(q=\ell^r\). Fix the projected regular \(A_4\) embedding on \(N\) labelled oriented tetrahedra and take the uniform transitive completion and unrestricted uniform wreath lift. Let \(\mathcal E\) be the event that each named standard basis vector of \(A\) occurs as a peripheral return. The \(4N\) face orbits are the orbits of the shared \(C_3\). The inverting involution of the free \(S_3\) action pairs them in a perfect matching: a preserved three-element orbit would have a fixed flag. On each pair there are three possible inverting maps, given by cyclic shifts. Thus before requiring connectedness the matching is uniform, with independent uniform shifts. Connectedness means that the dual multigraph on the \(N\) tetrahedra is connected. [Common-factor centralizer orbit](wreath-peripheral-character.md#the-finite-amalgam-trace-and-its-normalization)

Let \(F\) be a specified partial matching, recording only face pairs. Include all \(N\) tetrahedra in its dual graph, even isolated ones. Let \(k\) be the number of exposed pairs, \(c\) the number of components, \(t=k-N+c\) its cycle rank, and \(p=2N-k\) the number of pairs still to be chosen. Assume \(F\) admits a connected completion. Let \(U_\ell(F)\) count the unlabelled oriented field-homology-sphere tables admitting a copy of \(F\), once per table. Equivalence permits relabelling tetrahedra and changing the oriented local charts by \(A_4\). Write \(K_F\) for the stabilizer of \(F\) in \(A_4\wr S_N\). Then
\[
 \Pr(\mathcal E\mid F)=q^{-r} U_\ell(F)\,\frac{r!\,|K_F|}{(2p-1)!!}\exp(O(N)). \tag{1}
\]
The multiplicative error lies between \(e^{-CN}\) and \(e^{CN}\) for an absolute constant. The probability is zero when \(U_\ell(F)=0\). Set \((-1)!!=1\). In (1) every shift and every voltage remains fresh.

At a fixed connected full table the based holonomy is a uniform linear map from the rank-\(r\) cycle space of its dual graph to \(A\). If \(\mathcal E\) occurs, the meridian columns span, equivalently the first homology of the vertex-truncated manifold vanishes over \(\mathbb F_\ell\). Duality gives spherical vertex links. Conversely, if the columns span, choose \(r\) independent meridians, one end of each edge, and a bijection to the basis. These choices specify an isomorphism and give at least \(r!\) distinct maps. There are at most \(2^r r!\,9^r\) possible successful maps by the maximal-minor bound. The fixed-table event probability is therefore between \(q^{-r}r!\) and \(q^{-r}r!18^r\) on the field-homology-sphere class and zero elsewhere. This also holds in characteristic two. [Minor and transport identities](positive-homology-count.md#counting-basis-vectors-among-peripheral-returns)

Write \(M(T)\) for the matching of \(T\) with its cyclic shifts forgotten. The number of labelled copies of \(T\) containing \(F\) is exactly
\[
 \frac{|K_F|}{|\operatorname{Aut}(T)|}
 \#\{F'\subseteq M(T):F'\in(A_4\wr S_N)\cdot F\}.
\]
Indeed the group elements taking a particular \(F'\) to \(F\) form a stabilizer coset. Dividing by the table automorphism group counts labelled copies. For a counted table the last factor lies between \(1\) and \(2^{2N}\), and \(|\operatorname{Aut}(T)|\le12N\), since a connected flag action has no nontrivial equivariant automorphism fixing a flag.

The unconditioned number of labelled completions of \(F\) is \((2p-1)!!\,3^{2N}\). Its fraction with connected dual graph is at least \(e^{-CN}\), uniformly. For \(c=1\) connectedness is automatic. Otherwise each partial component has at least two unused face occurrences, since their number is even and a closed component cannot connect to the others. Designate two such occurrences per component and require their matching to form a cycle through all components. Its probability is
\[
 \frac{2^{c-1}(c-1)!(2p-2c-1)!!}{(2p-1)!!}\ge\frac{(c-1)!}{(2p)^c}\ge e^{-CN}.
\]
This includes the two-component cycle of parallel edges. The last inequality uses \(p\le2N\) and \(c\log(2N/c)=O(N)\). These estimates prove (1).

## The cost of an exposed cycle

Let \(\mu_V\) denote the multiplicities of the connected partial component types, with their face incidences taken up to the same oriented charts. Put \(D_F=\log(c!/\prod_V\mu_V!)\). Each connected component on \(v\) tetrahedra has at most \(v\,12^v\) automorphisms: choose an image for a starting tetrahedron and propagate local chart choices along a spanning tree. Thus \(|K_F|=\exp(O(N))\prod_V\mu_V!\). Uniformly for \(0\le j\le2N+1\), both \(\log j!\) and \(\log(2j-1)!!\) equal \(j\log N+O(N)\). Substitution into (1) gives
\[
   \Pr(\mathcal E\mid F)
   =q^{-r}\,N^t\,e^{-D_F}\,U_\ell(F)\,\exp(O(N)). \tag{2}
\]
An extra polynomial \(N\) is absorbed in the exponential factors. For components of size at most \(S\) one has \(D_F=O_S(N)\) by the finite list of types. For arbitrary forests \(D_F=O(N)\) as well: the number of ordered lists of decorated unrooted trees of total size \(N\) is exponential, by rooted plane tree encodings, bounded face decorations and a composition of \(N\). In particular a uniform conditional upper bound \(q^{-r}e^{O(N)}\) over forest exposures is equivalent to the exponential count of field homology spheres. Even if one tests only spanning trees, every target admits one and there are at most exponentially many types.

For a sharp obstruction, the join of the one-edge circle with an \(N\)-edge circle triangulates \(S^3\). Its dual graph has a loop at every tetrahedron, with the other two incident face occurrences forming a cycle through all \(N\) tetrahedra. Fix any \(s\) specified tetrahedra and expose just one specified self-face pair in each. The join can be labelled to extend this matching since \(A_4\) is transitive on unordered face pairs. All \(N\) components of \(F\) are singletons and \(t=s\). Thus
\[
       \Pr(\mathcal E\mid F)\ \ge\ q^{-r}N^s e^{-CN}.
\]
If \(s\gg N/\log N\), the ratio to the uniform wreath reference probability exceeds every fixed exponential factor, while only \(s\) of the \(2N\) face pairs have been exposed. For \(s=N\), every connected completion has the cycle with a loop at every vertex. Its unlabelled face incidences and shifts have at most \(C^N\) choices, so the conditional probability is \(q^{-r}N^N e^{O(N)}\). The exposing condition itself has probability \(N^{-N}e^{O(N)}\) under the connected law by the pairing and connectedness counts. Thus this one sector contributes \(q^{-r}e^{O(N)}\) to the joint event, on the scale of the proposed global majorant. This conditional estimate uses the actual matching orbit, with no bound on the norm of the peripheral density. [Join sphere](wreath-peripheral-character.md#a-sphere-with-highly-atypical-peripheral-cycle-type) · [Uniform reference event](positive-homology-count.md#probability-of-observing-the-whole-basis)

## If the cycle voltages are also revealed

Trivialize the wreath lift over each regular tetrahedron orbit. With these gauges a matched face pair carries one independent uniform transport in \(A\): inversion of the shared three-cycle makes it constant on the three flags of its face, and the involution determines the reverse transport. Equivalently the graph connection has independent uniform labels on oriented edges, with reversal negating the label. Its based holonomy is uniform on linear maps from the cycle space. Hence the exposed cycle map \(\xi:Z_1(F;\mathbb F_\ell)\to A\) is uniform on \(q^t\) possibilities, independent of connectedness of the completed matching. The cycle map is invariant under changing the vertex gauges.

For a fixed connected projected table \(T\supset F\), the fixed-\(\xi\) expectation of \(Y=\prod_i c_{e_i}\) has the exact expression
\[
 \mathbb E[Y\mid T,\xi]=q^{t-r}\!
 \sum_{S,\pi,\epsilon}
   \mathbf1\{L_{S,\pi,\epsilon}|_{Z_1(F)}=\xi\}.
\]
Here \(S\) ranges over nonsingular \(r\)-edge minors, \(\pi\) over bijections to the basis, and \(\epsilon\) over choices of a peripheral end of each edge. The isomorphism \(L_{S,\pi,\epsilon}\) sends the indicated end returns to the indicated vectors. Distinct choices count with multiplicity as in the original positive statistic. All maps extending \(\xi\) are equally likely since \(Z_1(F)\) is a subspace of the full cycle space.

There is a uniform estimate even when the remaining matching, shifts and transports may be chosen after seeing \(\xi\). The number of distinct \(\xi\) for which **some** connected completion achieves \(\mathcal E\) is at most
\[
                         e^{CN}\,t!\,r!\,N^{181N/570}.
\]
To see this, choose an unlabelled field-homology-sphere table \(T\) and a submatching \(F'\) inside it of the required type. There are at most \(C^N N^{181N/570}\) choices for \(T\) and \(4^N\) choices of \(F'\). For each \(T\) the successful holonomies number at most \(18^r r!\). Pull back their restrictions by the isomorphisms \(F\to F'\). These differ by \(K_F\), whose image on \(Z_1(F)\) has order at most \(C^N t!\). Indeed the forest components have zero cycle space, at most \(t\) components have positive rank, and all within-component automorphism choices cost only an exponential factor by the preceding connected-graph bound. This proves the estimate for unbounded components as well.

For example, over \(\mathbb F_2\), for every fixed \(\varepsilon>0\) and every \(F\) with \(t\ge(751/570+\varepsilon)\log_2 N\), a uniformly assigned \(\xi\) has probability at most \(N^{-(\varepsilon-o(1))N}\) of permitting any successful completion. Restrict \(F\) first to a spanning forest plus exactly \(\lceil(751/570+\varepsilon)\log_2N\rceil\) of its other edges. The restriction remains uniform, and success on \(F\) requires success on this smaller matching. The constant \(751/570=1+181/570\) includes the factorial \(r!\) and the unconditional exponent. The earlier \(8/25\) input gave \(33/25\). Divide the preceding count by \(2^{rt}\) at this smaller rank and use Stirling's formula. This gives a probability of nonextendibility. No efficient decision procedure for extendibility is established here. The marginal upper bound still depends on the weight of completions on the surviving voltage assignments.
