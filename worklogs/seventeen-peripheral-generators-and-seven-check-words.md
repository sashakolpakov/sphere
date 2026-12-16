# Seventeen peripheral generators and seven checks for cubic sphere actions

Let \(G=C_3*\mathbb Z\), \(w=xy^2xy^{-1}\), and let \(U\) be the kernel of the [regular 24-sheet parent](every-four-colour-sphere-action-inside-one-cubic-fibre.md). There is a basis of \(U\) consisting of seventeen actual triangle returns. Assign permutations to them independently on a fibre of size \(e\). Below is the complete residual presentation for the first-return quotient. It gives a way to enrich every transitive four-colour sphere table by three nested choices without changing the number of sheets of its cubic encoding.

## A peripheral free basis

Use the parent's lexicographic numbering, from zero, of the determinant-one matrices. Write \(X,Y\) for its translations. After imposing \(x^3\), the graph of \(U\) has eight vertices, the \(X\)-orbits, and 24 oriented edges. Edge \(i+1\) runs from the orbit of \(i\) to that of \(Yi\). The triangle at \(i\) has one-based name \(i+1\) and path-order word \((Xi+1,Y(Xi)+1,-(i+1))\). Shrink tree edges
\[
                         4,5,6,11,16,17,22 .
\]
Take the triangles in the following order and call their words \(t_i\), using the triangle names as subscripts.
\[
           5,19,4,6,22,16,12,20,17,9,11,23,24,21,14,2,1.
\]
Each word has precisely one edge occurrence still unsolved. In a row \(u E v=t_i\) solve \(E=u^{-1}t_i v^{-1}\), inverting if the old signed occurrence is negative. All 17 nontree edges are solved, and substitution sends every chosen triangle to its corresponding single positive letter. This gives mutually inverse maps of free groups. Substitution and cyclic reduction give the seven remaining words below. The entries are signed subscripts of the new generators.

|Triangle|Cyclically reduced word in path order|
|---|---|
|3|24, 23, 22, −1, −2|
|7|−21, 23, 22, 17, −22, 20, −6|
|8|−20, 22, 16, 19, −5|
|10|−12, 4, 6, 5, −11|
|13|−1, 14, 16, 19, 11, −5, −20, 22, −17|
|15|2, 14, 16, 19, −12, −9, −19|
|18|19, 9, 4, −21, −24|

The [verifier](verify_cubic_peripheral_basis.py) implements the displayed substitution from the matrices. Cyclic reduction or conjugation does not affect the normal closure of the first returns when all fibre sites are used.

## Residual graph and seven sets of attaching walks

Write \(T_i\) for the assigned permutations and assume they generate a transitive fibre action. The basis Schreier graph has an arrow of colour \(i\) at each site. Filling every positive \(t_i\)-return fills precisely one directed polygon for each cycle of \(T_i\). Eliminate one arrow on each polygon, replacing it in all other words by the complementary reverse path. The remaining graph is connected on the same \(e\) vertices, and its free rank is exactly
\[
                     j=1-e+\sum_i(e-c(T_i)),
\]
where \(c\) counts all cycles including fixed points. For involutions the residual graph has one undirected edge per transposition. Attach the walks of each of the seven displayed words, once per permutation cycle, substituting the eliminated arrows as above. The resulting group is the full stabilizer quotient. Before replacing those arrows, the total length of these additional walks is exactly \(43e\), since each of the \(e\) sheets traverses each position once. The [cubic transfer](every-four-colour-sphere-action-inside-one-cubic-fibre.md) gives an unmarked sphere with \(576e\) tetrahedra whenever the quotient is trivial.

## Three nested choices on every input

Turn on \(a=T_{14}, b=T_{16}, c=T_{19}\) and set the other permutations to the identity. In addition to the three individual returns the seven rows give \(bc,abc,ab,c\) and three empty words, up to cyclic reduction. This is exactly the six-return test for a native four-colour table: choose a path through the four colours, start on the white shore, traverse the previous matching backwards and the next one forwards. The three consecutive changes are \(a,b,c\). The remaining pair comparisons telescope to the consecutive subwords \(ab,bc,abc\). Conversely every normalized table is reconstructed from the three changes by taking path prefixes.

Now also turn on \(r=T_4, s=T_6, u=T_{23}\). The seven words become
\[
                  u,\quad us^{-1},\quad bc,\quad rs,\quad
                  abc,\quad ab,\quad cr .
\]
The individual returns of \(r,s,u\) are included. In succession choose \(r\) on each cycle of \(c\), then \(s\) on each cycle of \(r\), then \(u\) on each cycle of \(s\). For \(r\) and \(s\) choose noncrossing partitions of the parent cycle and orient each child cycle oppositely to its parent's order. For \(u\) use its parent's order. This preserves the old group on the nose.

Here is a direct justification of the last assertion. For a cycle of length \(k\) of a parent permutation \(p\), let \(q\) be its child. Reverse one set of arrows if needed so that the mixed word is \(pq\). The subcomplex of the two-colour Schreier graph with the cycle relations of \(p,q,pq\) is a closed orientable surface: attach the two single-colour families along positive arrows and the mixed family in the opposite direction. Each vertex link is a circle, as its four arrow ends are joined by the two monochromatic and two mixed corners. The parent cycle makes the subcomplex connected. Its Euler characteristic is \(1+c(q)+c(pq)-k\), counting on these \(k\) sites only. Drawing the child blocks noncrossingly in the parent polygon shows \(c(q)+c(pq)=k+1\): each block of size \(h\) cuts the disk along \(h-1\) noncrossing tree arcs and the complementary regions have boundary successor \(pq\). The subcomplex is thus simply connected. It attaches to the previous stage along the entire parent cycle and its already attached disk, a connected simply connected subcomplex. Van Kampen preserves the old group. Additional copies of an individual return impose an already satisfied relation. The argument applies successively to all cycles, with arbitrary old group.

Consequently a cycle of length \(k\) has \(D_k\) named choices, where
\[
             D_k=\frac{1}{3k+1}\binom{4k}{k}\ \ge\ 4^{k-1}.
\]
For the formula, let \(F_d(z)\) enumerate chains of \(d\) nested noncrossing partitions on a cyclically ordered set with a named first site, including the empty set. Choose the block of that site in the coarsest partition. A block of size \(h\) has \(d-1\) inner levels and leaves \(h\) ordered gaps carrying all \(d\) levels. Thus \(F_d=F_{d-1}(z F_d)\), with \(F_0=1/(1-z)\). Induction gives \(F_d=1+z F_d^{d+1}\) and coefficient extraction at \(d=3\) yields the formula. Reversing a cyclic order preserves its noncrossing partitions, so the orientation choices above do not affect the count. For the inequality, use only interval partitions after a fixed linear cut. Each of the \(k-1\) consecutive gaps chooses at which of the three refinements it opens, or whether it stays closed throughout.

For any transitive native table, the three consecutive changes in any fixed colour path have total transposition length at least \(e-1\): their within-cycle trees form a connected graph. Choose one change of length at least \((e-1)/3\) and reorder the colours to put that pair last in the path. Its new change is that permutation or its inverse. The cubic encoding of **each** such input therefore has at least \(4^{(e-1)/3}\) choices on the same \(24e\) sheets. Over a named parent, tree normalization leaves only simultaneous fibre conjugation. For a fixed transitive old table its centralizer has at most \(e\) elements, since one site's image determines the entire centralizer element. Forgetting the path order costs at most 24 and forgetting the parent at most another 24. The transfer to unmarked triangulations has polynomial inverse multiplicity. In particular the gain applies multiplicatively to any inventory of inequivalent transitive native sphere tables of bank size \(e\).

The direct checker compared the integral abelianizations and simplifications of the native, residual and original cubic presentations on all 202 transitive normalized inputs of sizes one through three. It checked all 2,014 nested decorations against the native presentations and the exact formula. Group preservation for arbitrary size follows from the gluing argument. Since \(D_k\le (256/27)^k\) by the binomial bound, the three nested choices by themselves have only bounded logarithmic rate. The seven-word presentation also applies to arbitrary assignments, without the nesting assumption.
