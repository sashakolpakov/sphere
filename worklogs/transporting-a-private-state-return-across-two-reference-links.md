# Transporting a private state return across two reference links

There is a sufficient condition for passing from one placement at the identity to all permutations of a set of indices. It applies to the [private triple table](the-height-ribbon-and-private-three-cycle-returns.md) and tests the *two* completed plane links of its oriented spine. The resulting polygon words must still give a voltage that reads the matching.

## Copying the turns

Fix a completion of the identity reference table and the corresponding based completions on the permuted tables. Suppose an alternating polygon visit at index \(i\) has finitely many types of turns. Look at one turn in the reference chart of its own pole. Require its ordered pair of incident sectors to have the form
\[
                         (L_t(j),R_t(j)),
\]
where \(t\) is the turn type, \(L_t,R_t\) are fixed named sector lists, and both endpoints use the **same** index \(j\). The index for this turn is always \(i\), or always \(\sigma(i)\); different turn types may use different choices. Suppose that the identity reference admits a disjoint placement for every turn of the instances indexed by a common set \(I\). Fix all indices outside \(I\) and vary \(\sigma\) arbitrarily on \(I\). Then precisely the same two systems of chords place every instance indexed by \(I\), for all \(|I|!\) permutations.

Indeed at each turn type the multiset of ordered sector pairs is unchanged. Copy the old chord at that pair with its original order in each occupied sector. If a sector is used more than once, require the orders of the new occurrences along each old native edge to agree from the two ends under the prescribed register. Distinct occupied old sectors avoid this extra requirement. The new polygons can have different partners across the two charts; their specified visits still close into the prescribed cycles. This argument transports a spatial placement. To count spheres one also needs short defining disks and equality or paths between the two registered arms in the *actual* group. If all \(|I|!\) bijections are recovered at material \(O(k)\), then \(|I|\log |I|/k\to\infty\) suffices.

## Preserving prescribed white turns when completing the port cycle

Open the exceptional cycle and use the plane bipartite graph \(J\) of the two exposed port permutations as in the [completion theorem](removing-the-long-cycle-from-the-fixed-square-mother.md). A corner on a white fragment's exposed boundary lies in a gap between consecutive port edges at the corresponding white vertex. Suppose additional turns joining specified white gaps can be drawn by disjoint arcs in faces of \(J\), all avoiding the original edge interiors. If the new arcs form a forest on the white vertices, there is a common completion in which these connections survive on the white side of the separating circle.

Add the arcs and contract their forest in the sphere, retaining the order of incident old half-edges at each contraction. Every component contracted has a disk neighbourhood. The resulting connected bipartite plane map admits a separating circle crossing each old edge once by the black-tree construction. Expand each contracted vertex inside its white disk, putting back the tree and its original sectors. The circle misses the expanded white arcs. Inside a white fragment the relevant sector must belong to its exposed face, and any other required turns in that fragment must be simultaneously drawable with this expansion. This lemma chooses a common completion and does not assign a word to the added turns.

## Reading a physical state comparison

On a private phase put \(a=z_A,b=z_Q,c=z_R\), with \(R\) the true partner of \(Q\). The *uncapped* native recurrence gives
\[
                    h_A^{-1}=ab,\qquad h_Q^{-1}=bc,\qquad h_R^{-1}=ca.
\]
The two [rooted state arms](two-registered-arms-on-the-private-triple-sheets.md) end at \(c^{-1}\) and \(b\), in the common sheet coordinate and with the neutral pole-type connector when required. It suffices that the right multiplier \(cb\) admit a short expression in the height moves \(ab,bc,ca\) and their inverses, certified by an actual short diagram. For example \(a=b\) gives the one-step route labelled \(h_R^{-1}\), while \([b,c]=1\) gives the one-step route labelled \(h_Q^{-1}\). To keep different indices separate one may test in the further quotient sending every height to 1 and the three states of each private cycle to its own independent involution, provided the added words vanish there. Every intermediate sheet of a height-only route then projects to that index's nonidentity marker. The register must retain the actual bounded paths and diagrams, including all old height conversions.

The signs depend on the first turn. Leaving an xor-1 side sector towards xor-3 reads the **inverse** ordinary word. The reverse direction reads the positive word. Equivalently, in the square numbering with xor-1 between slots 0 and 1 the physical relator reads \(w_0w_1^{-1}w_2w_3^{-1}\). Starting at slot 1 changes which signs occur in the displayed order. Replacing every signed factor by its inverse without reversing the order can change the group.

For an explicit test consider six ordered slots of the original table on private phase 1. In the following list \(q\) denotes the numerical \(Q_i\) address and \(v\) the numerical \(A_i\) address, both at this phase:
\[
 (0,3,q),\ (6,2,q),\ (12,2,q),\ (7,3,v),\ (11,3,v),\ (7,1,v).
\]
The first turn uses xor-3. In the first reference link the six positions have indices \(\sigma i,i,i,i,i,\sigma i\); in the second they have indices \(i,i,\sigma i,\sigma i,i,i\). Each individual turn therefore satisfies the common-index test. Their raw words are \(h_Q,c^{-1},b,h_Q^{-1},1,h_Q\). The true six-term product is \(h_Q^{-1}c^{-1}b^{-1}=1\) by the old recurrence. It supplies no new relation. Giving the first term a positive sign would falsely produce a commutator.

[Formal address and signed-row verifier](verify_private_state_reference_turns.py)
