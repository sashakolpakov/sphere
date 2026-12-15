# Dyadic intervals for the donor cut tree

There is an explicit family \(\mathcal D_h\) of permutations of \(n=2^h\) ranks satisfying
\[
 \log|\mathcal D_h|=n\log h+O(n),\qquad M(p)\le(6h+6)n
 \quad(p\in\mathcal D_h).
\]
Here \(M\) is the Hamming minimum spanning-tree weight of the strict and inclusive donor ideals, including the outside point. In this family the ideals admit a description using one assigned depth per numerical rank. The existing sphere-size estimate gives \(O(n\sqrt h)\) tetrahedra. A superexponential sphere count from this family would follow from \(M=o(n(\log h)^2)\) on a subfamily with logarithmic inventory \(\Omega(n\log h)\). The estimate proved here leaves a factor of order \(h/(\log h)^2\) in that comparison. [Donor cut-tree metric](a-cut-tree-for-donor-rectangle-loops.md) · [Square-root mesh and unmarked inverse](annular-sector-compression-for-donor-cut-trees.md)

## The two orders

Take the perfect binary tree of dyadic intervals on the integer ranks \(0,\ldots,n-1\). The low child contains the smaller ranks. Each rank \(x\) chooses as owner either its leaf or an ancestor **whose low child contains \(x\)**. Write \(v(x)\) for the owner and \(\ell(x)\) for its depth, starting at zero for the root. Let \(C_v\) consist of the ranks owned by \(v\).

The chronological traversal at every internal node emits the entire high child, then the entire low child, then \(C_v\) in increasing numerical order. A leaf emits its own packet, possibly empty. Each rank occurs once. For a rank \(y\), let \(L_y\) be the minimum rank in \(v(y)\). The strict predecessor set of \(y\) is exactly
\[
 J_y=\{x:L_y\le x<y,\quad \ell(x)\ge\ell(y)\}.
\]
The inclusive set adds \(y\). To prove the identity, a point owned at a strict ancestor of \(v(y)\) occurs after \(y\). Points owned in disjoint subtrees have opposite chronological and numerical orders. Among points owned inside \(v(y)\), all points owned at proper descendants occur before \(C_{v(y)}\). Inside that packet the numerical order decides. Finally, since \(y\) lies in its owner's low child, every rank in \([L_y,y)\) lies there too. Its owner either belongs to the same subtree or lies at one of the strict ancestors already excluded. A leaf has \(L_y=y\).

Equivalently, insert the interval \([L_y,y)\) at depth \(\ell(y)\). At the instant depth \(\ell(x)\) has been processed in full, the intervals containing \(x\) are precisely its strict successors \(U_x\). This convention includes other intervals inserted at the same depth.

## How many permutations retain the assignments

A rank with \(z\) zero bits in its \(h\)-bit representation has \(z+1\) choices. Under the uniform distribution on ranks, \(z\) has mean \(h/2\) and variance \(h/4\). At most \(4n/h\) ranks have fewer than \(h/4\) zero bits. Multiplying the choices over the other ranks gives at least \(\exp(n\log h-O(n))\) assignments. The upper bound \((h+1)^n\) has the same logarithmic order.

Given the emitted permutation and the packet lengths in the fixed traversal, split the permutation into its packets and assign every visible rank to the corresponding node. There are \(2n-1\) packets and their lengths sum to \(n\). The multiplicity of an emitted permutation is therefore at most \(\binom{3n-2}{n}\). This estimate charges the empty packets too.

## A tree and its exact extra crossing count

Construct a tree recursively on the ranks **owned in each subtree**. At \(v\), use the two existing trees for its children and a path in numerical order for the packet \(C_v\). For each nonempty group use its greatest rank as representative. Join the representatives by at most two edges to connect these groups. The greatest rank of their union is a maximal point and supplies the representative for the next node. Join the final representative to the outside point at cost one.

For \(y\in C_v\) at an internal node, let \(c_v(y)\) be the number of edges of the **low child's tree** with endpoints on opposite sides of the numerical cut \(x<y\). Put \(c_v(y)=0\) at a leaf. Then the constructed tree costs at most
\[
 6n-1+2\sum_v\sum_{y\in C_v}c_v(y).
\]
Indeed, restrict first to the points owned in the subtree of \(v\). Its two child groups are incomparable. The high group is also incomparable to \(C_v\). The low group's old edges gain *exactly* \(2\sum_{y\in C_v}c_v(y)\) in total. Each new column tests the low group's ranks against \(y\), and the inclusive coordinate makes the same test there. The new packet path has cost two per edge, since its local points form an increasing chain and have no successors in the two children. For each new edge joining group representatives, the strict upper sets of its endpoints are both subsets of \(C_v\). The edge costs at most \(2+2|C_v|\), including the possible incomparability term. There are at most two such edges per node. The two-unit terms for the packet paths and joining edges together charge \(n-1\) edges. All remaining charges on these new edges sum to at most \(4\sum_v|C_v|=4n\).

At a given depth below \(v\), at most one dyadic node has ranks on both sides of the cut at \(y\). Its packet contributes at most one crossing edge, and its edges joining representatives contribute at most two. Hence \(c_v(y)\le 3(h-\ell(y))\). This proves the stated weight bound and also gives the finer estimate
\[
 M(p)\le 6n-1+6\sum_y(h-\ell(y)).
\]
## Why a different tree is needed

Write \(W(p)\) for the weight of this particular recursive tree, choosing the order high child, low child, packet when connecting its nonempty representatives. For any one emitted permutation with several possible assignments, choose any one assignment under consideration. The number of distinct such permutations admitting an assignment with \(W(p)\le B\) is at most
\[
 \exp(O(n))\binom{n+\lfloor B/2\rfloor}{n}.
\]
Indeed, packet lengths specify all chronological labels in each packet. At every node a choice among at most three representatives specifies the greatest rank of their union. Those choices and the lengths, at a cost of \(O(n)\) bits, determine the tree **on its chronological labels**. Let \(d_x=|U_x|\). The absolute difference in \(d\) across an edge is at most half its Hamming weight. The root has \(d=0\), so signs and nonnegative magnitudes of the differences determine all \(d_x\). In chronological order these are counts of later greater ranks. They recover the permutation by taking the \((d_x+1)\)-th largest remaining rank at each step. The displayed count follows from the total budget on the magnitudes.

Consequently a stock of size \(\exp(n\log h-O(n))\) cannot have this particular tree uniformly below \(cnh\), for a constant \(c>0\) depending on the constant in the stock bound. The interval identity gives the full metric and allows trees with a different dependence on the input. The same encoding applies to any proposed tree whose chronological labels can all be specified with \(O(n)\) bits.

There is a separate test for any alternative tree that would carry independent data in disjoint packets \(S_1,\ldots,S_m\). Let \(p|S_i\) be the corresponding induced permutation. Then \(\sum_i M(p|S_i)\le 2M(p)\). Project the full Hamming tree onto the strict and inclusive columns indexed by \(S_i\). Traverse its edges twice from the outside point and shortcut to the rows indexed by \(S_i\) and the outside point. Distances among those rows in these columns are exactly the distances of the induced permutation. Summing the projected traversal lengths charges each full-tree column at most twice. Thus this test can be applied before estimating how an alternative tree connects the packets.

The checker computes strict ideals directly from the emitted chronological and numerical orders and compares them to the depth-filtered intervals. It builds both strict and inclusive signatures, measures the constructed tree in the actual Hamming metric, checks the crossing estimates, and reconstructs the assignment from the packet lengths. It exhausts all assignments through height three and tests ten independent assignments at every height from four through eight. [Independent finite check](verify_dyadic_retirement_intervals.py)
