# Realizing a red diagram without searching for the other two permutations

A red diagram consists of permutations \(R,A,Q\) on \(p\) sites. Let \(U=A^{-1}Q\). Write \(r(i)\) for the \(R\)-cycle of \(i\). Require the two plane-map tests
\[
       c(P)+c(R)+c(PR^{-1})=p+2o(P,R),\qquad P=A,Q.
\]
For the constructive theorem assume also \(o(R,U)=1\). Make a connected bipartite graph \(\Gamma\) with vertices the components of \(\langle A,R\rangle\) and \(\langle Q,R\rangle\), and one edge \(r\) between its two components for every \(R\)-cycle \(r\). Choose a spanning tree. Write \(g_r=1\) on its edges and give the other edges independent generators. Their number is \(j=c(R)-o(R,A)-o(R,Q)+1\).

**Every such diagram has a two-block realization on \(4p\) tetrahedra whose exact truncated group is**
\[
       G_{\rm red}=
       \left\langle g_r\ \middle|\
          \prod_{i\in J}^{U\text{-order}}g_{r(i)}g_{r(Qi)}^{-1},
                             \quad J\text{ a cycle of }U\right\rangle .       \tag{1}
\]
The realization is a sphere exactly when (1) is trivial. In particular a superexponential family of pairwise non-conjugate successful triples \((R,A,Q)\) suffices. No further permutation registration needs to be found. The constructed black shore is a tree; the count for unrestricted triangulations of the sphere permits the white shore to vary.

Conversely, every two-block sphere, including those with several joint red components, has trivial group (1) separately on every red component. Together with the tree encoding of the exterior, superexponential growth in this model is equivalent to a superexponential count of these **connected** diagrams.

## The common topological description

For a general two-block table let \(Q=AVB\), so \(U=VB\). Use the [signed presentation](the-signed-presentation-for-two-adaptive-block-transports.md) after both plane-map tests pass. Put a midpoint on each red edge of \(\Gamma\). For every \(i\) take the red walk \(e_i\) from the midpoint \(r(i)\) through the \(Q\)-vertex to \(r(Qi)\), then through the \(A\)-vertex to \(r(Ui)\). Each \(U\)-cycle gives a closed walk. This definition also works separately in every component of \(\Gamma\).

Build the compact oriented exterior surface with one boundary vertex at each site \(i\), boundary side \(e_i^*\) from \(i\) to \(Ui\), and a spoke \(d_i\) from \(i\) to an interior vertex named by its \(V\)-cycle. For each \(B\)-cycle attach a polygon with successive pieces \(e_i^* d_{Ui} d_{Bi}^{-1}\). It closes since \(Ui=VBi\). At each site the cellular link is an interval whose two ends are its boundary edges. At a \(V\)-centre the link is the circle given by the \(V\)-cycle. Spokes have opposite orientations on the two incident polygon sides. Thus this is an oriented surface with one boundary component per \(U\)-cycle and one connected component per \(\langle V,B\rangle\)-orbit. Its Euler characteristic is \(c(V)+c(B)-p\).

Glue every boundary edge \(e_i^*\) to the red walk \(e_i\), with the indicated endpoints. The resulting complex has the signed group as its fundamental group. Indeed the spokes are now the red–blue incidence tree of \(R,V\). Collapse that tree and an additional incidence edge at every \(A\)- and \(Q\)-vertex, choosing the reference red star in each component. The two incidences at a red midpoint are the two independent star potentials in the signed presentation. The red walk \(e_i\) reads exactly the signed step
\[
    t_{r(i)}^{-1}t_{r(Qi)}x_{r(Qi)}^{-1}x_{r(Ui)}.
\]
Each exterior polygon now gives precisely its \(B\)-word. All edges and faces have been accounted for. Boundary attachments can be made with mapping cylinders; since boundary inclusions in the surfaces are cofibrations this gives the same fundamental group as directly attaching along the walks.

Cap the boundary curves separately on the two sides. Each capped red complex has trivial fundamental group if the original is a sphere. Indeed the graph-of-spaces presentation quotiented by all the boundary loops is a free product of the vertex groups with those peripheral elements killed and the free group of the component graph. One can also map the original complex onto a single capped red factor on fundamental groups: send the other red pieces to a point and each exterior surface into its incident capping disks and connecting arcs. In a capped red component, collapse the \(A\)-side half of every red edge and the full edges of a spanning tree. The walk \(e_i\) now reads \(g_{r(i)}g_{r(Qi)}^{-1}\), giving (1).

## Constructing the disk exterior

Write each cycle of \(U\) minimally as a product of transpositions, using any fixed choice of order and pivot, and concatenate these words to spell \(U\). Start with \(R\)-cycles as components on the site set. Inspect these transpositions, keeping one precisely when it joins two currently distinct components and then merging those components. The hypothesis \(o(R,U)=1\) ensures the transpositions connect all \(R\)-cycles. Exactly \(c(R)-1\) are kept. Take their product \(V\) in their original word order, and set \(B=V^{-1}U\).

The graph on individual sites of the kept transpositions is a forest. Its connected components are exactly the cycles of \(V\), since composing any ordering of the edges of a forest joins cycles at every step. Thus \(|V|=c(R)-1\), and the incidence of its cycles with those of \(R\) is connected with \(p\) edges and \(p+1\) vertices. It is the required black tree. Here \(|P|=p-c(P)\). Omitting the other letters of the minimal word changes \(U\) by at most \(|U|-|V|\) transpositions. The reverse inequality is the triangle inequality, giving \(|V|+|B|=|U|\). Both \(V\) and \(B\) preserve every cycle of \(U\), while \(U=VB\) acts transitively on each of them. Therefore each exterior component has just one boundary, and their Euler sum is
\[
                c(V)+c(B)-p=c(U).
\]
Every component is an oriented disk. The glued complex above is now exactly the union of the red graph with one disk attached along each \(U\)-walk. This proves the realization and its sphere criterion.

In terms of the original table the new rotations are \(R'=(R,1)\) and \(V'\) sending old \(i\) to new \(i\) and new \(i\) to old \(Vi\), with registration \((A,B)\). There are two tetrahedra for each of the \(2p\) sites. After the colours and shore have been specified, the black face rotation \(V'(R')^{-1}\) is a full cycle. Its unique invariant system of two equal-sized blocks is found by taking alternate sites in that cycle. There are at most two choices for the old block, even for \(R=1\). On it recover \(R,A,V\) from \(R'\), the transport and \((V')^2\). Transport the new-layer action \(B\) back using the old-to-new step of \(V'\), then recover \(Q=AVB\). All these permutations are recovered up to simultaneous conjugacy. A connected unmarked triangulation has at most 48 named colour/shore readings, so at most 96 red diagram classes can give one output. Labelled data require dividing by their actual simultaneous relabellings, which can be factorial for a variable diagram.

For the converse counting statement, the [exterior tree theorem](where-the-two-planar-transports-must-overlap.md) gives \(o(R,U)=o(R,A,Q)\) on a sphere. Its component graph of red diagrams and planar exteriors, with one edge per common \(U\)-cycle, is a tree. Each red component therefore satisfies the hypotheses of the constructive theorem. If the connected red classes are exponentially counted, code this tree by rooting its pieces. In a rooted red or exterior piece, order the named boundary cycles by a deterministic traversal. Store the slot leading to its parent, and descend to its children in the remaining slot order. A root site or oriented edge per piece costs at most exponentially in total sites. Planar exterior pieces likewise have exponentially many rooted types in total size. Each \(U\)-cycle of length \(k\) has at most \(2k\) identifications respecting its cyclic order up to reversal. Their lengths sum to \(p\), so gluing, sizes and slots cost at most \(\exp(O(p))\). This reconstructs all four permutations up to relabelling and proves the converse.

## Total length available for normal generation

The \(U\)-walks normally generate the free group of the red graph in every sphere. They use at most \(2p\) full graph edges in aggregate before any tree contraction: over all sites the walks use \(4p\) half-edges. In particular their homology classes span the \(j\)-dimensional cycle space of a connected red graph. At every integer \(\ell\ge1\), if its simple circuits of length less than \(\ell\) span a space of dimension \(d_\ell\), then
\[
                         \ell(j-d_\ell)\le 2p .
\]
A closed walk of length less than \(\ell\) decomposes into such circuits after backtrack removal. At least \(j-d_\ell\) longer walks are needed for the quotient space. Thus a high-girth overlap graph with independent circuit count \(j\) requires at least \(j\,\mathrm{girth}(\Gamma)/2\) sites. A thin gain from matchings has to retain the distinguishable incidence choices at the cost of their actual normally generating walks.

The [native verifier](verify_realized_red_diagrams.py) builds the black tree and disk exterior for every connected labelled diagram satisfying the planar tests on two through four sites. At four sites it realizes 6,648 diagrams. Exactly 4,860 give spheres, including 1,296 with positive overlap rank. The abelianization of (1) agreed with native homology in every case, and group simplification detected all the native spheres. These numbers retain the site labels.
