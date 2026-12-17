# Planar primary cuts and the free basis of the secondary rim pivots

In the [bounded secondary rim stock](a-trivial-face-potential-quotient-with-bounded-secondary-rims.md), actual primary cuts and corner caps give a two-layer native table with free group of rank \(k+2h\). A basis comprises \(z_i=d_{l_i}\) for each opening, one \(a\) at the root of each opening cycle, and one \(d\) at the root of each closing cycle. All presentations and signs below are group words. All addressing data can still be read from the main prism. The [native constructor and free-basis evaluator](verify_root_broken_secondary_rim_pivots.py) expose `build_root_broken_prism(d,h,seed)` and `pivot_free_words(rho,triples)`.

## The physical table

Write \(T_{s,t},B_{s,t}\) for the upper and lower sides and their immediately following corner slots, distinguished by the layer, with \(0\le t<3\). A primary cut makes the two designated ends of an old comparison stubs. At each opening-secondary component delete both full horizontal rails and its one root rung. At each closing-secondary component with root \(u\), delete its upper horizontal edge from \(u\) to \(\rho u\), its lower horizontal edge from \(\rho^{-1}u\) to \(u\), and its rung at \(u\). Keep all dummy-secondary comparisons. Delete the main rung at \(A_i\) for every opening. These are all primary changes.

For every active address \(s\), pair the following corner slots:
\[
 (B_{A_s,0},T_{C_{\rho^{-1}s},0}),\qquad
 (T_{B_s,2},B_{B_{\rho^{-1}s},2}).
\]
The first is the diagonal in square \(A_s\). Together they close the word \(b_s c_{\rho^{-1}s}\). For each opening \(i\) also pair
\[
 (B_{C_i,2},B_{A_{\rho i},2}),\qquad (T_{A_i,1},B_{A_i,1}).
\]
For nonroot openings pair \((T_{B_i,1}, T_{B_{\rho i},0})\). The lower main pair joins consecutive positions since \(R A_{\rho i}=C_i\). For nonroot \(i\) the three pairs close the path through \(a_i,b_{\rho i}^{-1},b_i\), imposing \(a_i=b_i^{-1}b_{\rho i}\). At the root the missing top pair leaves an open strand. The remaining slots are stubs. These lists exhaust all nonempty freely reduced corner words: the bank circuits occupy the diagonal and the secondary upper-to-lower pair, while each nonroot pivot occupies precisely its three listed pairs. Unused open paths retrace.

In the main component each \(A_i\) diagonally paired square uses its own disk. At each opened main rung the new corner pair follows that rung bank between the corners of the two merged squares. The old local diagonal lies on its original side. This can be drawn by replacing the old rung with the corner pair between the same site vertices in a small strip, adjacent to its old position. Other active main cap arcs join consecutive lower poles and are disjoint. In a closing component the three primary deletions form a dual path between the two pole faces. Its upper interruption occurs between \(\rho u,u\), its lower interruption between \(\rho^{-1}u,u\). The correspondences \(s\mapsto\rho^{-1}s\) pair the two interrupted tracks in reverse boundary orders and therefore give nested arcs. The original graph stays connected after these dual-tree cuts.

In an opening component write \(U_i,V_i\) for the upper and lower site vertices. Away from its root \(r\) there is a physical edge \(U_iU_{\rho i}\) and a parallel path \(U_iV_iU_{\rho i}\). The root has no such edge or rung and \(V_r\) hangs at \(U_{\rho r}\). These are all nonstub edges. Consecutive edge-pairs make a path of digons after suppressing its degree-two vertices. At every shared \(U_i\), the four incident directions come in cyclic order preceding, following, following, preceding: they are the incoming upper pivot in gap zero, the old rung in slot one, the outgoing upper pivot in gap one, and the bank arc in gap two. Thus the digons give a connected plane ordinary chart. Every original secondary component still has its own root and is joined to the main component by its \(b_r\) registration. Set \(b_r=1\) on each such root, including dummies.

## Eliminating the native relators

At an unshifted address \(s\) the four original rows are
\[
 a_s c_s=c_{\rho^{-1}s},\qquad b_s a_s=b_{\rho s},\qquad
 c_s b_s=d_{\tau^{-1}s},\qquad d_s d_{\tau s}=a_s.
\]
At every opening \(i\) the first, second and fourth are instead joined into one nine-letter return
\[
 a_i c_i c_{\rho^{-1}i}^{-1}\,a_i b_{\rho i}^{-1} b_i\,a_i d_{\tau i}^{-1}d_i^{-1}.
\]
Each of its nine physical edges serves just this return and its reverse. Its three rungs are \(A_i,C_i,D_{\pi i}\). Its upper horizontals start at \(D_i,A_i,B_i\), and its lower horizontals start at \(A_{\rho i},C_i,B_{\rho^{-1}i}\). Thus deletion of the opening rails and main \(A_i\)-rungs erases these nine-letter rows. At the root of an opening cycle the secondary rung also removes the third row there. At each closing root the upper and lower cuts remove respectively the second and first rows there, and the secondary rung removes the third. Cutting several old edges in one circuit gives only paths with stub retracings. All other old rows survive.

For \(j=\pi i\) write \(y_i=d_j\). The dummy rows give
\[
       a_{l_i}=1,\quad b_{l_i}=1,\quad c_{l_i}=y_i,
       \qquad d_{l_i}=z_i,\quad d_i=z_i^{-1}.
\]
The bank words give \(c_s=b_{\rho s}^{-1}\) on both active shores. At a nonroot opening, the third original row gives \(b_i=b_{\rho i}z_i\), and the physical pivot then gives \(a_i=z_i^{-1}\). The root opening letter \(a_r\) is free. At each closing \(j\), the fourth row gives \(a_j=y_i z_i\). At a nonroot closing, the third row gives \(b_j=b_{\rho j} z_i^{-1}\). The second forces \(y_i=1\), and the first is its duplicate after substituting the bank words. At a closing root \(y_i\) is free. On every cycle, all its nonroot \(b\)'s are eliminated by going backwards from the gauged root. No row goes out of the root, so none of these eliminations imposes a product constraint. The indicated \(k+2h\) free generators and the displayed expressions for every signed letter follow by reversible eliminations.

The main upper and lower horizontal rails were retained and have the same named perimeter \(R\), recovered from a root location and the marked roles. Among the remaining main rungs one fixes their alignment. On the \(D_s\) sites the retained registration specifies \(\tau\). The main order restricted to these sites has successor \(R^3\), namely \(\tau^{-1}\rho^{-1}\). It thus specifies \(\rho\) as well. Old-slot and role marks cost at most exponentially many choices in the linear table size. The factorial stock of simultaneous-conjugacy classes persists through these cuts. Finite fillings of these free presentations require enough further disjoint return curves in the new faces.
