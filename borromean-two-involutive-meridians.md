# Two involutive Borromean meridians

Give the three Borromean components cone orders \(r,2,2\), where \(r\ge2\). Let \(G_r\) be their orbifold group and \(Y_H\) the underlying manifold of the connected cover associated to \(H\). For every field \(F\), every real \(Q\ge n\), and an absolute \(C\) independent of \(r\),
\[
                  \sum_{[G_r:H]=n} Q^{-b_1(Y_H;F)}
                                  \ \le\ e^{Cn}.
\]
The sum counts actual subgroups. Consequently at most \(e^{Cn}(n+1)^k\) of the based covers have first Betti number at most \(k\). In the order-four Borromean group this applies whenever two specified meridians have all cycle lengths one or two, with unrestricted order-four branching on the third component. Supports and permutation-index excess may be linear in \(n\).

## The normal cyclic subgroup

Use meridians \(a,b,c\), with \(a^r=b^2=c^2=1\). The link relations are
\[
        [a,[c,b^{-1}]]=[b,[a,c^{-1}]]=[c,[b,a^{-1}]]=1 .
\]
Any two imply the third and \([x,y]=xyx^{-1}y^{-1}\). Since \(b,c\) are involutions, the first says \(a\) commutes with \(t=(cb)^2\). Both \(b,c\) invert \(t\), so \(T=\langle t\rangle\) is normal cyclic. It is infinite, since setting \(a=1\) gives the two-component unlink group with these orders, \(C_2*C_2\), where \(t\) has infinite order. [Ben Aribi–Friedl–Herrmann, presentation and meridian–longitude words](https://aif.centre-mersenne.org/item/10.5802/aif.3509.pdf#page=26)

In \(W_r=G_r/T\) the involutions \(b,c\) commute. The third link relation becomes \([c,a^{-1}ba]=1\), since \([b,a^{-1}]=ba^{-1}ba\). The first is automatic and the second follows from the other two. Thus
\[
             W_r=\langle a,b,c\mid a^r=b^2=c^2=1,\
                                 [b,c]=[c,a^{-1}ba]=1\rangle .
\]
Put \(b_i=a^iba^{-i}, c_i=a^ica^{-i}\) for \(i\bmod r\). The kernel of the split projection onto \(C_r=\langle a\rangle\) has precisely their involution relations and \([c_i,b_i]=[c_i,b_{i-1}]=1\). Indeed the group on these generators with these relations admits cyclic shift of the indices. Its semidirect product by the shift has the displayed presentation after eliminating the extra conjugates.

The commuting pairs form the edges of a \(2r\)-cycle. This right-angled Coxeter group is the reflection group of a regular right-angled \(2r\)-gon, hyperbolic for \(r\ge3\) and Euclidean for \(r=2\). Rotation by two sides induces the prescribed shift. It meets the reflection group trivially since it preserves the fundamental chamber, whose stabilizer in the reflection group is trivial. Hence \(W_r\) is the plane orbifold group of a compact mirrored disk with one interior cone of order \(r\) and two mirror corners of order two. Its underlying triangulation adapted to these three points has bounded size independently of \(r\). At \(r=4\) this is the [right-angled octagon quotient](borromean-fuchsian-spheres.md#the-quotient-and-its-local-meaning).

Thurston describes the corresponding three-dimensional Seifert geometry by cutting the labelled Borromean orbifold along a Euclidean pillowcase. When two component orders are two, the Seifert fibrations on its two pieces agree. The subgroup estimate here uses the normal cyclic subgroup explicitly and is uniform in the remaining order. [Thurston, §13.6](https://people.math.osu.edu/davis.12/courses/8800/Thurston13.pdf#page=42)

## Covers of the quotient and lifts

In a transitive degree-\(n\) action of \(G_r\), the \(T\)-orbits all have size \(f\). Their \(d=n/f\) blocks form a transitive \(W_r\)-set. If \(A\le W_r\) stabilizes the marked block, then the marked sheet stabilizer \(H\) maps onto \(A\): a power of \(t\) corrects the sheet within its block. Write \(S_A\) for the underlying compact surface of the connected base cover. The composite \(H\to A\to\pi_1(S_A)\) is surjective. Rational characters pulled back via this map kill every finite local isotropy element. Killing the images of these local groups gives the fundamental group of \(Y_H\). Hence
\[
                   b_1(Y_H;F)\ \ge\ b_1(Y_H;\mathbb Q)
                                    \ \ge\ b_1(S_A;\mathbb Q).
\]
The proof uses the group extension and the underlying-space quotient directly.

If the capped Euler genus of \(S_A\) is \(s\), the possible unbased \(d\)-sheet \(W_r\)-actions number at most \(e^{C_0 d}d^s\). The surface counting constant depends only on the bounded size of the marked triangulation, since the tree–cotree encoding retains the base types of all edges. Also \(s\le b_1(S_A;\mathbb Q)+1\). In cyclic coordinates on each \(T\)-orbit the three generators induce maps \(j\mapsto\pm j+u\) between their prescribed blocks, so lifts cost at most \((2f)^{3d}\le e^{C_1n}\). Mark one sheet, sum over \(f\mid n\) and \(s=O(d)\), and absorb the extra factor \(d\) allowed by \(s\le b_1(Y_H;F)+1\). This proves the reciprocal sum and its Betti cutoff by taking \(Q=n+1\). [Surface counting estimate including mirrors and boundary](seifert-orbifold-cover-count.md#counting-base-covers)

At \(r=4\) these based actions correspond exactly to the actual \(B_{4,4,4}\)-subgroups on whose cosets \(b^2,c^2\) act trivially. Their underlying manifolds coincide because the same ordinary exterior covers are completed with the same local degrees. In a natural \(A_n\)- or \(S_n\)-action for \(n\ge5\), \(T\) has trivial image as a cyclic normal subgroup. Thus the two meridian involutions must commute and the action factors through \(W_r\). The counting proof also includes nonprimitive actions on which \(t\) survives.

The [explicit natural sphere covers](borromean-fuchsian-spheres.md) at \(r=4\) have linear supports for all three meridians, linearly many meridian four-cycles, and linear permutation-index excess. The estimate proved here is an upper bound for the whole displayed profile of that construction. The exponential lower count for spheres and upper count for rational homology spheres therefore agree on the exponential scale. The separate pillowcase assembly extends the bound to the case where two components have meridian four-cycles. [The estimate with just one involutive meridian](borromean-one-involutive-meridian.md)
