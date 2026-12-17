# Sparse positive cycle comparisons in the four-sheet permutation quotient

Let (P,C_0,\ldots,C_{d-1}) be permutations of (m) symbols, using right-to-left composition. Write (\mathcal W(T)) for the positive word in the letters (y_i) read around each cycle of (T), fixed points included. There is a four-sheet cube-quotient action that imposes **any selected cycles** from the families (\mathcal W(P^{-1}C_h)), at cost proportional to their total selected length. The following planar condition suffices. Give (m) left vertices and (m) right vertices one edge of type (h) from left (i) to right (C_h i). Order types cyclically forwards on the left and backwards on the right. Assume this embedded graph is connected and planar, and the edges associated with the selected cycles still form a connected graph on all (2m) vertices.

In particular one can use a clock with (C_0=1) and some (C_j=K=(0\ 1\ \cdots\ m-1)) and retain these two families in full. Those (2m) selected occurrences connect all the vertices and suffice to recover (P) from the output up to a cyclic shift, independently of (d). If the group with just the retained words is trivial, a sphere retains this record at size
\[
              O\left(m+\sum_{\text{additional selected cycles }Z}|Z|\right).
\]
All constants are absolute. Full clocks can be tested by permutation lengths. Connectivity is transitivity of the differences on one shore, and the genus-zero condition on a connected graph is
\[
          \sum_h\big(m-c(C_h^{-1}C_{h+1})\big)=2m-2,
          \qquad C_d=C_0.
\]
Indeed tracing faces through a pair of successive port types gives (c(C_h^{-1}C_{h+1})) faces. Deleting the edges of any collection of missing cycles then preserves planarity.

## Three positive cycle families in the native quotient

For permutations (a,b) on a set (D), let (1,a,b) be the three matchings (S_h) of a connected bipartite plane graph with a trivalent left and right vertex for each element of (D). The three ports are numbered (h=0,1,2) in cyclic order on the left and in reverse order on the right. Thus connected planarity is equivalent to transitivity of (a,b) and (c(a)+c(b)+c(a^{-1}b)=|D|+2).

For any permutation (t) of (D), take its red components to be theta graphs pairing left (i) to right (t i). On the (6|D|) darts let (r) be the two stated orientations of port rotation. Let (q) join left ((i,h)) with right ((S_h i,h)), and (p) join left ((i,h)) with right ((t i,h+1)). Both ordinary banks are componentwise planar. In the [four-sheet cube presentation](three-return-words-on-the-four-sheet-cube-quotient.md), the incidence graph has one blue vertex joined twice to each red vertex. Gauge the left incidence in each pair. Write (x_i) for the letter on the remaining incidence at the right vertex (t i). The third return (pr^{-1}q) preserves every port type. On the left shore its permutation is (t^{-1}S_h). The opposite-shore permutation, transported by (t^{-1}), is its inverse. The two words coincide up to cyclic start and inversion. Invert all (x_i) if necessary to use the forward convention. The native group is exactly
\[
 \left\langle x_i\ (i\in D)\ \middle|\ \mathcal W(t^{-1}),             \mathcal W(t^{-1}a),\mathcal W(t^{-1}b)\right\rangle .
\]
The two shores of the mixed return do not impose an additional ordering of the same word.

## Keeping selected occurrences

Take (D) to contain one pair of slots per retained letter occurrence. For an occurrence of (i) at level (h), put its left slot at left vertex (i) and its right slot at right vertex (P i). Define (t) to exchange these paired slots. Let (a) rotate the incident slots at every vertex in the stated order. It follows that (tat=a^{-1}), since the retained level sets coincide at paired vertices. Within each retained cycle send the left slot of an occurrence to the right slot of its successor by the involution (b). This is a retained edge of the plane graph, since its right physical vertex is (P(P^{-1}C_h i)=C_h i). Conversely every retained edge is obtained once. For this (a,b), their three-colour bipartite graph above is planar by the same Euler count as the retained plane graph with rotations (a) and reversal (b).

The first positive family identifies (x_{t u}=x_u^{-1}). Since (ta) is an involution and exchanges shores, its positive rows then identify (x_u=x_{a u}) throughout every vertex. There is exactly one remaining (y_i) per left vertex, and the right vertex (P i) carries its inverse. On the left the (tb) returns read precisely the selected words in order. On the right the corresponding return runs in reverse and with inverse letters. This proves the full presentation at the stated occurrence cost. The original full clock does not need to be assembled.

When the two complete skeleton types (1,K) are present, mark their retained (b)-edges by two colours. The two matchings read the numerical cycle, and the (t)-identification of its left and right vertices gives (P). Shore, port and quotient coordinate types take a fixed finite palette. The four-sheet induction and fixed triangulation templates use boundedly many tetrahedra and marks per slot. Thus at most exponentially many marked records can share an unmarked sphere of the stated size.

The [checker](verify_sparse_positive_comparison_clock.py) traces both directions of the native mixed word, checks the reduced presentations on connected plane inputs, and verifies selective deletions across two independently nested chains of permutations. The result generalizes to varying clocks the explicit [two independent noncrossing comparisons](four-independent-face-systems-on-doubled-partner-words.md#four-positive-systems-with-independent-noncrossing-permutations). To obtain a superexponential lower bound by this construction one still needs sufficiently many distinct (P) with trivial presentation at the selected occurrence cost.
