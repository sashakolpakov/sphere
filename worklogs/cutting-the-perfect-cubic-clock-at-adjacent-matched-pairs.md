# Cutting the perfect cubic clock at adjacent matched pairs

Let \(M\) be a perfect matching, \(L\) its numbered full clock, and \(Z=ML,\ Y=LML^{-1},\ W=YZ\). Select any \(t>0\) disjoint pairs \((a_j,b_j)\) with \(La_j=b_j\). Cut immediately after each \(b_j\). Number the resulting intervals so that the last two sites of interval \(j\) are \(a_j,b_j\), and write \(f_j\) for its first site. Intervals of length two are allowed. The \(f_j\) and \(b_j\) form disjoint sets. When the entire circle is one adjacent pair, either orientation may be chosen.

Join two intervals if an \(M\)-pair runs between them. If this graph is connected, **at most \(4^t\) cyclic orders of the named intervals pass**. For several components the possible orders satisfy the same tree description as at fixed sites. This applies to all adjacent pairs simultaneously, including ones without an enclosing matched pair. [The perfect clock tests](one-perfect-matching-on-the-full-cubic-clock.md) · [The fixed-site tree theorem](reordering-intervals-at-fixed-sites-of-a-single-cubic-clock.md)

## The native rows

For any permutation \(\lambda\) of the intervals let \(L_\lambda\) send \(b_j\) to \(f_{\lambda j}\), keeping the other successors. In the signed list \(s_{Mi}=s_i^{-1}\) there is one row \(s_i s_{L_\lambda i}=s_{L_\lambda Mi}\) per pair. The row at \(a_j\) is just \(s_{f_{\lambda j}}=1\). Taken together these rows pin every first letter, independently of \(\lambda\). No other retained row uses an external successor, since only the selected pairs contain a terminal site. The other occurrences of the selected letters are retained. Thus the group is independent of \(\lambda\) and is the free product of the individual groups of the connected components of the interval graph, called tiles below.

## Computing the two returns

Use the closure \(L_1\) internal to each separate interval, put \(Z_1=ML_1,\ Y_1=L_1ML_1^{-1}\), and let \(\widehat\lambda\) permute the terminal sites by \(b_j\mapsto b_{\lambda j}\) and fix all others. Then
\[
 L_\lambda=L_1\widehat\lambda,\qquad Z_\lambda=Z_1\widehat\lambda,
 \qquad Y_\lambda=\widehat\lambda^{-1}Y_1\widehat\lambda .
\]
Indeed \(Y_1\) pairs \(b_j\) with \(f_j\) and \(Y_\lambda\) pairs \(b_j\) with \(f_{\lambda j}\). All other pairs are unchanged. Conjugating \(W_\lambda=Y_\lambda Z_\lambda\) by \(\widehat\lambda\), then cyclically moving its factors, gives the cycle count of \((Z_1Y_1)\widehat\lambda\).

Let \(P,Q\) be the first returns of \(Z_1,Z_1Y_1\) to the terminal sites. For a tile \(g\), let \(a_g\) count their cycles missing the terminals, \(t_g\) its number of intervals, and \(k_g\) its number of matched pairs. Both permutations preserve the tiles. On the terminal sites the right multiplication by \(\widehat\lambda\) changes the first returns to \(P\lambda,Q\lambda\). Therefore
\[
 c(Z_\lambda)+c(W_\lambda)=\sum_g a_g+c(P\lambda)+c(Q\lambda).
\]

## Counting the external orders

If one order passes, the native calculation makes every tile group trivial for every internal closure. Write \(D=QP^{-1}\). On tile \(g\) choose the closure \(\lambda=P_g^{-1}\). Its coefficient action is transitive because triviality forces \(L_\lambda\) to preserve coefficient orbits by the potential \(x_i=v_{L_\lambda i}-v_i\) for \(v\) constant on those orbits, and \(M,L_\lambda\) connect the tile. The coefficient permutation inequality gives
\[
                     a_g+t_g+c(D_g)\le k_g+2.
\]

For a full passing \(\lambda\), write \(U=P\lambda,\ V=Q\lambda=DU\). Make a bipartite graph with one vertex for each tile and one for each \(\langle U,V\rangle\)-orbit, using one edge per cycle of \(D\). A union of its connected components is invariant under \(P\) and \(U\), hence under the full \(\lambda=P^{-1}U\). The graph is connected. The tile inequalities, the required equality \(c(Z_\lambda)+c(W_\lambda)=2+\sum_g k_g\), and the permutation Euler inequality on each orbit give
\[
 o\ge c(D)-m+1,
\]
where \(m\) counts tiles and \(o\) counts orbit vertices. Connectedness gives the reverse inequality, so this graph is a tree and all the underlying inequalities are equalities. Conversely those equalities and the tree suffice for a full clock with trivial tile groups, by the same identities.

For one tile every \(D\)-cycle must be its own orbit. On a cycle of length \(r\), \(c(U)+c(DU)=r+1\), so \(U\) is noncrossing in the \(D^{-1}\) order. Multiplying the Catalan bounds over the cycles and reading \(\lambda=P^{-1}U\) gives \(4^t\). The several-tile reconstruction, including the rotations at the cycle attachments, is the one in the [fixed-site tree theorem](reordering-intervals-at-fixed-sites-of-a-single-cubic-clock.md#the-tree-and-the-connected-case-bound). This count is conditional on the interval interiors.

## Removing three parallel chords

Insert two strings \(A_1,A_2,A_3\) and \(B_3,B_2,B_1\) into two distinct gaps after old sites \(p,q\). Match \(A_i\) to \(B_i\). Write \(u=s_{Lp},v=s_{Lq}\) for the old successor letters. With \(s_{A_i}\) abbreviated to \(A_i\), the three fresh relations read
\[
                   A_1A_2=v,\qquad A_2A_3=A_1^{-1},\qquad
                   A_3u=A_2^{-1}.
\]
They eliminate uniquely to \(A_1=u,\ A_2=u^{-1}v,\ A_3=v^{-1}\). Each old predecessor therefore sees its original next letter. This proves that the full presented group is unchanged, including when the two predecessors belong to one old pair.

Extend old permutations by fixing the six new sites for the following computation. Put \(x=Lp,\ y=Lq,\ N=Z\), \(D=(x\,A_1)(y\,B_3)\), \(U=(A_1\,B_2)(A_2\,B_3)\). Directly from the successors,
\[
 Z'=N(p\,B_1\,q\,A_3)U,\qquad
 Y'=D Y U(A_3\,B_1)D .
\]
There are two fresh \(Z'\)-digons and the first return to the old sites is \(Z(p\,q)\). Hence \(c(Z)\) increases by three for gaps on one \(Z\)-cycle and by one for gaps on different cycles. For \(W\) the products simplify to
\[
 D W'D =
 W(N^{-1}x\, B_2)(N^{-1}y\, A_2)(p\, A_3)(q\, B_1)(x\, A_1)(y\, B_3).
\]
Each transposition inserts a different fresh site into an old cycle, even if several of the old sites coincide. Thus the cycle count relative to the original clock satisfies \(c(W')=c(W)\).

There is also a one-gap version with the consecutive string \(A_1,A_2,A_3,B_3,B_2,B_1\) after \(p\). Writing \(u=s_{Lp}\), its rows give \(A_2=1,\ A_1=u,\ A_3=u^{-1}\). Here \(Z'\) introduces two digons and the singleton \(A_3\), and inserts \(B_1\) after \(p\) in the old \(Z\)-cycle. For \(D=(Lp\,A_1)\), multiplying the two new permutations gives
\[
 D W'D = W(A_1\,B_3)(A_2\,B_2)(A_3\,B_1)
                     (Z^{-1}Lp\,B_2)(p\,B_1)(Lp\,A_1).
\]
Each of the three displayed pairs of fresh sites is attached to an old site. The count of \(W\)-cycles is unchanged.

It follows that **deleting any three parallel chords in two consecutive, oppositely ordered runs from a passing clock leaves a passing clock**, provided a nonempty clock remains. If the runs touch, use the one-gap calculation. Otherwise the group remains trivial after deletion and the coefficient action is transitive. If the two reduced gaps were on different \(Z\)-cycles, the old Euler deficit \(k+2-c(Z)-c(W)\) would be \(-2\), contrary to the permutation inequality. Thus each deletion preserves \(k+1-c(Z)\).

One may iterate to a clock containing no such triple. Stopping at a bounded matching when fewer than four chords remain avoids the empty case. The total inverse cost is exponential even if the inserted triples nest. Indeed, fix the surviving positions. Removing any single chord and taking the induced circular order can only leave \(k+1-c(Z)\) fixed or decrease it by two. Inserting one chord splits one old cycle or joins two old cycles. Two ends in a single gap always give a split. Since the total quantity agrees on the two clocks, every removed chord is a split when the omitted chords are reinserted in *any* order. List the omitted positions in their numerical order within each gap of the survivor, and concatenate the gaps in each surviving \(Z\)-cycle order (a gap is indexed by its predecessor). Each omitted chord has both ends in one such list. Two interleaved chords in that list would force a join when reinserted first and second. Thus the omitted matching on each list is noncrossing. The choice of surviving positions, its cyclic phase and all the Catalan matchings cost \(C^n\) altogether on \(n\) positions. In particular an exponential upper bound for triple-free passing clocks would cover all passing clocks.

## Removing a whole noncrossing interval

A second reduction treats the interiors themselves. Let an interval consist entirely of paired sites, with no pairs crossing, and all mates inside the interval. Write \(x\) for its first signed letter and \(t\) for the next letter outside the interval. For the empty interval read \(x=t\). Treat \(t\) as a free boundary generator and impose just the internal rows. In any passing clock with a nonempty exterior, the relative group has one of the following descriptions, with the indicated boundary elements.
\[
              \mathrm I:\ x=t,\qquad
              \mathrm L:\ t=1,\qquad
              \mathrm R:\ x=1 .
\]
Each description is a free group on the single unconstrained generator. Representatives are respectively the empty interval, one adjacent pair, and two nested pairs.

Here is a proof that includes the degeneracies. For arbitrary intervals permit also the two descriptions in which \(x,t\) are independent free generators, or both trivial. Permit an additional free factor on generators absent from both boundary words. These five forms with their extra factors are closed under both operations generating all noncrossing words.

* Concatenation glues the right boundary element of the first interval to the left boundary element of the second. In these forms a boundary element is either a named generator or the identity. The gluing is therefore just an identification or deletion of a free generator. Any surviving generator detached from both new boundaries goes into the extra factor.
* For wrapping, read an outer letter \(a\), the child interval with first letter \(b\), then \(a^{-1}\). The child's right boundary becomes \(a^{-1}\), the new first letter is \(a\), and the outer row says \(ab=t\). Elimination cycles \(\mathrm I\to\mathrm L\to\mathrm R\to\mathrm I\). It preserves the both-free and both-trivial types and their extra factors.

An extra factor survives in the full group since only its two boundary elements occur in external equations. For an interval with \(j\) pairs the relative presentation has \(j+1\) generators (including the independent \(t\)) and \(j\) rows. Thus the both-trivial type always has an extra generator. For the both-free type the relative abelian rank is at least two, so those \(j\) rows are linearly dependent over the rationals even before the boundary \(t\) is identified with the exterior successor. That dependency survives in the full square matrix, which must be invertible on a pass. This leaves precisely the three stated possibilities. Replacing any such interval by its representative preserves the full group with both boundary elements specified.

The replacement also preserves the coefficient Euler test whenever the full group is trivial. Use the signed successor matrix \(H\) and interlacement \(I\) with the orientations of all retained pairs fixed. A fringe letter has zero interlacement with every letter, both before and after replacement. For any additive right-hand side supported on the retained rows, the fringe has homogeneous equations, so the three boundary descriptions above give the same projected equations and solutions on the retained letters. The two full successor matrices are invertible because the group stays trivial. It follows that their inverses have the same principal block on the retained letters. The ranks of \(I-I(H^{-1}-H^{-T})I\) therefore agree. This is exactly the Euler deficit by the [signed interlacement formula](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md).

Now repeatedly erase adjacent matched endpoints from the circle until none remain. For a nonempty surviving matching, each erased pair lies in one of its clock gaps because at the moment of erasure one side contains no surviving endpoint. Within each gap the erased pairs form a noncrossing word, since two interleaved pairs could not both become adjacent. If the original clock passed, compress each gap to its representative. This gives a passing matching with at most two nested fringe pairs per surviving gap. The empty-core case consists entirely of noncrossing matchings. The choice of survivor positions, a mark in each gap for its state, and the Catalan counts in the gaps bound the total reconstruction multiplicity by \(C^n\), including the location of the root. Thus an exponential count for passing, bounded-fringe records would suffice for all perfect clocks. This assertion concerns the represented boundary constraints. Simply erasing every interval regardless of state need not preserve the group.

For an alternative form on the surviving matching, an \(\mathrm R\) gap can be represented by a single fixed site, whose first letter is 1 and which gives no condition on the outside successor. An \(\mathrm L\) gap supplies a fresh first letter and kills the core letter immediately after the gap. That fresh letter appears only in the core row of the pair immediately before the gap. In a pass distinct \(\mathrm L\) gaps must have distinct preceding pairs, since otherwise at least one independent free parameter survives in that row. Their following pairs must likewise be distinct, since otherwise the pins of one signed generator give dependent rows. Thus all \(\mathrm L\) gaps can be removed algebraically by pinning their following generators and deleting their preceding rows. The other core rows use the ordinary successor in \(\mathrm I\) gaps and 1 at \(\mathrm R\) gaps.

The [standalone verifier](verify_adjacent_cubic_clock_cuts.py) checks the two first-return counts under reordering, both triple-insertion cycle formulas, and the boundary states by evaluating small noncrossing words in the symmetric group on three letters.
