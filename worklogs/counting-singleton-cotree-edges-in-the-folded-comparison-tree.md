# Counting singleton cotree edges in the folded comparison tree

Use the [folded mother-group presentation](free-words-on-a-folded-mother-group-comparison-tree.md) on \(h\) sites. Let \(D_+\) retain every vertex of the folded bipartite graph \(D\) and just the edges given by nonsingleton \(C\)-cycles. Put
\[
            b_2=|E(D_+)|-|V(D)|+c_0(D_+),
\]
counting isolated vertices as components in \(c_0\). The number of successful registrations with this value of \(b_2\), summed even over all input comparison trees with a numerical clock origin, is at most \(\exp(O(h))\,b_2!\). Thus the singleton cotree alone is exponentially bounded regardless of its rank. Unbounded logarithmic rate requires \(b_2\log(2+b_2)/h\) unbounded.

For a success the folded theorem forces both marginal permutation maps to be componentwise planar. Indeed \(P=CS^{-1}\) and \(PT=CU^{-1}\); their defect formulas are exactly the Euler formulas for the pairs \((S^{-1},C)\) and \((U^{-1},C)\), which have the indicated joint orbits. Record their component maps on separate left and right copies of the sites. Each \(C\)-cycle occurs as a vertex on each shore. A registration pairs corresponding \(C\)-vertices by cyclic bijections of their incident darts.

Extend a maximal forest of \(D_+\) to a spanning tree of \(D\). The maps and the identifications on this tree have an exponential code without numbered sheets. Root each connected planar component. A spanning tree of its bipartite incidence map gives an ordered tree and an ordered list of the other edge ends on its boundary; pair these ends noncrossingly. This costs exponentially in the component size, including colours and multiple edges. Record the component tree as a rooted ordered tree, the component sizes, the subset of \(C\)-vertices joined along tree edges in each component, and, in each nonroot component, its parent vertex from this subset. Order children by the occurrence of the other selected vertices in the decoded component. The product of the choices of root corners and parent vertices is exponential in total size. Each tree join at a vertex of degree \(l\) requires just one of \(l\) cyclic offsets, since the two copies carry the same \(C\)-rotation. The product of these degrees is exponential as well. The total size of both shores is \(2h\).

Exactly \(b_2\) nonsingleton vertices on each shore still need to be paired. Pair them in at most \(b_2!\) ways and record cyclic offsets at cost at most \(2^{O(h)}\). All remaining ports are singletons.

Let \(L,R\) be the two full dart copies. Let \(M_0\) exchange already paired darts by the recorded bijections, fixing every exposed dart, and let \(p\) be the unknown matching on the exposed darts. Put \(\Sigma=S^{-1}C\) on \(L\) and \(\Sigma=U^{-1}\) on \(R\). If \(f:L\to R\) denotes the completed registration, \(\Sigma M_0p\) alternates shores, and its square on \(L\) is
\[
                  S^{-1}C f^{-1}U^{-1}f.
\]
This is the last word's permutation \(B\) in left coordinates. Each complete alternating cycle yields exactly one \(B\)-cycle on \(L\). The left-to-right crossing at \(k\) reads \(z_{[k]}\); the next right-to-left crossing reads \(z_{[f^{-1}U^{-1}fk]}^{-1}\). These are precisely the two occurrences in the folded presentation. Set all nonsingleton cotree letters to one: this is a quotient of the native group, so a success requires its abelianization to vanish.

Let \(H\) be the first return of the known \(\Sigma M_0\) to the exposed darts. After the last matches are installed the first return is \(Hp\). Each remaining generator occurs once in each sign, at the two ports of its singleton pair. Consequently its binary incidence column has its two ends at the two \(Hp\)-cycles containing those ports. A graph cycle gives a nonzero character. Thus this graph is a forest. Undoing the pairs in any order merges two current cycles at every step: the endpoints of a forest edge lie in distinct components of the subforest already undone. In reverse the pairs therefore split cycles at every insertion and form a noncrossing matching within each fixed \(H\)-cycle. This costs at most \(3^{2h}\) by the [word code for noncrossing partial matches](the-flow-quotient-of-permutation-square-root-registrations.md). With no exposed darts there is a single completion.

The full registration reconstructs the three permutations \(S,U,C\) up to simultaneous renaming. The full cycle \(SU^{-1}\) fixes the numerical order upon giving one origin, costing at most \(h\). This proves the claimed count.
