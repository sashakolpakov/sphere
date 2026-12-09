# Root closure of the corner subgroup

Work with the corner presentation of a closed orientable integral homology three-sphere, using a primal forest. After erasing the specified original involutions, write

    R = F_x / <<L>>,

where L is the ordinary image subgroup represented by the labelled target graph. A full primal spanning tree makes that graph connected. The quotient R is trivial exactly for a sphere. All statements below concern this native quotient or presentations isomorphic to it, not arbitrary further quotients and not the group obtained by marking nontrivial primal cycles. [Presentation](facial-words-in-corner-alignments.md) · [Forest normalization](primal-forest-extension-and-free-factors.md)

There are exact graph reductions beyond ordinary Stallings folds:

* Adjoining any u with u^k in L and gcd(k,30)=1 preserves the ambient normal closure.
* If R has no nontrivial homomorphism to A_5, adjoining such a root is valid for every positive k.
* Repeated root adjunctions can be performed by identifying vertices and folding the finite Stallings graph. No new graph edges are needed.

These are reductions of the sphere indicator. They do not yet give a linear-bit inverse for the original triangulation.

## A finite-group test that permits all roots

The native group R is a free product of torsion-free infinite prime groups and factors isomorphic to the binary icosahedral group 2I or to A_5. The original integral-homology-sphere group has only 2I as a possible nontrivial finite prime factor; deleting original involutions replaces some such factors by A_5. Finite-order elements in a free product are conjugate into its factors. Thus every torsion element of R has order with prime divisors among 2,3,5. [Prime and involution argument](involution-quotients-of-homology-spheres.md) · [Spherical classification, Aschenbrenner–Friedl–Wilton, §1.5](https://arxiv.org/pdf/1205.0202#page=13)

More strongly,

    Hom(R,A_5) = {1}  implies  R is torsion-free.

Indeed every finite factor has an epimorphism onto A_5, and retracting the free product to that factor gives a nontrivial homomorphism. An infinite prime factor may also map to A_5; the converse is not asserted. Every sphere passes this test, while any nontrivial homomorphism already rejects the sphere.

This test also has a finite-cover formulation. The group R is perfect, being a quotient of the original integral-homology-sphere group. A nontrivial homomorphism from it to S_5 has perfect image, necessarily A_5: the proper subgroups of A_5 are solvable. Hence the test is equivalent to the absence of a connected degree-five rose cover on which the map of L lifts at every sheet, or equivalently to the absence of an index-five subgroup of R. Covers of degrees two, three or four are already excluded by perfectness. [The all-sheet lifting dictionary](facial-words-in-corner-alignments.md#subgroups-and-finite-covers)

There is an elementary exhaustive test using 60^x assignments to the generators, evaluating the facial words of combined length O(N). Its cost is O((N+x)60^x) finite-group operations. When the known cyclic-block decomposition R=*R_C is supplied, test each factor separately: the cost is O((N+x)60^{a_max}), where a_max is its largest number of generators. This is polynomial for a_max=O(log N). No polynomial bound in unrestricted x is claimed. [The factors and their linear-length presentations](registrations-in-the-corner-target.md#recognition-with-bounded-maximum-cluster-size)

Now let u^k belong to L. Its image in R has k-th power one. If gcd(k,30)=1 it is trivial by the torsion restriction; if the finite-group test passed, it is trivial for every k. Therefore u already lies in <<L>>, and

    << L, u >> = << L >>.

Every such step preserves R itself, so the same justification remains available at every later step. On the branch that passed the A_5 test, even successive square-root adjunctions are exact. This does not authorize the earlier invalid sequence 2I -> A_5 -> 1: its starting group fails the test.

The same argument extends the [raw monomial pivot](power-pivots-in-corner-presentations.md): on this branch any nonzero monomial exponent gives an exact anchored deletion, without a coprimality condition or cancellation-distance charge.

## Root adjunction is a quotient of the finite graph

Use the pointed folded core graph G of L, retaining a base stem if necessary. Suppose u is not in L but u^k is in L. Write u=tvt^{-1} freely reduced, with v cyclically reduced. Reading t from the base reaches p. The path labelled v^k returns to p, since otherwise the final t^{-1} could not end at the base in a deterministic inverse graph.

Reading v repeatedly therefore permutes a cycle of states containing p. Let its length be d. Then d divides k and d>1; otherwise u would already belong to L. Put q=p.v. Identify p and q, fold and trim. The resulting pointed graph represents exactly <L,u>: identifying two vertices adjoins the loop obtained from a path to the first, a path from the first to the second, and the inverse of the first path, here labelled tvt^{-1}. Equivalently, first add an identity-labelled edge p--q and collapse it.

This identification strictly decreases the number of vertices. Folding and trimming add no edges. Starting from an n-vertex, e-edge graph, at most n-1 strict root adjunctions are possible, and all intermediate graphs have at most e edges. The group-theoretic argument above, not the mere fact of identifying vertices, is what makes these particular quotients exact for R.

For completeness there is a finite exhaustive way to find a root witness or certify its absence. Every word acts on the n vertices as a partial injective transformation. Enumerate the finite transition monoid generated by the letter maps; it has at most (n+1)^n elements. A nontrivial cycle of a word map at a vertex p produces the root witness just described, based using any path to p. Conversely cyclic reduction of any missing root gives such a cycle. For the restricted rule one looks for a cycle of length d>1 coprime to 30; a missing allowed root necessarily has such a d. The unrestricted rule looks for any cycle of length greater than one. This is an effective procedure, not a claimed polynomial algorithm.

Iterating to exhaustion gives the least overgroup of L closed under the allowed roots. To see independence of the choices, every root adjoined at any stage belongs to every root-closed overgroup of the initial L. The terminal graph is root-closed and lies in all of them. For all positive exponents this is the usual isolated, or root-closed, closure of a subgroup of a free group.

The free-group closure and its computability are established literature. Delgado–Ventura–Zakharov prove stabilization and computability for any computable set S of allowed exponents in §6.3, Lemma 6.37, Proposition 6.38 and Corollary 6.39. Their relative-order bound also limits a missing root's least exponent by the number of vertices of the restricted Stallings graph. The contribution here is the exact application to the native sphere quotient, including the finite-group branch. [Primary source](https://arxiv.org/pdf/2105.03798#page=31)

Ordinary subgroup rank does not increase either. If L has rank r, then <L,u> has at most r+1 generators, with the nontrivial relation u^k=h on a free basis of L and the new symbol u. It cannot be free of rank r+1: a surjection between free groups of that same finite rank is an isomorphism, contradicting this relation. Thus its rank is at most r. This is the elementary-extension argument behind the established rank bound for pure closure. [Miasnikov–Ventura–Weil, Corollary 4.14](https://arxiv.org/pdf/math/0610880#page=32)

## Finite-index endpoints and the remaining counting question

An isolated finite-index subgroup of F_x is F_x itself: every element has a positive power in a given finite-index subgroup. Consequently, on the branch that passed the A_5 test, any finite-index stage already certifies R=1. This includes any intermediate root extension, before computing its full closure.

Without the A_5 test, finite index still reduces the native integral-homology-sphere case to

    R is isomorphic to 1, 2I, or A_5.

The quotient R is finite because its kernel contains the finite-index subgroup. Its prime-factor description then allows at most one nontrivial factor, which must be 2I or A_5. Thus in this sector absence of an A_5 homomorphism is both necessary and sufficient for the sphere. Moreover |R| divides d=[F_x:L], so 60 not dividing d already certifies the sphere; in particular every endpoint of degree less than 60 does. For x>=2, if the ordinary subgroup has finite index d and its folded graph has rank at most h, the Schreier formula also gives d<= (h-1)/(x-1). In the native linear-size input h=O(N); finite-index endpoints in the range x=Theta(N) therefore have bounded degree.

There is a polynomial graph algorithm at any finite-index endpoint, without an A_5 search. The complete d-vertex rose cover has E=dx edges. Choose a spanning tree and its Schreier basis for L; the combined raw length of this basis is O(dE). For every basis word w and every state p, identify p with p.w. Close these equivalences under all signed letter transitions, using a queue of newly merged classes. The resulting quotient cover represents precisely the normal closure of L. Indeed its stabilizer contains L and every generator of L acts trivially at every sheet, so it contains the normal closure; conversely the cover corresponding to that normal closure satisfies every identification, and the construction makes only the smallest transition-invariant equivalence with these properties. The remaining number of vertices is |R|. A single vertex is exactly the trivial quotient.

Evaluating the words costs O(d^2 E) transition operations. The initial pairs number O(dE), and at most d-1 successful class merges require O(dx) additional transition pairs in total; union-find bookkeeping adds at most its usual inverse-Ackermann factor. This gives a polynomial sphere test for a supplied finite-index ordinary image, or for an endpoint obtained by already justified exact root adjunctions. It does not give a polynomial algorithm for finding every such endpoint.

The exact indicator may now use the root-closed subgroup in place of L: its ambient normal closure is unchanged on the appropriate branch. Reaching the rose is sufficient. A proper root-closed subgroup can still normally generate the ambient free group; no converse or universal rose endpoint is asserted.

For a small explicit example take L=<a, ba^{-1}b^{-1}ab> in F(a,b). Its normal closure is all of F(a,b): first kill a and then the second word kills b. Its folded graph has vertices 0,1,2,3,4, with a-edges 0->0, 2->1, 3->4 and b-edges 0->1, 3->2, 4->0. It is already a core of rank two and is not the rose. The graph on unordered distinct vertex pairs carrying synchronized transitions consists of the path

    (3,4)--(0,2)--(0,1)--(0,4)--(0,3)--(1,2),

the isolated edge (2,3)--(1,4), and two isolated vertices. It is a forest. Its ordered double cover is therefore a forest as well. A missing root would give a nonempty cyclically reduced word acting periodically on at least two distinct states, hence a nontrivial reduced cycle in this ordered graph. That is impossible. Thus L is isolated and no root step applies, despite trivial ambient normal quotient. This is an abstract subgroup example; no realization as a particular native chart is claimed.

For enumeration the quotient graph alone loses the physical preimages of its vertices. Specifying an arbitrary partition of n physical vertices can cost Theta(n log n) bits. The bound of n-1 graph identifications therefore does not prove an exponential triangulation count. The concrete task is to implement these root identifications, together with ordinary folds, by the already counted planar registrations or another inverse with total O(N) cost. A successful construction would use the full normal-generation condition beyond the original homology test; coverage remains open.
