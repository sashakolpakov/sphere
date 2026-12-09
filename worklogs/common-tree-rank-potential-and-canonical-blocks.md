# A rank potential determines the dependency blocks without choosing a tree

Let A and B be connected graphs on one registered edge set E, with complementary spanning trees T in A and S=E\T in B. In the native square/digon chart these are the fan graph and the dual of the path graph. Loops and parallel edges are allowed. For F contained in E put

    g(F) = r_A(F) + r_B(F) - |F|,

where graphic ranks use all original vertices. The two full ranks sum to |E|.

This potential is nonnegative, integer-valued and submodular. Indeed T∩F and S∩F are forests in their respective graphs, so r_A(F)≥|T∩F| and r_B(F)≥|S∩F|. Submodularity follows from that of each rank. Also

    g(empty)=g(E)=0,
    0 ≤ g(F) ≤ min(|F|, |E\F|).

The second upper bound uses r_A(F)+r_B(F)≤r_A(E)+r_B(E)=|E|.

## Zero sets are exactly closed dependency sets

Orient the fundamental-path dependencies as follows: s→t if t in T lies on the A-tree path of s in S, and t→s if s lies on the B-tree path of t. These are the same dependencies expressed using dual paths in the native notes.

The equality r_A(F)=|T∩F| holds exactly when every edge of S∩F has both endpoints connected in the forest T∩F. Equivalently its entire unique A-tree path lies in T∩F. The analogous condition holds with A,T and B,S exchanged. Consequently

    g(F)=0  if and only if  F is successor-closed in the dependency digraph.

This includes loops, whose tree paths are empty. To justify the rank equality criterion, start with the independent forest T∩F and add S∩F. Rank never decreases, so the final rank stays unchanged exactly when every added edge was already in the closure of that initial forest.

In particular the zero sets are closed under unions and intersections, either from successor closure or from nonnegativity and submodularity of g.

## The block decomposition and its two ranks are intrinsic

The potential uses only the registered graphs A and B. Thus its zero-set lattice does not depend on the choice of complementary spanning trees. This lattice determines the entire reachability preorder: y is reachable from x exactly when every successor-closed set containing x contains y. For the reverse implication use the set of all vertices reachable from x itself. Hence the strongly connected components and their partial order are independent of T.

Let I be one such component, and let V be a successor-closed union of earlier components in a reverse topological order, so V∪I is also successor-closed. For EVERY choice of complementary spanning trees,

    |T∩I| = r_A(V∪I)-r_A(V) =: t_I,
    |S∩I| = r_B(V∪I)-r_B(V) =: s_I.

The right-hand sides fix these numbers independently of the tree choice. In particular t_I+s_I=|I| and

    J = sum_I min(t_I,s_I)

is an invariant of the registered graph pair. Searching over common trees of that same pair cannot reduce this J. Changing the native fan corners or the chart itself is a different operation and is not covered by this invariance.

## Each block gives a nonnegative excursion

Expose blocks in reverse topological order and expose their edges in any order within each block. Adding one edge changes each graphic rank by zero or one. Thus g increases by one if both ranks rise, is unchanged if exactly one rises, and decreases by one if neither rises.

At each block boundary g=0. In a nontrivial strongly connected block every nonempty proper exposed subset has g>0: otherwise it would be successor-closed, contradicting a directed path from that subset to the rest of the block. The numbers of double-rank rises and zero-rank steps in the block are therefore equal. Each is at most min(t_I,s_I), since a double rise consumes one of both total rank increments. In fact throughout the block

    0 ≤ g(V∪F) ≤ min(t_I,s_I),   F contained in I.

For this last inequality the two incremental ranks are at most min(t_I,|F|) and min(s_I,|F|); subtract |F|.

## What this proves geometrically, and what it does not

In the [native cone order](common-tree-blocks-with-nonlocal-seed-pairs.md), a completed transposition is necessarily local whenever either rank stays fixed. A double-rank rise requires at most one nonlocal triangle pairing, because its second pairing already has shared vertices. Therefore the unconditional upper bound J on nonlocal steps is now expressed by a tree-independent potential.

A double-rank rise can still be local through colour 0. Also, the later zero-rank step balancing it numerically is not proved to cancel its topological handle. The excursion itself supplies neither a handle-cancellation diagram nor a decoder for a completion of the seed handlebody. The separate [vertex-link seam code](vertex-link-seam-code-for-handlebody-completions.md) now establishes the uniform exponential completion cost, hence the bound exp(O(N)) J!. A universal bound J log(2+J)=O(N) for sphere charts remains unproved; the rank potential alone does not establish an exponential upper bound for all spheres.

The upper-bound agent independently checked the zero-set equivalence against both fundamental tree paths, including loops; the recovery of the reachability preorder by testing all closed subsets; and each incremental rank identity at block boundaries. The bound on each excursion follows from the two rank increments separately. This certifies that the displayed J is intrinsic to a fixed registered pair.
