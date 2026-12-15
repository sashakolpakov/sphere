# Exact sphere count for the block actions selected by the small census

The black anchor with the most successful imprimitive registrations at eight and nine sites in the [composite census](small-composite-tree-action-census.md) has one nontrivial red return, a full cycle on one block. In arbitrary block and fibre degrees the following sum counts the actual sphere-producing transports above the identity registration of the base star. The [branch-graph equivalence](small-composite-tree-action-census.md#why-the-single-ramified-star-count-is-independent-of-the-parent) extends the same count to every spherical registration of this base star, for a fixed choice of its distinguished red return.

Let \(d\ge2\) be the number of blocks and \(b\ge2\) their size, so the output has \(2db\) tetrahedra. Put \(S=(1\,\ldots\,b)\) and let \(\mathrm{NC}(S)\) be the permutations whose cycles are noncrossing and read in this cyclic order. The number of successful **labelled** transports is
\[
 H(d,b)=\sum_{x,y\in\mathrm{NC}(S)}
       \ \prod_{D\ \mathrm{cycle\ of}\ x^{-1}y}
       \frac{1}{|D|}\binom{(d-1)|D|}{|D|-1}.
\]
The candidate pool has size \((b!)^d\). For instance \(H(3,3)=69\) out of 216, \(H(3,4)=1114\) out of 13,824, and \(H(4,3)=137\) out of 1296. This formula gives \(H(2,b)=\operatorname{Cat}_b^2\) and \(H(d,2)=2d\). The cycles of \(x^{-1}y\) specify exactly where the choices of fibre permutations remain independent.

## Two noncrossing endpoint permutations

Write sites \((j,i)\) with \(0\le j<d\), \(1\le i\le b\). Use the two-tree rows \((R,TV,1,T)\). Choose \(R=S\) on level 0 and the identity elsewhere, \(V(j,i)=(j+1\bmod d,i)\), and \(T(j,i)=(j,\sigma_j i)\) with arbitrary \(\sigma_j\in S_b\). The black incidence tree has one red hub meeting all \(b\) blue vertices. The other red vertices are leaves. On the white shore the \(TVT^{-1}\)-cycles also meet level 0 exactly once each, so the white shore is a tree for every \(T\).

Set \(m=d-1,\ x=\sigma_0,\ L_0=1,\ L_j=\sigma_j\cdots\sigma_1,\ \gamma=L_m,\ y=x\gamma\). The \(023\) link on level 0 has the three rows \(S,1,x\). Its Euler formula gives the necessary condition \(c(x)+c(xS^{-1})=b+1\), or \(x\in\mathrm{NC}(S)\). The \(012\) link has rows \(R,TV,1\). Each cycle of \(TV\) passes through level 0, and the return there is \(y\). Removing all other sites from the associated bipartite map deletes leaves of its \(R\)-stars. The remaining map has rotations \(S,y^{-1}\), so the second necessary condition is \(y\in\mathrm{NC}(S)\).

Use the [four-family positive presentation](positive-cycle-presentations-on-tree-shore-maps.md). On level 0 the families for \(T,TR^{-1}\) give the cycle words for \(x,xS^{-1}\). These alone kill every level-0 letter when \(x\) is noncrossing: their oriented polygon surface has one vertex because the relative product is a full cycle, and genus zero by the displayed cycle equality. On the remaining levels the two families coincide. Rename the level-\(j\) letter with old position \(L_j i\) by \(a_{j,i}\), and set \(z_i=a_{1,i}\cdots a_{m,i}\). Define
\[
 \tau_j=L_{j-1}^{-1}\sigma_jL_{j-1},\qquad
 \tau_1\cdots\tau_m=\gamma .
\]
The remaining within-level words are the cycles of \(\tau_j\) in letters \(a_{j,i}\). In a \(TV\) cycle, starting on level 0 with \(i\) reads the successive letters \(a_{1,i},\ldots,a_{m,i}\) and returns to level 0 at \(yi\). In a \(TVR^{-1}\) cycle the index for those letters is \(S^{-1}i\), and the return is \(yS^{-1}i\). The two cross-level families therefore read the cycles of \(y,S^{-1}y\) in the \(z_i\). Under the second noncrossing condition these two families normally generate the free group on the formal letters \(z_i\), by the same one-vertex surface argument. Substituting their actual words is valid under any homomorphism. Thus they impose precisely \(z_i=1\) for each \(i\).

## The remaining group

Attach one polygon for each cycle of each \(\tau_j\), and one polygon with boundary \(a_{1,i}\cdots a_{m,i}\) for each \(i\). Reverse the orientations of the first polygons and glue the two occurrences of each side. This is a disjoint union of oriented closed surfaces, with
\[
 E=mb,\qquad F=b+\sum_{j=1}^m c(\tau_j),\qquad V=c(\gamma).
\]
For the last equality, the tail of side \(a_{j,i}\) meets the head of \(a_{j,\tau_j^{-1}i}\) in the reversed level polygon. Moving through the next level in the transversal polygon and following all \(m\) corners consequently reads \(\tau_m^{-1}\cdots\tau_1^{-1}\) up to cyclic shift. The number \(o\) of surface components is the number of joint orbits of the \(\tau_j\). Identifying all polygon vertices to one gives exactly the remaining group presentation. Its group is the free product of the surface groups with a free group of rank \(c(\gamma)-o\), as is seen by attaching tree arcs between the identified vertices.

Write \(|q|=b-c(q)\) for transposition length. The group is trivial exactly when
\[
                         \sum_j|\tau_j|=|\gamma|.
\]
In detail, let \(g\) denote the sum of the surface genera. The excess on the left above \(|\gamma|\) equals \(2g+2(c(\gamma)-o)\) by Euler's formula; both summands are nonnegative. By the [truncated group criterion for the two-tree table](positive-cycle-presentations-on-tree-shore-maps.md), triviality here is equivalent to the original triangulation being a sphere. This proves sufficiency as well as necessity.

For fixed \(x,y\), the remaining choices are precisely minimal ordered \(m\)-factorizations of \(\gamma=x^{-1}y\). Minimality forces each factor to preserve each cycle of \(\gamma\), since along a minimal path of transpositions cycles only merge. On a cycle of length \(q\) these factorizations are multichains in the noncrossing partition lattice, counted by \(\binom{mq}{q-1}/q\). Multiplying over cycles proves the formula. The two changes of variables are reversible, since \(L_j=L_{j-1}\tau_j\). [Minimal-factorization enumeration and reference](small-composite-tree-action-census.md)

## Growth and verification

The term for a cycle of length \(q\) is at most \(\binom{mq}{q}\le(\mathrm e m)^q\). Therefore, uniformly in both parameters,
\[
         H(d,b)\le [16\,\mathrm e(d-1)]^b,\qquad
         \frac{\log H(d,b)}{db}\le\frac{\log(16\,\mathrm e(d-1))}{d}.
\]
The high raw number of transports in this star family thus has an exponential sphere count in total size even if the parameters vary. A fixed black tree has at most \(db\) simultaneous sheet relabellings commuting with its rotations, so dividing out labels cannot cause a superexponential gain or loss here.

The [verifier](verify_single_ramified_star_formula.py) compares the three algebraic conditions with Regina's sphere recognition for every transport in eight specified \((d,b)\) pairs, including \((4,3)\). The \(b=2\) specialization agrees also with the independent [regular-fibre branch-cycle calculation](regular-tree-fibres-and-the-unknot-count.md).
