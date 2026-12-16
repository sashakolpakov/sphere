# Every four-colour sphere action occurs in one fixed cubic imprimitive sector

In the [two-word model](one-tetrahedron-free-quotients-of-the-surface-tower.md), require the first permutation to be a fixed-point-free product of 3-cycles. There is an explicit refinement of a single 24-sheet parent which embeds *every* normalized four-colour table on two banks of size \(e\). The group after the native first returns of \(x,xy^2xy^{-1}\) is isomorphic to the input's full six-return group. Sphere inputs therefore give spheres at every stage, with \(24e\) fibre sheets and \(576e\) native tetrahedra. Over the named parent the table is recoverable up to its original simultaneous conjugacy. Since four-colour tables also encode all ordinary triangulations via flags, *unbounded exponential rate already reduces to this single cubic sector*. The [order-two sector](mirrored-pages-for-all-involutive-first-returns.md) satisfies an exponential bound.

## The parent and its port

Use right multiplication on \(\mathrm{SL}_2(\mathbb F_3)\). Set
\[
 T=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 y=\begin{pmatrix}0&-1\\1&1\end{pmatrix},\quad x=y^{-1}Ty^{-1}.
\]
Here \(T^2=y^3=-I\), \(x\) has order three, and \(xy^2xy^{-1}=1\). The two matrices generate the group: \(Ty^{-2}\) is the upper elementary transvection, conjugating by \(T\) gives the lower transvection, and row reduction generates \(\mathrm{SL}_2(\mathbb F_3)\). For any successful action with all first cycles of length three, every killed return maps to one in this regular parent. Hence the sheet stabilizer lies in the kernel of the quotient to \(\mathrm{SL}_2(\mathbb F_3)\) and the action descends to this parent. The construction below realizes free choices on its refinement.

Number the 24 determinant-one matrices by lexicographic order of their four entries in \(\{0,1,2\}\), starting at zero. Write \(X,Y\) for the two right translations. Fill each first \(x\)-return and contract each \(X\)-cycle to a vertex. The eight vertices have labels \(\min(i,Xi,X^2i)\). The directed edge numbered \(i+1\) corresponds to the move \(i\to Yi\). Each base site \(i\) supplies the triangular \(w\)-cell
\[
                    (Xi+1,\;Y(Xi)+1,\;-(i+1)).
\]
These are path-order words. A negative sign reverses the edge.

Use the vertex of label zero. Its exterior consists of the other seven vertices, the 18 edges between them and the 15 triangular cells entirely there. This exterior has trivial group. Contract the edge tree \(2,3,4,5,6,10\). The following ordered pairs (one-based cell, signed residual edge) are the remaining pivots of ordinary elimination.
\[
 (2,16),(4,9),(5,8),(6,7),(10,12),(11,-11),
 (14,-14),(8,20),(15,-15),(9,19),(19,22),(20,23).
\]
Every chosen cell has only that edge after earlier pivots, and the twelve edges together with the six tree edges exhaust the exterior.

There are six remaining edge ends, all directed *out* from vertex zero, with signed labels
\[
       (p_1,p_2,p_3)=(1,13,17),\qquad (q_1,q_2,q_3)=(-18,-21,-24).
\]
After exterior contraction each other triangle compares two of these transports. Their nine unordered pairs consist of all three pairs within each triple and \((p_i,q_i)\) for \(i=1,2,3\). This follows either by the displayed formula for the 24 cells or the [direct verifier](verify_cubic_prism_sphere_actions.py). Thus the six ports and their comparisons form a triangular prism.

## Insert an arbitrary table

Normalize a transitive four-colour table to \((1,P_1,P_2,P_3)\) on \(e\) letters. Over each original matrix site take the fibre \(\{1,\ldots,e\}\). Transport by the identity along every \(x\)-step. Along a \(y\)-edge use \(P_i\) on the three positive ports \(p_i\) and use the identity elsewhere. This defines two permutations on \(24e\) sites. Their action is transitive: the exterior and common ports supply fibrewise paths, and comparing a positive port to a common port realizes each generator \(P_i\).

After the first \(x\)-returns, the graph is an \(e\)-fold lift of the eight-vertex graph above. The native \(w\)-first returns are exactly the boundary circuits of the lifts of the 24 individual triangular words. In particular the lifted exterior is \(e\) separate copies of the simply connected exterior. In groupoid computations each copy contracts to one basepoint with no ambiguity, so there are now two vertex banks of size \(e\) and six edge transports between them.

The three \(q\)-transports have identical permutations. The returns around their pair differences run once and identify their three *edges* at each sheet, even before passing to a spanning tree. The three \(p\)-pair comparisons and three remaining \((p_i,q_i)\) comparisons are now exactly the first returns of all six two-colour words of the input table. This yields an isomorphism of the full presented groups. In particular every source sphere table satisfies both its original test and the two-word sphere test in this action.

An isomorphism over the named parent acts by a single permutation on each contracted \(x\)-orbit fibre. The identity exterior edges force the same permutation at the seven exterior vertices. The common port forces the same permutation at the remaining vertex. Thus the only identifications of inputs over the parent are simultaneous conjugacies. A map of a transitive action back to the parent is determined by one site's image, giving at most 24 choices on forgetting this projection. Forgetting the marked projection to the original genus-two seed and the colours has at most the previously established \(48\cdot 12(24e)\) readings. These factors preserve an unbounded logarithmic rate if present in the inputs. In particular an ordinary sphere with \(n\) tetrahedra supplies its rank flag table with \(e=12n\); the construction costs \(6912n\) native tetrahedra uniformly.

The verifier checks all 24 base words and all twelve exterior pivots. On every transitive normalized table of bank size through three it builds both original group presentations separately, compares their integral abelianizations and compares their simplifications to the trivial group. The isomorphism above holds at arbitrary fibre size and for nontrivial input groups as well.

## One word and an exact survival threshold

Work directly in \(G=C_3*\mathbb Z=\langle x,y\mid x^3=1\rangle\), with its stated quotient onto the 24-element parent. Let \(U\) be the kernel. The contracted parent graph has 8 vertices and 24 edges, hence \(U\) is free of rank 17. Indeed each old \(x\)-cycle gives a filled triangle in the Schreier presentation of \(U\); shrinking those eight disks leaves just this graph. For an index-\(e\) subgroup \(H\le U\) the \(x\)-cycles on the induced \(24e\) cosets all have length three, because they already have length three on the parent. Their returns have therefore already been imposed in \(G\). There is now only **one** word to test,
\[
                                 w=xy^2xy^{-1}.
\]
The normal closure in \(H\) of its first returns must be all of \(H\). Here one includes every cycle over every parent site, with any choices of paths to the basepoint. A change of paths conjugates the attaching words in \(H\). Every successful uniform cubic action factors through this parent as a block action: all the killed words have trivial image there and they normally generate the point stabilizer. Conversely every passing \(H\) gives a sphere with \(576e\) tetrahedra by the two-word construction.

Choose the images of a free basis of \(U\) independently and uniformly in \(S_e\). Let \(\delta_e\) be the probability that the fibre action is transitive and the one-word normal closure passes. The number of labelled passing inputs is exactly \((e!)^{17}\delta_e\). A transitive fibre action has between \((e-1)!\) and \(e!\) simultaneous conjugates, since a centralizer element is determined by the image of one sheet. Moving from \(U\)-conjugacy to \(G\)-conjugacy merges at most 24 classes. Thus the number \(B_e\) of passing \(G\)-conjugacy classes satisfies
\[
          (e!)^{16}\delta_e/24\ \le B_e\le\ e(e!)^{16}\delta_e .
\]
There is at most polynomial loss from \(B_e\) to unmarked sphere triangulations, by the fixed original seed projection and the propagated colours and shore. Conversely the prism embedding of the rank-flag tables gives \(B_{12n}\ge S_n/24\). Consequently the following equivalence includes the thin-margin regime:
\[
 \limsup_N \frac{\log S_N}{N}=\infty
 \quad\Longleftrightarrow\quad
 \limsup_e \frac{16\log(e!)+\log\delta_e}{e}=\infty .
\]
In particular \(\delta_e\ge(e!)^{-16}\exp(e\log^*e)\) on any unbounded sequence suffices. This value is a target for the survival probability.

There is also a quick necessary test on the same 17 permutations. Read the 24 triangular words of the parent, using a fixed spanning tree, to get return permutations \(W_1,\dots,W_{24}\) on the fibre. Their total number of cycles is the number of available relators in \(H\). The lifted graph has \(24e\) edges and \(8e\) vertices, so \(H\) has free rank \(16e+1\). Normal generation therefore requires
\[
              \sum_{i=1}^{24}\big(e-c(W_i)\big)\le8e-1 .
\]
This inequality counts available relations; dependencies among them and their full normal closure enter \(\delta_e\).
