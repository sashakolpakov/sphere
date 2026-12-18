# A two-tree change of generators for simultaneous independent-anchor extensions

The [independent-anchor construction](independent-anchors-for-complementary-schreier-tree-extensions.md) has an exact nonabelian criterion for any tree-valid batch. It permits arbitrarily distant attachment sites, and the individual extensions need not themselves give connected intermediate charts. A split always preserves the old group. If the batch creates \(j\) orbit joins in the sense below, its new group surjects onto the free product of the old group and a free group of rank \(j\).

Set \(F=SP\), where the input comparison rotations \(S,R\) give a tree. In one diagonal take pairwise disjoint triples \((s_i,t_i,u_i)\), \(1\le i\le k\). Add \(k\) pairs \((e_i,f_i)\) to \(R\), insert \(f_i,e_i\) after \(s_i\) in \(P\), and replace the old \(F\) arrows by
\[
          t_i\to f_i\to F u_i,\qquad u_i\to e_i\to F t_i.
\]
Call the new permutations \(P',F',R'\) and put \(S'=F'(P')^{-1}\). The other diagonal follows by interchanging \(P,F\) and replacing \(S\) by \(S^{-1}\).

Put \(a_i=Ps_i,\ b_i=Pt_i,\ c_i=Pu_i\). Before placing the new sites the cut black rotation is \(\widehat S=S\prod_i(a_i\,b_i)\). After this cut, \(f_i\) is inserted after \(b_i\) and \(e_i\) after \(c_i\). A complementary final chart requires \(c(\widehat S)=c(S)+k\), because the white rotation gains \(k\) cycles and there are \(2k\) new sites. Thus each black cut splits an existing cycle in any order of the disjoint cuts. The old incidence tree cut at these black vertices becomes a forest of \(k+1\) components. Write \([i]\) for the forest component of old site \(i\), and \(A_i=[a_i], B_i=[b_i], C_i=[c_i]\).

There are two trees on this component set. Joining \(A_i,B_i\) for each \(i\) restores connectivity: those identifications put the old \(S\)-neighbors of every affected site back together. There are \(k\) such edges on \(k+1\) components. Call this tree \(J\). The new white pairs join \(B_i,C_i\); the final comparison graph is connected exactly when these \(k\) edges form a tree \(K\). This is the complete second test for a complementary chart.

### The change of free generators

The \(R'P'\) singleton at each \(f_i\) kills its letter. Write \(z_i=x_{e_i}\). Fix a root of \(J\); introduce a letter \(h_V\) for each other component, taking the root value as 1. The substitutions \(z_i=h_{B_i}h_{A_i}^{-1}\) are a change of free basis because \(J\) is a tree. From the root one recovers each next \(h\) by multiplying the appropriate \(z_i\) or its inverse on the left. On the old sites put
\[
      x_d=h_{[d]}w_d h_{[Pd]}^{-1},
\]
with an extra right factor \(z_i^{-1}\) at \(d=s_i\). For fixed \(h\) these substitutions have explicit inverses for all \(w_d\).

The \(P'\)- and \(R'P'\)-systems now read their old \(w\)-words up to conjugacy. The insertion of \(z_i\) after \(s_i\) cancels its extra factor, and \(R\) preserves components. The \(R'F'\) system inserts \(z_i\) after \(t_i\) and the unit \(x_{f_i}\) after \(u_i\). Under the old black transitions \(Sa_i\) belongs to \(B_i\), and \(Sb_i\) belongs to \(A_i\). Thus the only possible uncancelled factors at \(s_i,t_i\) are
\[
           h_{A_i}^{-1}z_i^{-1}h_{B_i},
              \qquad h_{B_i}^{-1}z_i h_{A_i}.
\]
Both are 1.

In \(F'\) the new transition from \(t_i\) to \(Fu_i\) leaves \(h_{B_i}^{-1}h_{C_i}\), since \(Sc_i\) and \(c_i\) are in the same component. From \(u_i\) to \(Ft_i\) it leaves \(h_{C_i}^{-1}z_i h_{A_i}=h_{C_i}^{-1}h_{B_i}\). The step at \(s_i\) cancels as above. The words \(\zeta_i=h_{C_i}^{-1}h_{B_i}\) form another free basis because \(K\) is a tree, now recovering component values by multiplication on the right.

The result is exactly the old \(P,RP,RF\) group of rows on \(w\), with one extra free letter \(\zeta_i\) per cut. In the old \(F\)-cycles swap the successors of \(t_i,u_i\), placing \(\zeta_i^{-1}\) immediately after \(w_{t_i}\) and \(\zeta_i\) immediately after \(w_{u_i}\).

### The orbit criterion

Process these disjoint edits in any order on the \(F\)-words. For two sites in the same current cyclic word \(w_t L w_u M\), the split gives \(w_t\zeta^{-1}M,\ w_u\zeta L\). Eliminate \(\zeta=Mw_t\) to restore exactly the old relation. For sites in distinct current words, the new row conjugates a cyclic shift of one old word by \(\zeta\) and multiplies it by a cyclic shift of the other. Imposing the old two words makes this row redundant, leaving \(\zeta\) free. This gives the stated surjection at a join. Previously inserted factors may lie in \(L,M\), which does not affect either argument. Each subsequent join has a quotient onto the free product of its predecessor and an infinite cyclic group, and each split is an isomorphism.

Consequently a trivial final group is equivalent to a trivial initial group and zero joins at every batch. The number of joins within a batch is \((k+c(F)-c(F'))/2\); inserting the new dart names does not change its cycle count. Zero joins means the disjoint \(\{t_i,u_i\}\) pairings are noncrossing within individual initial \(F\)-cycles. Both statements apply to the other diagonal in its own coordinates.

For a concrete simultaneous example take six sites \(0,\ldots,5\), \(S=(0\,1\,2\,3\,4\,5)\), and \(P=R=1\). Use the triples \((2,0,4),(5,3,1)\). The three components after the black cuts have site sets \(\{0,3\},\{1,2\},\{4,5\}\). Each single proposed bridge misses the component it would need to reach if installed alone; together they reach both outer components. The paired \(F\) endpoints \(\{0,4\},\{3,1\}\) are nested, so the full batch preserves the trivial group.

Finally, every successful batch has only black splits and \(F\)-splits, which can be processed in any order of the disjoint triples. The local permutations evolve exactly as when their operations are performed sequentially. Individual intermediate incidence graphs may be disconnected, but the [three-diagram counting proof](synchronizing-all-independent-anchor-schreier-branch-histories.md) needs only local splitting of the black and active return cycles. It therefore bounds all successful outputs from arbitrary such batches by \(C^{h+m}\) over a supplied starting chart of degree \(h\) and a total of \(m\) triples. The diagonal may change between batches.

The [direct free-word checks](verify_tree_cut_gauge_for_independent_branches.py) compare all four substituted systems before imposing any relation on the old letters. They cover 22,290 individual splits, 22,290 individual joins and 1,111 additional simultaneous two-cut batches.
