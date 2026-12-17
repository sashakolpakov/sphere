# Factorial registered station lists in finite torus-bundle quotients

There are imprimitive regular actions on \(m\) stations with at least \((m-1)!/m\) registered numerical orders up to simultaneous conjugacy. For **every** order the one-vertex presentation obtained by lifting the mother relators, adding the consecutive station comparisons, and adding three short kernel loops is trivial. Its total number of letter occurrences is \(O(m\log m/\log\log m)\). The station comparisons in this statement are explicit words. Realizing them as compatible material relators is a separate requirement for counting sphere triangulations.

## Finite groups and a digit calculation

Take an integer \(l\ge3\), let \(e=(1,0)^t\), and put
\[
 A=\begin{pmatrix}0&-1\\1&l\end{pmatrix},\qquad
 B=\mathbb Z^2\rtimes_A\mathbb Z,\qquad
 G= (\mathbb Z^2/(A^l-I)\mathbb Z^2)\rtimes_A C_l.
\]
The quotient is well-defined since \(A^l\) induces the identity on the indicated lattice quotient. On the regular action the cosets of the translation subgroup give a system of \(l\) blocks. If \(\lambda=(l+\sqrt{l^2-4})/2\), then
\[
 m=|G|=l(\lambda^l+\lambda^{-l}-2),\qquad
 \log m=(l+1)\log l+O(1).
\]
Indeed \(\log(\lambda/l)=O(l^{-2})\). In particular \(l=\Theta(\log m/\log\log m)\).

Write \(x=e\), \(y=Ae\) for the basic translations and \(t\) for the acting generator. A presentation of \(B\) consists of \([x,y]=1\), \(t x t^{-1}=y\), and \(t y t^{-1}=x^{-1}y^l\). Name each positive digit \(x^j\) through \(j=\lfloor(l+2)/2\rfloor\) by successive definitions \(s_{j+1}=s_jx\) starting at \(s_1=x\). The number of generators and the sum of the relator lengths are \(O(l)\).

Every element of \(G\) has a word of length at most \(3l\) in this alphabet and its inverses. Identify the translation quotient with
\[
     \mathbb Z[X,X^{-1}]/(X^2-lX+1,\,X^l-1),
\]
where \(1\) maps to \(e\) and \(X\) to \(Ae\). On the \(l\) coefficients of a cyclic polynomial the relation \(l-X-X^{-1}\) is the integer matrix \(D=lI-P-P^{-1}\), with \(P\) the cyclic coordinate shift. For any integer coefficient vector \(c\) round each coordinate of \(D^{-1}c\) to the nearest integer to obtain \(u\). Then
\[
  d=c-Du,\qquad \|d\|_\infty\le (l+2)/2.
\]
This proves the digit bound in the actual quotient lattice. Reading \(x^{d_0}t x^{d_1}t\cdots x^{d_{l-1}}t\) represents the required translation in \(G\). Append fewer than \(l\) copies of \(t\) to obtain its prescribed time coordinate. The reduction also preserves a large ordinary digit cube: strings on \(0,\ldots,l-3\) have distinct translation values. In fact \(\|Dz\|_\infty\ge(l-2)\|z\|_\infty\) for every real vector by using a coordinate of maximal absolute value.

## The lifted presentation and the station tree

Use the generators of \(B\) as named permutations in the regular \(G\) action and let \(C\) be an arbitrary full cycle on its \(m\) named stations. A role-preserving automorphism of the action is left multiplication by an element of \(G\), for the right regular convention. Thus at least \((m-1)!/m\) choices of the full cycle survive simultaneous conjugacy. Equivalently, fix the full cycle as the numerical clock and conjugate the regular action. The entropy is in the relative position of the two structures.

Take the connected covering of the presentation complex of \(B\) corresponding to \(H=\ker(B\to G)\). Its vertices are the stations. Its oriented edges are the named generator steps at each station, and its cells are the lifted mother relators. Identifying all station vertices gives the usual one-vertex presentation on those edges, with fundamental group \(H*F_{m-1}\). This follows by adding a new cone vertex with one edge to each station, then contracting those edges as a tree.

Choose a root station, open the full \(C\)-cycle there, and for its \(m-1\) tree edges choose words of length at most \(3l\) carrying the first station to the second. Impose the corresponding positive-or-negative edge-path words in the one-vertex presentation. **After these comparisons the group is exactly \(H\).** To verify this, use the paths themselves, concatenated from the root, as the vertex base paths of the fundamental groupoid of the original cover. In the presentation obtained by identifying the vertices, changing each of the \(m-1\) base paths by the appropriate based loop changes the free-factor coordinates. With the concatenated paths the consecutive comparison words are exactly the differences of successive free-factor coordinates. Killing them eliminates the free factor and preserves the based loops at the root. Overlap of the chosen paths is allowed in this algebraic argument.

Here \(H=(A^l-I)\mathbb Z^2\rtimes l\mathbb Z\). Based at the root use the three loops
\[
      t^l,\qquad t^l x t^{-l}x^{-1},\qquad t^l y t^{-l}y^{-1}.
\]
The latter two give the two columns of \(A^l-I\) on the fibre. The three loops generate \(H\), so their attachment makes the group trivial. They cost \(O(l)\) occurrences. The lifted mother presentation and all station comparisons cost \(O(ml)\) in total. The mother and its unmodified covering group are fundamental groups of genuine closed orientable torus bundles, with fibre monodromies \(A\) and \(A^l\) on the respective lattices.

This supplies a sublogarithmic algebraic cost per relative station and a uniform kernel of rank at most three before the final attachments. The quotient complex formed by identifying all station vertices and adding the consecutive words has no established orientable three-manifold thickening respecting the registers. A set of internally vertex-disjoint paths in a fixed host would itself be determined by its edge subset and endpoint marks. The material step has to control turns where paths share the host or use coupled relations giving the same station identifications.

[Exact lattice arithmetic and a literal 48-station lifted-presentation check](verify_torus_bundle_station_digits.py)
