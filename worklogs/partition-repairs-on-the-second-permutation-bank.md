# A noncrossing partition can repair more inputs on the second bank

Keep the factorial family on \(5b\) sheets after its first repair, with \(f\) a perfect matching on \(b=2j\) columns. Make the [second-bank substitution](forest-test-for-the-second-permutation-bank.md) at all \(2b\) negative-bank sites. Use its full doubled matching \(Q\) on those sites. On the other row take a permutation \(P\) whose blocks form an arbitrary noncrossing partition in the order \(a_0,b_0,a_1,b_1,\ldots\), with each block oriented in reverse numerical order. This permits blocks of any size.

The first-return test on the numerical circle is automatic by construction. The other old return exchanges \(a_i,a_{f(i)}\) and \(b_i,b_{f(i)}\), so its test also passes. The fresh joint orbits have trivial local vertex groups if
\[
                     c(P)+c(Q)+c(QP)=2b+2o(P,Q).                 \tag{1}
\]
Here \(Q\) is an involution, so flipping the orientation convention for the relative product gives the same cycle count. For completeness, on an orbit regard the \(P\)- and \(Q\)-cycles as two vertex classes, with one incidence edge per site. Imposing the generator returns gives the group of this connected graph. The remaining cyclic words run around the cycles of the relative permutation and use each edge twice, once in either direction. Their signed incidence graph on the words is connected: a union of words closed across every edge is invariant under both vertex permutations and hence is the whole orbit. After normalizing a spanning tree in the incidence graph, the complementary edges still connect the words, since a cut among the words supported on that tree would be a nonzero circulation in a tree. Equality (1) makes the complementary edges a tree on the words, so leaf elimination kills every remaining generator. The cycle-rank inequality is orbitwise and summing to equality gives equality on every orbit.

**For these inputs (1) and zero mod-two nullity of the resulting action suffice for the full six-word group to be trivial.** The argument below explains precisely why a linear rank calculation can certify normal generation here.

## The graph presentation

Let \(H\) have one vertex per \(P\)-block. Column \(i\) is a directed edge from the block of \(a_i\) to that of \(b_i\). Obtain \(\bar H\) by identifying edge \(i\) with edge \(f(i)\), preserving both orientations and hence identifying the corresponding endpoints. The vertices of \(\bar H\) are the joint \(P,Q\)-orbits. In particular multiple vertices of one component of \(H\) need not have the same image vertex.

Use the root paths \(H_i\) from the first repair as in the [matching case](forest-test-for-the-second-permutation-bank.md). Write \(v=[i]_f\) for an old vertex. After imposing both substitution families, the \(Q\)-equations leave two spokes \(u_v,v_v\) from this old vertex, one for the \(a\)-sites of its pair and one for the \(b\)-sites. The \(P\)-equations give one arrow \(k_B\) per \(P\)-block from the common base to its fresh orbit, with
\[
             k_{[a_i]_P}=H_i u_v,\qquad k_{[b_i]_P}=H_i v_v .
\]
Equivalently set \(e_v=u_v^{-1}v_v\). Eliminating \(H_i\) and contracting \(u_v\) leaves a generator edge \(e_v\) of \(\bar H\) and the equations
\[
                    k_{[a_i]_P} e_v = k_{[b_i]_P}
                    \qquad(0\le i<b).                           \tag{2}
\]
One may initially introduce a separate base vertex and allow all root paths \(H_i\); contracting the path \(H_{b-1}\) restores the original base convention. This gives exactly the same vertex group. The extra relations in (2) involve both occurrences of each \(e_v\) in the same orientation.

Choose a spanning forest in \(\bar H\) and normalize its edges. Along a spanning tree of each component of \(H\), equations (2) eliminate all but one of that component's \(k_B\). Its remaining equations are the words of its fundamental circuits, read in \(\bar H\). One of the remaining \(k_B\) can be normalized per component of \(\bar H\). The other root arrows give a free factor of rank \(c_0(H)-c_0(\bar H)\), where \(c_0\) counts connected components. Any conjugations introduced when reading a closed relator from a different root have no effect on its normal closure.

The graph \(H\) is a cactus, meaning that its simple circuits are edge-disjoint. To see this, temporarily include all successive steps on the circle of ports, including the gaps from \(b_i\) to \(a_{i+1}\). The cyclic sequence of block names has no alternating subsequence \(B,C,B,C\) with \(B\ne C\). Splitting the sequence at two successive appearances of any repeated name therefore decomposes its graph into two shorter cyclic graphs sharing only the split vertex. Induction constructs the graph by joining circuits at single vertices; loops and double edges are allowed. Deleting the gap edges preserves the cactus property.

For the tree in each component of \(H\), omit exactly one edge of each simple circuit. The relators just described can consequently be taken around edge-disjoint circuits. Each unnormalized edge of \(\bar H\) has two preimages in \(H\); it can occur at most twice among *all* these cyclic words. Build the graph on the relators with one extra vertex. For each generator edge, assign its endpoints to the relators in which it occurs and place each missing occurrence at the extra vertex. Its mod-two incidence matrix with the extra row omitted is the exponent matrix. Its column nullity is its graph cycle rank. Thus zero mod-two nullity of the full group forces the free factor above to vanish and this incidence graph to be a forest. Rooting away from ordinary leaf relators lets them eliminate their single surviving generator, which occurs with exponent one in absolute value. This proves the assertion for arbitrary block sizes, without making any general implication from homology to normal generation.

## Finite census

The implementation uses an equivalent matrix directly on the old \(j\) free letters and the \(P\)-block spokes. For each of the two exchanges of a column pair, the mod-two relation contains its free letter and the two endpoint block variables. The full rank required is \(j+c(P)-o(P,Q)\), allowing one spoke normalization per fresh orbit. This is the abelianization of the presentation before the eliminations in (2).

| Number of columns | Named matchings tested | Successful with partial matchings | Successful with arbitrary noncrossing blocks |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 |
| 4 | 3 | 3 | 3 |
| 6 | 15 | 15 | 15 |
| 8 | 105 | 95 | 105 |
| 10 | 945 | 673 | 945 |

Each success gives a sphere on \(7b\) sheets, hence \(14b\) tetrahedra. Let \(K_b\) count the named matchings with at least one successful partition. For \(b\ge4\),
\[
                     S_{14b}\ \ge\
          \frac{K_b}{48\,(4b)\binom{7b}{2b}} .
\]
Indeed choose the \(2b\) last added sites and take first returns to their complement. This recovers the named parent of the second substitution. Its unique \(b\)-cycle in the original \(x\) identifies the first batch, and the recovered old triple has at most \(4b\) input readings as proved in the factorial-family calculation. The 48 accounts for colours and the shore. Thus a superexponential lower estimate on \(K_b\) itself would transfer despite forgetting the marks. For this finite test, each input of size ten was also reconstructed with its witness and checked independently on the full six-word mod-two boundary matrix. The argument above is what upgrades that calculation to a group certificate.

The search reads a noncrossing partition in circular order. A return to an earlier open block closes all more recent blocks. A partial partition may be pruned when its completed exchanges already violate the local cycle equality, or when the remaining exchanges cannot supply the missing matrix rank. In the first test the partial permutation map is obtained by deleting ports; an exchange cut in half is a leaf. For a positive certificate neither pruning rule is needed for verification. Rotated and reflected witnesses are checked again in their transported indexing. [Reproducible partition census](verify_alternate_bank_partitions.cpp)

## Permutations with longer cycles

There is an algebraic extension of (2) for an arbitrary \(f\), with the same \(7b\)-sheet cost. In the original family the first substitution leaves \(F_{b-c(f)}\). On the negative bank the other return \(\tau^{-1}\pi\) acts by \(f^{-1}\) on the \(a\)-sites and by \(f\) on the \(b\)-sites. Choose \(Q\) to be its inverse on each orbit. Both old return tests still pass. For fresh permutations of general order, the local equality uses \(c(P)+c(Q)+c(QP^{-1})=2b+2o(P,Q)\). This follows by the same incidence and dual-tree calculation.

Now one oriented edge of \(\bar H\) is shared by *all* indices of each \(f\)-cycle. The \(Q\)-equations identify all \(a\)-spokes of that cycle and separately all its \(b\)-spokes. The two identities preceding (2) apply to each of its indices with a common \(u_v,v_v\). Consequently (2) and the description by the cactus circuits hold verbatim. A generator can now occur more than twice in the circuit words; the leaf-elimination implication from mod-two rank was specific to the matching case.

This gives a sufficient condition involving actual words even in the higher-multiplicity case. Suppose \(H\) is connected, the local equality holds, and after normalizing a spanning tree in \(\bar H\) every remaining generator is forced trivial by the circuit words. For example, having both the square and cube of that generator among the circuit words suffices. This proves a sphere at degree \(7b\). Alternatively, if the circuit presentation gives \(C_3\), its canonical index-three refinement has trivial relative stabilizer by the regular-refinement argument in the [explicit cyclic examples](cyclic-three-sheet-lifts-of-triangular-increment-presentations.md#the-refinement-and-its-inverse-count). In both cases the first-return inverse still recovers \(f\) with exponential ambiguity. The circuit relations and the fresh local cycle equality must be realized by the same \(P,Q\).
