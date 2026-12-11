# Minimizing the final word length for a permutation matching

Fix a matching of two ordered sets of \(r\) sites and choose any order for inserting its pairs. There is a final word certificate that can be computed directly from these two orders. An arbitrary word in the new generators may be absorbed into each old generator once all sites are used. For every fixed basis of the new generators, a finite sequence of ordinary minimum cuts gives the exact minimum over all these choices.

## The terminal certificate

Use the two banks of the [path construction](permutation-matchings-from-cuts-of-an-expanding-path.md), with \(H=2r+2\), old generators \(x_1,\dots,x_H\), and \(x_0=1\). The \(j\)-th insertion uses original slots \(u_j,v_j\) and a new generator \(y_j\). Write
\[
 U_j=\prod_{i<j,\ u_i<u_j}y_i,\qquad
 V_j=\prod_{i<j,\ v_i<v_j}y_i,\qquad Y=y_1\cdots y_r,
\]
with both subproducts in chronological order. Keep all intermediate bases unchanged. The old active words are \(x_{\ell-1}x_\ell^{-1}\). The following are all the additional nontrivial words.

* The new active word at pair \(j\) is \((x_{v_j}V_j)y_j^{-1}(x_{v_j}V_j)^{-1}\).
* The two neutral words at its natural site are \((x_{u_j}U_j)(x_{v_j}V_j)^{-1}\) and its inverse.
* The baseline word is \(x_H Y\).

For the derivation, the inverse prefix at an unused slot starts as \(x_a\). At an insertion, each forward prefix strictly beyond the chosen slot acquires \(y_j^{-1}\) on its left. On the outer side this follows by conjugating the new active by the old inverse prefix. On the natural side the new suffix conjugator is the old inverse outer prefix times the old forward natural prefix, which gives the same left multiplication. Hence every inverse prefix beyond the insertion acquires \(y_j\) on its right. The suffix conjugators of original entries stay trivial. These observations give both displayed subproducts, the two neutral turns at each site, and the baseline at the end. Each step is a [two-bank insertion](two-bank-cohort-insertions-and-tree-pivots.md). The underlying order still records the whole matching.

## A finite optimization on the Cayley tree

Choose any automorphism \(\alpha\) of the free group on the new generators. Independently set \(x_\ell\mapsto x'_\ell D_\ell^{-1}\), where the \(D_\ell\) are arbitrary words in that free group and \(D_0=1\). These assignments together define a free-group isomorphism. Put \(d(p,q)=|p^{-1}q|\). For an edge \((i,j,g,w)\), charge \(w\,d(D_i,gD_j)\). Use the following list of edges, including the indicated loops.

|Old vertices|Left translation \(g\)|Weight|
|---|---|---|
|\((\ell-1,\ell)\), \(1\le\ell\le H\)|\(1\)|2|
|\((H,0)\)|\(\alpha(Y)\)|1|
|\((v_j,v_j)\)|\(\alpha(V_j y_j^{-1}V_j^{-1})\)|2|
|\((u_j,v_j)\)|\(\alpha(U_j V_j^{-1})\)|2|

If \(E\) is the sum of edge charges, the exact weighted word length is
\[
                          W=4H-1+8r+E.
\]
Indeed the old active words contain \(2H-1\) old letters counted with weight two, and the baseline contains one old letter. Each new active and its two neutral words contribute eight weighted old letters. Old letters across an active loop cannot cancel, since a conjugate of \(y_j\) is nontrivial. Across a neutral word the two old letters have different indices. Free reduction of the remaining letters gives precisely the table.

The [disk-system compiler](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md) therefore supplies a sphere on at most \(8(6(H+r)+1+W)=272r+160+8E\) tetrahedra. A stock of distinct matchings with unbounded log cardinality divided by \(r+\max E\) suffices for a superexponential bound. Here the schedule, the new basis, and the final choices \(D_i\) may all depend on the matching.

One useful basis is \(z_i=V_i y_i V_i^{-1}\), a triangular change since \(V_i\) uses only earlier generators. In this basis **every** chronological subproduct on outer sites below a fixed threshold reads as the same entries in decreasing outer position, using the positive \(z_i\). To see this, consider adding a site below the threshold. Its \(V_i\) is the suffix of the previous descending list consisting of sites below the new site. Multiplication by \(y_i=V_i^{-1}z_iV_i\) inserts the new site exactly at that suffix. This also proves the assertion for the full product \(Y\). Each active loop now has twist \(z_j^{-1}\). If the schedule visits the natural sites in increasing order, \(U_j\) includes every earlier entry. Its difference \(U_jV_j^{-1}\) is then exactly the decreasing list of **earlier outer sites larger than \(v_j\)**. This identifies the remaining twists directly from the inversion sets of the matching.

## Exact minimum for fixed translations

At current positions \(P_i=D_i\), choose a signed generator \(s\) and a subset of the movable vertices. Move every selected vertex from \(P_i\) to \(P_i s\). For an edge let \(w_0=P_i^{-1}gP_j\) in reduced form.

* If \(w_0\) is empty, moving exactly one endpoint increases the length by one. Moving both or neither costs zero.
* Otherwise moving the first endpoint alone costs \(-1\) if \(w_0\) starts with \(s\), and \(+1\) otherwise. Moving the second alone costs \(-1\) if \(w_0\) ends in \(s^{-1}\), and \(+1\) otherwise. For moving both, these changes add. For a word of length one the two cancellations cannot both occur. The same formula consequently applies to loops.

Multiply by the edge weights. For a fixed \(s\), the exact change is a sum of unary terms and nonnegative charges for separating endpoints with empty \(w_0\). A source-sink minimum cut minimizes it over subsets, with vertex zero fixed. Apply a strictly improving move whenever one exists. This terminates in at most the initial integral energy many steps.

To prove global optimality, compare the current positions with any competitors \(Q_i\). Let \(l_i=d(P_i,Q_i)\), and at every moving vertex let \(s_i\) be its first signed letter toward \(Q_i\). For each signed letter \(s\) and height \(k\ge1\), form the subset with \(s_i=s\) and \(l_i\ge k\). Evaluate the cost change of all these one-step moves **at the original positions**. Their sum is at most \(E(Q)-E(P)\).

To check the last assertion edge by edge, left translation preserves signed letters. For coincident endpoints, rays starting in different directions separate by \(l_i+l_j\). With equal directions the final distance is at least \(|l_i-l_j|\). These give exactly the subset sums or a lower bound on the final increase. For distinct endpoints, starting away from the other endpoint adds the entire distance moved to the distance from that fixed endpoint. Starting toward it can save at most that distance. When both start away, their two paths concatenate with the old segment. When just one starts away, use the triangle inequality at the other end. When both start toward, use it at both ends. These three bounds are exactly the sums of the two unary contributions. A stationary endpoint has length zero. Consequently a strict global improvement always supplies a strict single cut improvement, proving the minimum claim.

The [word checker](verify_final_matching_words.py) compares the formula with repeated insertion and compiles the physical disk systems after a change of basis. The [cut checker](verify_terminal_matching_gauges.py) compares the objective with actual reduced words and tests the cut solver against exhaustive assignments on small trees. The minimum above is for a specified insertion order and new basis. An estimate for a growing stock of distinct matchings is still needed.
