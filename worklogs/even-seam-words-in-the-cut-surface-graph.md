# Even seam words in the cut-surface graph

The one-sided seed admits an explicit free presentation after its capped cut surfaces are spheres. This gives a computable cyclicity certificate using genuine word substitutions. It also gives two all-size families with unrestricted vertex degrees in \(A\), beyond the matching-\(A\) construction. Their sources are plane maps; no superexponential count follows here.

Use the seed and conventions of [the asymmetric-slope note](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md): \(A,B\) act transitively on \(d\) sheets, and
\[
 C=BAB^{-1},\qquad W=CA=BAB^{-1}A.
\]
The native mixed seam reads \(ab^{-1}ab\) from left to right. Let \(Q_0\) kill every lifted \(a\)- and \(w\)-seam, and let \(Q\) additionally kill every **even-length** \(b\)-seam. Odd \(b\)-seams remain available for asymmetric filling.

## The free presentation

Let the vertices of \(\Xi\) be the \(h\) orbits of \(\langle A,C\rangle\). For every \(A\)-cycle \(D\), put one oriented edge
\[
                    e_D:O(D)\longrightarrow O(BD).
\]
The target is well-defined: \(B\) takes \(D\) to a \(C\)-cycle. Transitivity makes \(\Xi\) connected. If \(G\) is the total genus of the capped cut pieces, then
\[
 G=h+\frac{d-c(W)}2-c(A),\qquad
 \beta_1(\Xi)=c(A)-h+1.
\]
The graph-of-surfaces decomposition gives
\[
 Q_0\cong\left(*_j\pi_1(\Sigma_{g_j})\right)*F_{\beta_1(\Xi)}.
\]
In particular, when \(G=0\), \(Q_0=\pi_1(\Xi)\) is free of rank
\[
                  r=1+\frac{d-c(W)}2.
\]
The genus-zero hypothesis is essential.

The actual map sends an \(a\)-passage to a path inside its vertex piece and the directed \(b\)-edge at sheet \(i\) to \(e_{D(i)}\), where \(D(i)\) is its \(A\)-cycle. One mixed step, with \(j=B^{-1}Ai\), projects to
\[
                         e_{D(j)}^{-1}e_{D(Aj)}=1.
\]
For a \(b\)-cycle \((i,Bi,\ldots,B^{\ell-1}i)\), its seam therefore projects to the positive closed edge path
\[
             e_{D(i)}e_{D(Bi)}\cdots e_{D(B^{\ell-1}i)}.       \tag{1}
\]
These are maps of the actual cut pieces and edge cylinders, rather than a rank-only identification.

Choose a spanning tree of \(\Xi\), contract its edges, and name the remaining oriented edges. When \(G=0\), the even instances of (1) are an exact presentation of \(Q\) in these free generators. The total initial word length is at most \(d\). A tree edge contributes no letter. Its contraction does not require a further conjugating word.

## An exact sufficient cyclicity test

If a current cyclic relator contains \(x\) exactly once, rotate it to \(x^\epsilon U\), where \(U\) avoids \(x\). For \(\epsilon=1\) substitute \(x=U^{-1}\); for \(\epsilon=-1\) substitute \(x=U\). Delete that relator and generator and perform this substitution in **every other** relator. Free and cyclic cancellation are allowed after each substitution.

Every step is an invertible Tietze elimination. If one generator remains and all remaining relators freely reduce to the empty word, then \(Q=\mathbb Z\). If the remaining relators are powers with nonzero exponent gcd \(m\), the group is instead \(C_m\). Failure to find a pivot is inconclusive. A rank-one abelianization is not a replacement for this test. Substitution can increase the word lengths; no polynomial runtime bound is asserted for this elementary implementation.

With an odd \(b\)-seam, the cyclic certificate supplies the algebraic input to [the cyclic-half sphere theorem](cyclic-seam-presentations-give-linear-sphere-hosts.md). All surgeries use original seam charts of total size \(O(d)\); the proof does not mesh the intermediate Tietze substitutions.

## A plane map with one bud

Take any connected bipartite orientable plane map \(J\), allowing parallel edges. Insert one dangling dart, called the **bud**, in a chosen vertex corner. Let \(A\) rotate the darts at every vertex. Let \(B\) exchange the two darts of each ordinary edge and fix the bud. Thus \(A\) can have arbitrarily long cycles, whereas \(B\) has one fixed point and otherwise consists of transpositions.

Write \(v,e,f\) for the ordinary map counts. Then \(d=2e+1\). Put \(T=BA\), the face permutation. Every ordinary face has even degree. The bud changes exactly one face degree to odd, so
\[
                   c(W)=c(T^2)=2f-1.
\]
Furthermore \(h=1\). Indeed \(B^2=1\), so \(B\) normalizes \(\langle A,C\rangle\) by exchanging \(A,C\). Its fixed dart forces one component to be fixed, and transitivity forces this to be the only component. Euler's identity now gives
\[
                    G=1+\frac{2e+1-(2f-1)}2-v=0.
\]

The graph \(\Xi\) has one vertex and one loop \(x_u\) for every vertex \(u\) of \(J\). Every ordinary map edge \(uv\) gives the even-seam relation
\[
                              x_u x_v=1.
\]
Choose one root vertex. Relations along a spanning tree express every \(x_u\) as the root generator or its inverse, according to its bipartite colour. Every other edge relation is then empty. Hence \(Q=\mathbb Z\), and the bud seam itself is a primitive generator. The cyclic-half theorem produces an encoded sphere with \(O(d)\) tetrahedra.

The source is recovered from \(A,B\): the unique fixed \(B\)-dart gives the bud, \(A\)-cycles give map vertices, and \(B\)-pairs give its edges. Thus the example is an actual family of source records, not just repeated presentations of one named action. Its plane-map count remains exponential in \(d\).

## All one-bud maps, including the finite case

There is an exact extension of the word calculation to any connected orientable ribbon map \(J\). Let \(g\) be its genus and \(o\) its number of odd faces **before** adding the bud. The number \(o\) is even. After adding the bud let \(o'\) be the number of odd faces. The same calculation gives
\[
                         G=2g+\frac{o'-1}{2}.                 \tag{2}
\]

Here is the native face-word calculation. First kill the \(a\)-cycles, identifying the darts at each map vertex, and the even \(b\)-bigons, identifying each pair of opposite directed edge handles. What remains is the ordinary graph \(J\) and the bud loop \(z\). For a face not containing the bud, let \(V\) be its oriented boundary word:

* an even face contributes two copies of \(V\);
* an odd face contributes \(V^2\).

For the bud face, start just after its bud and let \(V\) be its ordinary boundary word:

* if the original face was even, the new odd face contributes \(z^{-1}VzV\);
* if the original face was odd, the new even face contributes \(z^{-1}V\) and \(zV\).

These formulas follow by reading successive pairs of face steps under \(W=T^2\). The two occurrences of the bud in a full double traverse have opposite signs. They also retain the actual cyclic words up to inversion, which is all that a seam relator requires.

If the bud is inserted in an odd face, eliminate \(z\). The result is the closed orientable genus-\(g\) orbifold group with \(o\) cone points of order two. It is finite exactly when \(g=0,o=2\), in which case it is \(C_2\). For \(g>0\) it surjects onto the closed surface group. For \(g=0,o\ge4\), it surjects onto \(C_2*C_2\): for four successive cone generators use \(a,b,b,a\), and send any remaining ones to the identity.

Consequently every connected plane map with exactly two odd faces, with its bud in either odd face, gives \(Q=C_2\). Equation (2) also gives \(G=0\). The finite-half transfer in [the same sphere theorem](cyclic-seam-presentations-give-linear-sphere-hosts.md) yields encoded spheres at linear overhead. Odd cycles are a simple all-size subfamily.

If the bud is inserted in an even face, the group is an HNN extension of the once-punctured genus-\(g\) orbifold group with \(o\) order-two points, conjugating its boundary element \(V\) to \(V^{-1}\). For \(g=o=0\), the base group and \(V\) are trivial, giving \(Q=\mathbb Z\). Otherwise the base group embeds by the HNN normal form and is noncyclic; \(V\) has infinite order. The group is infinite and noncyclic.

In particular **positive-genus one-bud maps never give finite or cyclic \(Q\)**. For a bipartite map of genus \(g\), the exact presentation is
\[
 Q=\left\langle a_1,b_1,\ldots,a_g,b_g,z\ \middle|\
 z^{-1}\Big(\prod_i[a_i,b_i]\Big)z\Big(\prod_i[a_i,b_i]\Big)\right\rangle,
\]
with \(H_1(Q;\mathbb Z)=\mathbb Z^{2g+1}\). Increasing the genus therefore does not turn this source into a factorial family covered by the finite-half transfer.

## Reproducible check

Run [verify_one_sided_free_quotients.py](verify_one_sided_free_quotients.py). It uses the literal tetrahedral edge-germ tracer to check 456 transitive actions through degree four. There are 330 genus-zero cut cases; 46 have an odd \(b\)-seam and pass the exact cyclic certificate. Original cellular abelian ranks are computed independently of the projected presentations.

The explicit map checks include 34 bipartite plane fixtures, three odd-cycle \(C_2\) fixtures, three positive-genus bipartite dipoles, and a four-odd-face tetrahedral map whose finite abelianization does not certify a finite group. All four native face-word rules above are checked. This is an algebraic and native-word regression, not a Dehn-filling or sphere-recognition census.
