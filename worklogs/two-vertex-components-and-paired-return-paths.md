**Theorem.** Fix a planar return dictionary on \(d\) slots and consider planar pair maps whose components have at most two \(\Delta\)-vertices. If exactly \(t\) components have four or more cross edges, the number of completions with trivial return group is at most
\[
C^d t!
\]
for an absolute \(C\). In particular, when every two-vertex component has exactly two cross edges, cyclic grouping kills all generators **if and only if** an explicit graph on the third-return cycles is a forest. Every such completion is recoverable with zero named seed pairs, so their count is exponential.

**Proof.** Root each two-vertex component at one end. Its cross edges read \(g\) in one direction and \(g^{-1}\) in the other. The two directions occur equally often because \(u\) is a permutation. Thus a component with exactly two cross edges contributes one occurrence of each sign, even when its vertices carry arbitrarily many loops.

Make a multigraph with one vertex per \(w\)-cycle. For each two-cross-edge component, draw an edge from the cycle containing \(g^{-1}\) to the cycle containing \(g\), allowing loops and parallel edges. First take \(t=0\). The abelianized relator matrix is exactly the oriented incidence matrix of this graph. A graph cycle therefore leaves positive first Betti number. Conversely, in a forest, a leaf relator contains just one surviving letter. It kills that generator, and deleting the leaf gives the same argument inductively. This proves the equivalence for the full group.

Crucially, the decoder does not need the graph or its named edges. Install the true local loops using the planar decoder from the two notes. At a forest leaf, the sole missing arrow of its \(w\)-cycle closes its own installed path, which determines both slot labels. Installing it joins the two \(\Delta\)-vertices, so the other cross edge is now local and can be installed too. Leaf stripping thus gives a valid zero-seed installation order. The iterated decoder counts endpoints without transmitting that order.

For general \(t\), supply one true cross pair in each component with at least four cross edges. Each supplied pair makes every remaining edge of its component local. Algebraically, quotient by those \(t\) generators. A trivial original group still has trivial quotient, whose abelianized matrix is now precisely the incidence matrix for the two-cross-edge components. Their graph must therefore be a forest, and the same decoder finishes. Marking the seed tails and heads costs \(O(d)\) bits, with at most \(t!\) bijections between them. This gives the bound.

Consequently a family of size \(\exp(d f(d))\), with \(f(d)\to\infty\), requires \(t=\Omega(d f(d)/\log d)\) on some endpoints. Arbitrarily many two-cross-edge components cannot supply the missing naming entropy through cyclic coupling. The case with sufficiently many four-or-more-cross-edge components remains open.
## Paired paths with the same two endpoint components
There is an exponential description for a class of simultaneous two-survivor cores in which **both missing bands can be nonlocal in the original dual graph**. The partner paths need not be named, the dual degrees can be unbounded, and a linear number of paths can have the same pair of component labels.

**The class.** Fix the full planar anchor and the chosen planar pair \((u,v)\). Allow an initial installation by the two rules in the closure note. At that point, for each open \(w\)-path \(P\), including singletons, let \(a_P,b_P\) be its start and terminal slots. Record the ordered pair
\[
 (L_P,R_P)=
 \bigl(\operatorname{comp}(O_{b_P}),\,
       \operatorname{comp}(H_{\gamma(a_P)})\bigr)
\]
in the installed ribbon graph. Suppose the remaining paths close in pairs \(P,Q\), and mates have **equal ordered pairs** \((L_P,R_P)=(L_Q,R_Q)\). Then the number of endpoints admitting such a cut is \(\exp(O(d))\), uniformly in the fixed dictionary. With \(r\) arbitrary initial seeds the bound is \(\exp(O(d))r!\).

**Why the partner permutation costs only exponentially.** Mark the prefix edges and their witness roles with a fixed palette. Run the closure-note decoder on those roles alone. Its exhaustion argument recovers the prefix without transmitting its order or the cut time. The decoder now knows every residual path, both of its named ports, and its bucket \((L,R)\).

For a bucket with \(L\ne R\), retain just the two installed connected ribbon components and the true bands of this bucket. Every band joins \(L\) to \(R\). In their final sphere, the connected component \(R\) lies on the complementary side of a single boundary contour of \(L\), and conversely. Thus all participating ports on each side occupy one contour. Their names are already known from the bucket, so even the contours require no selection code. Capping the other holes leaves an annulus. Disjoint spanning arcs match the two cyclic port lists in reverse boundary order, up to a cyclic shift. For \(m\) paths this gives at most \(m\) choices with induced orientations fixed. The selected matching sends \(O_{b_P}\) to \(H_{\gamma(a_Q)}\), recovering \(Q\) by name. Keep the shifts for which this map is a fixed-point-free involution.

For \(L=R\), each true band is local to one contour. Encode a noncrossing matching on each contour’s known bucket ports at exponential cost in their number. Different buckets may be counted independently for an upper bound because their named port sets are disjoint. The total residual cost is \(O(d)\) bits, since the bucket sizes sum to at most \(d\). This extends the original decoder at precisely the point where neither individual band of a distinct-component bucket is eligible and neither missing arrow closes its own path.

**What the full nonabelian relation does.** In the quotient where the prefix edge differences have been killed, write \(A,B\) for the common potentials on \(L,R\). The actual cyclic third-return word for paired paths \(P,Q\) reduces to
\[
 (A^{-1}B)(A^{-1}B)=1.
\]
Indeed the missing arrows are \(b_P\to a_Q\) and \(b_Q\to a_P\), and \(u=\gamma w\) puts both oriented dual bands from \(L\) to \(R\). Thus the annular decoder counts a genuine square relation between two distinct surviving edges. Installing the recovered bands for bookkeeping does **not** justify killing either difference algebraically.

In fact this gives an obstruction for the pure terminal class. With a zero-seed, two-rule prefix, its installed edge differences are consequences of the return relations. Equivalently, one may impose them first, after which every completed prefix return disappears and the remaining relators are exactly the bucket squares above. If any bucket has \(L\ne R\), assign its two component potentials different values in \(C_2\), constant on each installed component. Every square is satisfied and a surviving edge difference is nonidentity. Hence \(Q_\tau\) surjects onto \(C_2\). **A sphere cannot terminate in a nonlocal core consisting entirely of these equal-signature pairs.** The obstruction uses \(C_2\) only after identifying the exact nonabelian relators.

This leaves a specific gap for arbitrary \(U\). Unequal signatures give relations of the form \((A^{-1}B)(C^{-1}D)=1\). The bucket no longer identifies the opposite port set, so the annular shift bound does not pay for choosing that set, and the relation no longer automatically vanishes under arbitrary \(C_2\) assignments. The result counts the equal-signature class and rules out its pure nonlocal terminal form for spheres. It does not bound mixed cores with unrestricted unequal signatures.