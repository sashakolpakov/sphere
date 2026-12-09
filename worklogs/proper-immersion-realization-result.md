# Proper immersion realization: an exact obstruction and a normalization test

Status: **no superexponential sphere family is constructed here**. The result is a sharp obstruction to one precise combination of the proposed constructions: a leafless tree of digons cannot map its digon basis to individually conjugated **graph fundamental-cycle generators** of the target by the native map. This includes the natural triangle basis of a subdivided cone graph. It does not rule out conjugates of an arbitrary algebraic free basis, more complicated normally generating words, or sources with bridges or leaves.

This note uses the exact graph map and full-group calculation in [fixed-link-dihedral-alignments.md](fixed-link-dihedral-alignments.md), the six-layer realization and marking recovery in [pole-ring-permutation-actions.md](pole-ring-permutation-actions.md), and the actual-port contraction in [native-tight-label-factors.md](../native-tight-label-factors.md#a-forest-contraction-on-the-actual-block-ports) (the section titled “A forest contraction on the actual block ports”). No census or unrestricted presentation substitution is used.

## 1. Native maps have a rigid occurrence budget

Permutations act on the left, with rightmost factors applied first. Put

\[
 h=\tau g^{-1},\qquad k=\tau h\tau^{-1},\qquad
 f(i)=E_iE_{h^{-1}i}^{-1}E_{\tau^{-1}i}.
\]

Assume the incidence graph of \(g,k\) is connected. The target is the incidence graph of \(g,h\); both graphs have rank
\(r=d-c(g)-c(h)+1\). The source vertices and target vertices are bijectively matched as in the cited calculation. The quotient by the normal closure of the image is exactly the full group \(Q\), not merely its abelianization.

Every target edge appears exactly three times in the entire collection of source-edge paths: once in the first position, once negatively in the middle position, and once in the last position. Each of these position assignments is a bijection.

If every cycle of \(g,h\) has length at least two, every displayed path is reduced. Indeed cancellation of its first pair means \(h^{-1}i=i\), and cancellation of its last pair means \(g^{-1}h^{-1}i=h^{-1}i\). At a source \(g\)-vertex the first-edge assignment is the identity on its incident germs. At a source \(k\)-vertex the last-edge assignment is \(i\mapsto\tau^{-1}i\), bijectively onto the incident germs of its matched \(h\)-vertex. Thus the subdivided map is an immersion, including at the original vertices. In particular, the image of an immersed closed source circuit is cyclically reduced, with no shortening even at its closing turn.

This occurrence budget is a constraint on **actual paths before contracting a target tree**. Free reductions in a rose presentation must not be used to discard it.

## 2. Obstruction for a tree of digons

Here a tree of digons means the graph obtained by replacing each edge of a tree by two parallel edges. Its \(r\) digons partition its \(2r\) edges. It has no degree-one vertices, so the preceding immersion assertion applies whenever it is a native source. More generally the same argument applies to any bridgeless cactus source, with its edge-disjoint circuit basis.

**Proposition.** Let \(K\) be a native tree of digons, with \(r>0\). There is no spanning tree \(T\) of the target \(G\) such that, up to permutation and inversion, each digon image represents a conjugate of one of the fundamental-cycle basis elements associated to \(T\).

**Proof.** Orient each digon once and read its image cyclically. Each image has length six and is cyclically reduced. Because the digons partition the source edges, the combined images traverse each target edge exactly three times, counting either orientation.

For a non-tree edge \(e\), the cyclically tightened representative of its fundamental-cycle generator is the simple circuit consisting of \(e\) and the unique tree path between its endpoints. It traverses \(e\) once and traverses no other non-tree edge. Conjugacy of nontrivial elements in a graph identifies their cyclically reduced circuits up to cyclic shift; inversion reverses them. Consequently, if the proposed conjugacy condition held, the combined digon images would traverse each non-tree edge exactly once. This contradicts the three-traversal budget. There are \(r>0\) non-tree edges. QED.

The proof is independent of the target ribbon genus, orientations of the individual digons, and the lengths of based conjugating words. A long based conjugator disappears on cyclic tightening; it cannot contribute the two missing traversals because the digon image is already cyclically reduced. In addition, each proposed target fundamental circuit would have to have length exactly six.

**Application to the cone candidate.** Subdivide every edge of the cone on a loopless graph \(B\) once, to make the target bipartite. Take the spanning tree consisting of all subdivided spokes and one half of each subdivided \(B\)-edge. The non-tree edges give the natural six-edge triangle circuits, one per edge of \(B\). These circuits are indeed a free basis and normally generate. Nevertheless a native tree-of-digons source cannot realize their individually conjugated conjugacy classes. In fact each of the two halves of a \(B\)-edge occurs in only its own triangle, giving the same contradiction separately on both halves.

This is a different obstruction from smoothing adjacent head/tail pairs at the private-spoke root. It does not assume that failed normalization or its rotation pattern. Changing only based tree-edge images and conjugating this same cycle basis cannot repair the occurrence deficit while retaining a bridgeless digon source and an immersion.

### What adding bridges would have to accomplish

Suppose instead that \(K\) is a cactus with \(r\) digons and \(b\) bridge edges, still with no degree-one vertices. If its digon images are conjugates of a graph fundamental-cycle basis, then the images of its bridges must supply exactly two traversals of each non-tree target edge. Hence

\[
                         3b\ge 2r.
\]

For the subdivided cone and its triangle basis, both halves of every \(B\)-edge require two extra traversals, so \(3b\ge4r\). These are necessary resource inequalities, not impossibility results at linear cost. Bridges joining cyclic pieces need not introduce leaves. They are a concrete remaining escape route. Allowing leaves is another escape route, but then the cyclic-length and occurrence argument must be redone after the native cancellations; it cannot be applied unchanged.

## 3. Exact permutation normalization test

Here is a necessary-and-sufficient test for an already supplied candidate three-edge map. It makes explicit the additional data missing from an arbitrary short normally generating graph map.

Let source and target be bipartite graphs, each with \(d\) named edges directed from the first part to the second, with a proposed part-preserving vertex bijection. Suppose, after using the first-position bijection to name source edges, the proposed edge paths are

\[
                       F_i=E_iE_{p(i)}^{-1}E_{q(i)},
\]

where \(p,q\) are permutations of the edge set. Paths are required to have the prescribed endpoints. Define, with no further choices,

\[
 h=p^{-1},\qquad g=pq^{-1},\qquad
 \tau=q^{-1},\qquad k=q^{-1}p^{-1}q.
\]

The map is an exact native map in the current prescribed-circle family if and only if all the following hold:

1. The target first-part incident-edge sets are exactly the cycles of \(pq^{-1}\), and its second-part incident-edge sets are exactly the cycles of \(p^{-1}\).
2. The source first-part incident-edge sets are these same \(g\)-cycles, and its second-part incident-edge sets are exactly the cycles of \(q^{-1}p^{-1}q\). Its vertex bijection on the second part sends a block \(S\) to \(q(S)\).
3. In the prescribed circle \(C\), both recovered permutations obey
   \[
   c(g)+c(Cg)=d+1,\qquad c(k)+c(Ck)=d+1.
   \]
   Require joint transitivity of \(g,k\) as well for the connected case considered here.

If rotations are already part of the candidate data, their orders must equal the recovered cycles, with the inverse convention at the second part where appropriate; merely matching the incident sets is not enough to preserve those specified rotations.

**Proof.** Necessity follows by reading the three positions of the native formula: \(p=h^{-1}\), \(q=\tau^{-1}=g^{-1}h^{-1}\). Solving gives precisely the displayed permutations. Conversely these definitions give

\[
 hg=q^{-1}=\tau,\qquad
 \tau h\tau^{-1}=k,\qquad
 \tau^2=k\tau g.
\]

Conditions 1 and 2 identify exactly the incidence graphs and vertex map. Substitution recovers every proposed path. Condition 3 is precisely the two planar-link tests in the prescribed circle; the third pair map is automatic in this family. Thus this is a native realization, and the established full-group formula applies. QED.

In particular, the negative-middle traversal pairing is not arbitrary local turn data: \(p\) must be a **single cycle on each whole target second-part star**. Likewise \(pq^{-1}\) must be a single cycle on each whole target first-part star. Splitting either star into several permutation cycles changes the graph and the vertex bijection. Even satisfying these local requirements does not replace the common-circle test.

The test is constructive and linear in the supplied permutation and incidence data, including cycle counting. It does not supply \(p,q\), and it does not prove normal generation. It identifies exactly where a proposed normalization must provide additional mathematics.

## 4. The remaining realization problem

The smallest unresolved step for the specific digon/cone strategy is now explicit. Supply a repeatable padding construction, on a subdivided cone carrying recoverable arbitrary bounded-degree \(B\), with:

* a planar cactus source containing digons and enough bridges to meet the occurrence deficit (or a different explicitly described source cycle system);
* three-position bijections \(1,p,q\) satisfying the star-cycle and common-circle tests above;
* a proof that the actual circuit images normally generate the target free group, for example by conjugating its graph basis when the bridges supply the missing traversals;
* a controlled inverse recovering \(B\) from the resulting native table.

Even a repeatable bridge-padding gadget satisfying the first two requirements while preserving the stated conjugacy classes is currently missing. The inequalities above permit linear padding; they do not prove that such padding exists. Alternatively, keeping the original bridgeless digon source requires changing the cyclic conjugacy classes themselves: they must collectively use every target edge three times. Conjugates of an algebraic free basis with more complicated graph representatives are not excluded, but an explicit basis and native realization are both missing.

The actual-port forest contraction in the cited tight-block result does not fill this gap. That theorem starts with supplied native paired ports and proves its forest property using the cycle-label injection of that block. Its first-return rotations preserve those actual ports. It does not realize arbitrary short graph maps, nor does it justify inserting unspecified bridges into the current permutation model. Conversely the obstruction here is only for the stated uncontracted native immersion; it is not a prohibition on all port-contraction constructions.

## 5. Endpoint accounting required of a successful repair

For completeness, the quantitative target can be stated without assuming the missing gadget. Suppose an input family has \(\exp(c m\log m-O(m))\) distinct uncoloured graph types and a proposed native realization uses at most \(d(m)=O(mL(m))\) slots. Suppose it proves \(Q=1\), passes the common-circle tests, and each marked output recovers at most \(\exp(O(d(m)))\) input types. The established six-layer construction has \(6(3d+1)=18d+6\) tetrahedra. Forgetting its finite local markings costs at most another \(\exp(O(d))\). Consequently its endpoint count would satisfy

\[
 \log N\ge c m\log m-O(m)-O(d(m)).
\]

If sizes vary, pigeonholing among the \(O(d(m))\) possible sizes adds only \(O(\log d(m))\) loss. Thus \(L(m)=o(\log m)\) would give unbounded logarithmic count per tetrahedron along a subsequence. The reference circle and finite layer markings handle only the established native-to-uncoloured loss; they do **not** automatically recover \(B\) through a new padding gadget. That inverse is an independent obligation.

No such padding, normal-generation proof for it, or input recovery map has been obtained in this note. The active research goal remains open. The proven diagnostic excludes the unpadded bridgeless-digon realization of the natural cone cycle basis, even with arbitrary individual conjugation, and gives exact native tests and a traversal budget for a proposed repair.
