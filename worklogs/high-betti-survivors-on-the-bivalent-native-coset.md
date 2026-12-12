# Finite trace tests on a bivalent native sewing coset

For each \(h\ge 1\) fix the bipartite plane cycle with \(h\) plus and \(h\) minus spots, using two parallel turn edges when \(h=1\). Its native registration coset contains \(2^h h!\) elements and has an explicit sphere registration. Exactly \(\mathrm{Cat}(h)\) registrations give spheres. By contrast, for any fixed finite-group Hom trace tests in a common characteristic prime to all the target orders, at least \(2^h h!\exp(-O(h))\) registrations pass all the nonvanishing tests. Almost all those survivors can have first mod-two Betti number at least \(h-O(h/\log h)\), as quantified below. The Betti number here belongs to the *presented group*, not to a presumed closed 3-manifold at every registration. [Native coset and its sphere inverse](positive-presentations-and-binary-planar-rotations.md#a-single-permutation-coset-with-one-group-condition)

## The surface behind the presentation

Given a registration \(s\), take one vertex, a loop edge for each plus spot, and a polygon for each positive cycle word of \(s\). Each loop edge has two polygon occurrences, and its interior therefore has a disk neighbourhood. At the sole vertex the link has one plus and one minus germ per generator and one turn arc for each consecutive pair in the polygon words. Sewing merely labels the fixed turn graph's minus spots by the generators paired with them. Thus the link is the original \(2h\)-cycle. The resulting presentation complex \(F_s\) is a closed connected surface with fundamental group \(G_s\). It may be nonorientable. Its Euler genus and first mod-two Betti number are both
\[
                  b=2-\chi(F_s)=h-c(s)+1.
\]
Its rational first Betti number is \(b\) in the orientable case and \(b-1\) in the nonorientable case. The native three-dimensional sphere condition is exactly \(b=0\), by surface classification and the native simply-connected sewing theorem.

For \(h\ge2\) the list \(x_1,\,x_1x_2,\,x_2x_3,\ldots,x_{h-1}x_h,\,x_h\) kills all the generators. Its turn graph is a single cycle: tracing from one endpoint through the pair words advances once along the generator path and the terminal singleton turns return the trace along its other side. For \(h=1\) take the two singleton words \(x_1,x_1\). These give sphere registrations on the specified maps, which have the same labelled and rooted cyclic contour once an initial turn germ and direction are chosen. The sphere registrations correspond exactly to noncrossing perfect matchings of the alternating \(2h\) spots. A chord pairs opposite signs, and the two shores of each properly embedded chord determine the two port identifications uniquely. Conversely a spherical presentation cut at its sole vertex gives this disk chord system. This is the all-bivalent case of [the disk-sheet removal formula](removing-all-bivalent-generators-from-native-sphere-sewings.md).

## Counting all small genera on the fixed contour

For \(0\le B\le h\) the number of registrations with \(b\le B\) is at most
\[
                             C^h h^B
\]
with an absolute \(C\). To see this for \(b>0\), delete the \(c(s)-1=h-b\) primal edges crossed by a spanning tree of the dual graph. Deleting a tree edge joins two disk faces into one disk face, with all boundary identifications read on its parameter polygon. What remains is a one-vertex, one-face map of Euler genus \(b\), with exactly \(b\) loop edges. Fix a root germ and an orientation of the vertex disk of this map. Pair its \(2b\) cyclically ordered germs and record a possible twist on each edge. This uses at most \((2b-1)!!\,2^b\) choices, including nonorientable surfaces.

Inside its unique parameter face the deleted edges are disjoint chords. Distribute their \(2(h-b)\) ends in order among the \(2b\) corners. Weak compositions give at most \(2^{2h}\) distributions. There are at most \(4^{h-b}\) noncrossing matchings of the ends. This reconstructs the whole surface map. The original root, the local orientation and the identification of its sole vertex contour with the prescribed cycle have \(O(h)\) choices: an oriented circle map is determined by one germ image. Allowing two choices on each physical edge for the native port correspondence still costs only \(2^h\). All these descriptions may overcount a map owing to the choice of tree. Since \((2b-1)!!\le(2h)^b\), summing over \(b\le B\) gives the claim. For \(b=0\) use the Catalan count directly. This argument does not assume that deleting \(b\) edges makes the original contour matching noncrossing.

## Comparison with a finite trace filter

Here are the support hypotheses explicitly. Fix a finite group \(Q\) and a prime \(p\) not dividing \(q=|Q|\), and take a positive integer \(a\) with \(aq=1\bmod p\). Let \(V\) have basis the height assignments to the \(m=2h\) turn edges, using heights in \(Q\times[a]\). For each assignment \(X\) of group images to the plus generators, multiply the first coordinate of the height at edge \(e\) on the right by the image at the plus end of \(e\), keeping the second coordinate. Let \(T\) be the sum of these permutation operators. Permute slots by \(P_s\), so an old height at \(e\) moves to \(s(e)\). The diagonal entries of \(P_sT\) then require the height recursion along the cyclic words. A satisfied word contributes exactly \(aq\) initial heights and an unsatisfied one contributes none. Thus
\[
            \operatorname{tr}(P_sT)=(aq)^{c(s)}
                 |\operatorname{Hom}(G_s,Q)|
                 =|\operatorname{Hom}(G_s,Q)|\pmod p.
\]

Let \(s_0\) be a sphere registration, and \(H\) the centralizer of the plus rotation. The matrix with entries \(\operatorname{tr}(P_{u^{-1}vs_0}T)\) for \(u,v\in H\) has rank at most \((aq)^{2m}\) over \(\mathbb F_p\): pair the matrices \(P_{u}^{-1}\) and \(P_vP_{s_0}T\) by the trace pairing. All diagonal entries are one. The directed support bound gives at least \(|H|^2/(aq)^{2m}\) nonzero ordered pairs. Each coset element is read by exactly \(|H|\) such pairs. For finitely many targets in that same characteristic take their direct product, since Hom counts multiply. This yields at least \(2^h h!/A^h\) surviving registrations for a constant \(A\) depending on the test. [Diagonal-to-support estimate](cross-sewing-registered-pieces-with-full-cycle-tests.md#determinants-and-the-diagonal-estimate)

By the small-genus estimate and \(h!\ge(h/e)^h\), take \(B=\lfloor h-Kh/\log h\rfloor\) with natural logarithms. For a sufficiently large constant \(K\) depending on the fixed tests the proportion of their survivors with \(b\le B\) is at most \(e^{-h}\) for all sufficiently large \(h\). Their nonvanishing extent can thus coexist with a Catalan-sized sphere stock even on one explicit geometric map with a sphere diagonal. Positive rational Betti number close to \(h\) is typical within these certified survivors. For a general map the fundamental group and the planarity of its compressed blue boundary still require their own justification.

## A factorial stock agreeing even on the exact residues

There is a stronger explicit family for every finite collection of tests \((Q_i,p_i)\) with \(p_i\nmid|Q_i|\). The characteristics need not coincide. Take any odd \(h\ge3\) such that \(p_i-1\) divides \(h-1\) for every test. There are exactly
\[
                           \frac{2(h-1)!}{h+1}
\]
registrations in the following oriented two-face subclass. Every one has \(b_1(G_s;\mathbb Q)=h-1\), and its number of homomorphisms to each \(Q_i\) is **one modulo \(p_i\)**, the value for the trivial group.

Label the germs around the vertex by \(+j,-j\) in that order for \(j\in\mathbb Z/h\). Write \(r(j)=j+1\) and name the turn edges \(U_j=(+j,-j)\), \(V_j=(+(j+1),-j)\). Pair \(-\pi(i)\) to \(+i\) for \(\pi\in S_h\), taking the port correspondence that sends \(U\) to \(U\) and \(V\) to \(V\). The successors on the two turn-edge lists are \(\pi^{-1}\) and \(r^{-1}\pi^{-1}\). There is exactly one occurrence in each family for every presentation generator. Orient the \(U\) polygons in their word directions and the \(V\) polygons oppositely. Every paired generator edge then has opposite induced boundary orientations, so \(F_s\) is orientable. Exactly two polygons occur when \(\pi\) and \(r\pi\) are both full. For odd \(h\), their number is \(2(h-1)!/(h+1)\). Different \(\pi\) give different sewings on these fixed germs. These surfaces have Euler characteristic \(3-h\), hence orientable genus \(t=(h-1)/2\). [Zagier, Application 3](https://people.mpim-bonn.mpg.de/zagier/files/tex/CyclesOfElemsSymmGroups/fulltext.pdf)

For \(q=|Q|\), the surface-group formula is
\[
       |\operatorname{Hom}(\pi_1\Sigma_t,Q)|
            =q^{2t-1}\sum_{\chi\in\operatorname{Irr}(Q)}
                                    \chi(1)^{2-2t}.
\]
Each irreducible complex degree divides \(q\), so all denominators are units modulo \(p\). If \(p-1\mid 2t\), Fermat's theorem and \(\sum_\chi\chi(1)^2=q\) give the residue \(q^{-1}\sum_\chi\chi(1)^2=1\). Taking \(h-1\) to be any positive multiple of \(2\prod_i(p_i-1)\) supplies infinitely many such fixed maps. The count is of distinct native registrations; this family presents a single surface-group isomorphism type at each \(h\). [Mednykh’s surface-group formula, Theorem 1.1](https://www.math.ucdavis.edu/~mulase/texfiles/surface.pdf) · [Frobenius’ character-degree divisibility theorem](https://www.cambridge.org/core/journals/nagoya-mathematical-journal/article/on-the-degrees-of-irreducible-representations-of-a-finite-group/A52E874D8330E26EBF6FE070FC0D1F12)

On the sphere registration \(c(s_0)=h+1\), and on this explicit subclass \(c(s)=2\) and \(\dim H_1(G_s;\mathbb F_p)=h-1\) in every characteristic. The difference \(c(s_0)-c(s)\) therefore equals the Betti number throughout the factorial family. A direct check enumerates the two-face stocks through \(h=9\) and evaluates the actual two native words against \(S_3\) and the dihedral group of order eight for \(h=3,5\). [Reproducible verification](verify_bivalent_high_betti_sewings.py)
