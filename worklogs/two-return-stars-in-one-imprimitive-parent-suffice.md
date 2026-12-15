# One two-block parent with two possible ramified return stars suffices

Take a degree-\(e\) pair of rigid tree shores and a registration of the [universal tree model](a-universal-tree-presentation-for-the-sphere-count.md). On the labelled black and white sites, use rows \((R,TV,1,T)\). There is a registration on \(n=2e\) sites with a genuine second block system on the sheets, above the **one fixed two-site sphere parent** \(\bar R=1,\bar V=(0\,1),\bar T=1\). Its varying permutation is exactly \(T\) on the first block and the identity on the second. Spherehood agrees with that of the input for every \(T\).

Consequently an unbounded logarithmic count of spheres per tetrahedron is equivalent to such a count in this two-block family. Both the number of blocks and the parent registration remain fixed. The growing parameter is the size of a block. Among the three parent stars in the red and blue return families, only two are allowed nontrivial first-return permutations. These stars have opposite colours.

## The table and its inverse

At each of the \(e\) old colour-1 matching edges put one elementary melon (a proper three-dipole). Name the two sites created for the edge out of old black \(x\) by new black and white \(x\). These matching edges are disjoint. The new colours 0,2,3 extend the corresponding old row by the identity on the new layer. The new colour-1 row takes old \(x\) to new \(x\), and takes new \(x\) to old \(TVx\). In particular the normalized permutations are
\[
 R'=R\sqcup 1,\qquad
 V':\ x_{\rm old}\mapsto x_{\rm new},\quad x_{\rm new}\mapsto (Vx)_{\rm old},
 \qquad T'=T\sqcup 1 .
\]
The black pair \(R',V'\) is independent of \(T\). The face rotation \(C'=V'R'^{-1}\) alternates the two layers; its square on the old layer is the original full cycle \(VR^{-1}\). Thus it is a full \(2e\)-cycle, conjugate once and for all to the standard rotation. In those standard coordinates the two blocks become the even and odd residues. The red return on the new block is the identity; the red return on the old block and the two-step blue return have cycle types of \(R,V\). Their total index is \(e-1\) because the black shore was a tree.

Each melon adds a pendant edge on both shore maps. On black, \(R'\) fixes every new edge and \(V'\) introduces precisely one new incidence for each old site on its cyclic star. On white, \(R'_W=R_W\sqcup1\) and \(V'_W\) takes old \(y\) to new \(T^{-1}y\), and new \(x\) to old \(TVx\). Its square on old sites is \(TVT^{-1}\). Identifying the new leaves by their adjacent old sites gives the same shape independent of the registration whenever the old white tree is prescribed. The two child shore maps are therefore fixed as unlabelled plane trees when their two parents are fixed.

Each new black and corresponding new white form a triple through colours 0,2,3. Their two outside colour-1 neighbours are distinct from these chambers. They can be cancelled independently, restoring the original face table. The PL space is preserved in both directions. The new triangulation uses \(4e\) tetrahedra instead of \(2e\).

## Counting and interpretation

Assume \(R\ne1\) and that the original black rotation pair has trivial centralizer, as supplied by the [rigid tree encoding](simultaneous-tree-shores-for-sphere-triangulations.md). Since \(C'\) is a full cycle, the two-block partition is its unique partition into exactly two invariant blocks as a system. A permutation centralizing \(R',V'\) must preserve that system. It cannot swap the blocks, since \(R'\) is trivial only on the new block. Its action on the old block centralizes \(R\) and \((V')^2|_{\rm old}=V\), hence is trivial; commuting with \(V'\) then fixes the new block too. The same proof applies on white for a prescribed rigid white tree, using the full face rotation of that tree. Thus distinct successful \(T\)'s on the named old black template remain distinct successful named registrations upstairs. There are still at most 48 readings over any unmarked output.

The single-ramified-red-star family has an [exact successful transport count](sphere-lifts-of-a-star-with-one-ramified-return.md); here even allowing a second ramified star already retains the entire original problem. The theorem identifies a factorial search space \(T\in S_e\) on one free block with the other fibre permutation fixed. It does not claim factorially many of these permutations produce spheres. For order-one savings the previous [surface genus bound](positive-cycle-presentations-on-tree-shore-maps.md#two-closed-surfaces-in-the-presentation) applies: if either \(e-c(R)\) or \(e-c(V)\) is \(O(e/\log e)\), there are at most exponentially many successful \(T\)'s on the template. Thus any superexponential sequence in this encoding must use growing ramification on both active stars.
