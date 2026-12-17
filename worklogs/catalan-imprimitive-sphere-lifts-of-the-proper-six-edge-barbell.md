# Catalan imprimitive sphere lifts of a fixed proper barbell

In degree \(d=2m\), the six-edge barbell has at least \(\operatorname{Cat}_m/m\) conjugacy classes of sphere-producing subgroups. For \(m\ge2\) their actions preserve two blocks of size \(m\). Allowing a second bank of optional transpositions gives at least
\[
 \frac{1}{2m}\sum_{s=0}^{\lfloor m/3\rfloor}
          \binom{\lfloor m/3\rfloor}{s}\operatorname{Cat}_{m-3s}
 \ \ge\ \frac{\operatorname{Cat}_m}{2m}
                  (65/64)^{\lfloor m/3\rfloor}.
\]
The native unmarked triangulations have exactly \(24m\) tetrahedra. Each unmarked triangulation accounts for at most 576 subgroup conjugacy classes in this construction. These counts are exponential in \(m\). [Base barbell](proper-normally-generating-folds-and-the-small-barbell.md#a-sphere-with-a-proper-immersed-image) · [Coset pullback theorem](pulling-a-normally-generating-plane-edge-map-back-to-schreier-actions.md)

## The actual three faces

The six directed edges of the plane bipartite barbell, numbered from zero, project to \((a,b,c,a,c,b)\) in a target of three parallel edges. Take \(b\) as the tree edge. The gate rotations are \(p=(012)(345)\) and \(b_\mathrm{rot}=(01)(23)(45)\), with mate pairs \((03)(15)(24)\). A forward face step traverses \(i\), returns across \(b_\mathrm{rot}^{-1}(i)\), then continues at \(p b_\mathrm{rot}^{-1}(i)\). The three forward lists are \((0,2,4,3),(1),(5)\). Put
\[
 x=ab^{-1},\qquad y=cb^{-1},\qquad g=ca^{-1}=yx^{-1},\qquad z=gyg^{-1}.
\]
The first list reads \(x g y g^{-1}=xz\), the left digon reads \(x^{-1}\) and the right digon reads \(y^{-1}\) based at the far end of \(g\). Thus the based face words are \(xz,x^{-1},z^{-1}\). The full immersed subgroup is \(L=\langle x,z\rangle\), a free group of rank two with infinite index in \(F(x,y)\).

## Exact test when the first permutation is a full cycle

Use the right action of words, reading the leftmost letter first. In formulas for functions use ordinary composition with the rightmost function applied first. Let \(X(i)=i+1\pmod d\) read \(x\), and let \(Y\) read \(y\). Set
\[
 T=X^{-1}\circ Y,\qquad
 Z=Y^{-1}\circ X\circ Y\circ X^{-1}\circ Y=T^{-1}\circ X\circ T^2.
\]
Then \(Z\) reads \(z\), and \(T\circ Z=Y\circ T\). Since \(x\in L\), its action makes the lifted barbell connected. The lifted genus is zero exactly when
\[
                     c(Z)+c(Z\circ X)=d+1 ,
\]
where \(c\) counts cycles, fixed positions included. This is the noncrossing-permutation equality: the cycles of \(Z\) give a noncrossing partition in the numerical order, and run **backwards** in that order. For example the one-block solution is \(Z=X^{-1}\). [Noncrossing permutation criterion](minimal-transposition-tours-on-a-shared-positive-packet-clock.md)

When this test passes the native group has the exact presentation
\[
              \big\langle h_i\ (0\le i<d)\ \big|\
                     h_{Z(i)}=h_i h_{T(i)}\ (0\le i<d)\big\rangle.       \tag{1}
\]
Indeed collapse a spanning path in the \(x\)-circle of the target cover. Its remaining edge dies by the \(x^d\) return, leaving one generator \(h_i\) on the \(y\)-step starting at \(i\). The path for \(z\) starting at \(i\) successively reads \(y,x^{-1},y,x,y^{-1}\). With the \(x\)-edges gauged it reads \(h_i h_{T(i)}h_{Z(i)}^{-1}\). Closing it with the paths in the \(x\)-circle gives a loop in \(K\cap L\), for \(K\) the sheet stabilizer. These are all the required relations: the Schreier graph of the free basis \(x,z\) of \(L\) has the same spanning \(x\)-path and one remaining \(z\)-edge per sheet. Its image contributes precisely \(x^d\) and the displayed rows. In particular all products of the heights around \(Y\)-cycles are already trivial by telescoping (1) around \(Z\)-cycles.

## Isolated moved sites

Write \(S=\operatorname{supp}(Y)\). Suppose \(S\cap X(S)=\varnothing\). The two permutations \(Y\) and \(X\circ Y\circ X^{-1}\) have disjoint supports. Hence \(Z=X\circ Y\circ X^{-1}\), and the planarity test is exactly that \(Y\) be reverse noncrossing. In (1) each fixed point \(i\) of \(Z\) kills \(h_{T(i)}\). This kills every height at a fixed point of \(Y\) because \(T\) conjugates \(Z\) to \(Y\). In every other row, both \(i\) and \(Z(i)\) lie in \(X(S)\), where the heights have just died. These rows kill all remaining heights at \(T(i)\in S\). This proves actual triviality of the native group.

For the first family let \(Y(2j)=2\eta(j)\) for a reverse noncrossing permutation \(\eta\) of \(m\) positions and let \(Y\) fix the odds. There are \(\operatorname{Cat}_m\) such choices, and \(X,Y\) preserve the partition into even and odd sets. Any conjugacy between two displayed actions centralizes the displayed full cycle \(X\), hence is a numerical rotation. A nonidentity \(Y\) in this family can only be taken to another member by an even rotation. Its multiplicity is at most \(m\), and the identity contributes one class.

For the enriched family take \(\lfloor m/3\rfloor\) disjoint successive triples of even positions. Whenever \(\eta\) fixes all three in a triple, optionally swap the two odds in its two internal gaps. This preserves parity and disjointness of \(S,X(S)\). The new chord encloses just one fixed even position, so preserves noncrossing independently of all choices in the other triples. Given a set of \(s\) chosen triples there are exactly \(\operatorname{Cat}_{m-3s}\) reverse noncrossing permutations on the remaining evens. The even restrictions and the odd transpositions read back the choices. Each ratio \(\operatorname{Cat}_{j-1}/\operatorname{Cat}_j\) is at least \(1/4\). The binomial theorem gives the lower bound stated above. For this family every conjugacy class has multiplicity at most \(2m\).

## Direct recovery and checks

Form the actual native four-colour table \((1,\rho',p',b')\) of the lifted edge registration, one black and one white tetrahedron for each of the \(6d\) source edges. All its links are spheres by the plane tests and (1). An uncoloured triangulation in this family has at most \(24\) compatible global vertex colourings: specifying the four colours on one tetrahedron determines the fourth colour across each subsequent glued face. Its connected bipartite dual has two shore readings. Once colours and shores are chosen the colour-zero matching identifies white with black indices, so the other three permutations and the directed paired source are read up to simultaneous relabelling. A projection of the connected lifted source to the fixed oriented six-edge barbell is determined by the image of one dart, with at most 12 possibilities. It commutes with edge reversal and vertex rotation, which together reach all darts. For a genuine projected cover the mate pairs then recover the induced target cover over the fixed three-edge graph. Its subgroup conjugacy class is determined. This proves the uniform \(48\cdot12\) bound without decorating each crossing.

There is also a direct upper bound for limited overlap in this full-cycle test. If \(t=|S\cap X(S)|\), then \(Z\) is the conjugate of \(X\circ Y\circ X^{-1}\) by \(Y^{-1}\). Only its values on \(X(S)\) are needed to carry out that conjugation. On this set at most \(t\) arrows of \(Y^{-1}\) move. Complete their partial injection to a permutation by closing each path into a cycle and retaining the existing cycles, fixing all other points. Its transposition length is at most \(t\). Thus from a choice of one of the \(\operatorname{Cat}_d\) permitted numbered \(Z\)'s and at most \(t\) transpositions one can undo the conjugation and recover \(Y\). This gives \(\operatorname{Cat}_d\sum_{j=0}^t\binom d2^j\) as an upper bound on the number of passing full-cycle inputs with overlap at most \(t\).

The [verifier](verify_imprimitive_barbell_lifts.py) builds every lifted rotation and reads the \(y\)-height occurrences along each \(z\)-step. It checks all enriched inputs through \(m=8\), with 1,516 at the last size. With Regina 7.4 it checks validity, closure and sphere recognition for every distinct unmarked signature through \(m=6\). The respective numbers of signatures are \(1,2,3,6,11,27\).
