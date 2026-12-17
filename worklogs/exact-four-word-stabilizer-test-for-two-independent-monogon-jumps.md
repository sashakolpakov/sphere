# An exact four-word stabilizer test for two independent monogon jumps

Take arbitrary permutations \(A,B\) and an involution \(n\) of \(k\) letters, together transitive. Regard them as the images of generators of \(J=F(A,B)*C_2(n)\), using path products from left to right. Put
\[
 U=B^{-1}A^{-1}B,\qquad V=A^{-1}BA,\qquad W=UnV .
\]
There is a fixed imprimitive construction of size \(O(k)\) whose full native stabilizer quotient is precisely the stabilizer of a letter in \(J\) modulo all transported first returns of
\[
                         n,\quad A,\quad B,\quad [W,n].
\]
It puts no cycle-length condition on \(W\) or on the modular cusp. In particular, any transitive triple passing this four-word test already gives a sphere. At fixed \(k\), quotienting inputs by simultaneous conjugacy loses at most a polynomial number of readings per unmarked output under the fixed cubic transfer. Thus a superexponential stock passing this test would suffice on its own.

## Why the test gives the full native group

Use the fixed 18-dart comb of the [monogon construction](factorial-monogon-pairings-with-a-full-modular-contour.md) and its two-component 36-site seed. Pair monogons of types zero and one by an arbitrary copy permutation \(p\), and types two and three by an independent \(q\). Their opposite directions use inverses. Use the copy involution \(n\) on outer-face crossings and phase five, i.e. slot \(i\) goes to slot \(5-i\) on the face of length 14. In the symbolic voltage group \(J=F(p,q)*C_2(n)\), set \(A=p^{-1}n\) and \(B=q^{-1}n\). This is an invertible basis change, with \(p=nA^{-1},q=nB^{-1}\).

Let \(H\) be the 36-site seed stabilizer in the free group of the [original six words](two-puncture-torus-returns-in-the-four-involution-cubic-action.md). Based path voltages give an epimorphism \(H\to J\). Form \(H_*\) by killing each original peripheral return of identity voltage and the square of each return with voltage conjugate to \(n\). These are genuine relations in every induced lift: in the latter case a return or its square closes at each sheet, and all transports are included. The map \(H_*\to J\) is an isomorphism. The following finite certificate verifies the only presentation computation in that assertion.

1. Contract a spanning tree on the 36 sites of the three-arrow Schreier graph. Its rank is \(3\cdot36-36+1=73\). Independently keep the reduced path voltages of these closed paths. Folding their loops at the root leaves root loops labelled \(n,p,q\). This certifies surjectivity already on \(H\).
2. Write the rows defining \(H_*\) in the 73 symbols. At every step freely and cyclically reduce, discard duplicate rows up to inversion and rotation, and use a row containing some generator just once to eliminate that generator. Seventy eliminations leave three generators and just one row, the square of one of them. Thus \(H_*\) and \(J\) are abstractly isomorphic.
3. An epimorphism between these two groups is an isomorphism. For completeness \(C_2*F_2\) is residually finite: trace the finite reduced path of a nonidentity word in its regular action, complete the partial free-generator injections on the retained vertices to permutations, and complete the involution by matching existing pairs and fixing remaining sites. The word still moves its initial site. A finitely generated residually finite group is Hopfian. Indeed preimage under a surjective endomorphism permutes the finite collection of subgroups of any fixed index; an element of its kernel therefore lies in every finite-index subgroup.

The [certificate](verify_comb_voltage_presentation.py) performs the same elimination and surjectivity test for all 42 outer phases and monogon pairings on this comb. At phase five in the specified pairing it checks that the remaining nonidentity voltages, up to inversion and cyclic conjugation, are exactly the four words displayed above. Consequently the covering stabilizer maps isomorphically, after the already universal fillings, to the letter stabilizer of \(J\). The remaining first-return relations on both sides correspond by taking the same orbit of each base voltage on the copy set. This proves equality of the residual groups. The certificate also compares the smaller and native presentations directly on transitive substitutions.

For counting, a map from a transitive named action to the fixed 36-site action is determined by the image of one site. Its fibre over the chosen basepoint carries the recovered \(J\)-action because based loops generate \(J\). The original cubic and colour transfers have bounded or polynomial forgetting costs. This also explains why splitting the long cusp does not invalidate the four-word sphere transfer.

## The exact square relations at a tree

Let \(f\) be the number of fixed sites of \(n\). After the three singleton families are filled, the group is free of rank
\[
                     2k+1-c(A)-c(B)-c(n).
\]
Indeed the three cycle families separately bound disjoint generator polygons before their sites are identified; equivalently, each filled polygon can be replaced by a star on its sites. The first returns of the last word follow two involutions, \(n\) and \(WnW^{-1}\). Their superposition consists of paths and even alternating polygons. Path returns retrace, since each terminating reflection is already trivial at its fixed site. Each polygon supplies at most one relation up to reversal. There are at most \((k-f)/2\) polygons. Finite abelianization therefore requires \(c(A)+c(B)\ge k+1\).

If \(A,B\) alone act transitively, the incidence graph of their cycles has \(k\) edges and \(c(A)+c(B)\) vertices. Equality is forced, so it is a tree. The polygon bound is then attained: every nonfixed transposition of \(n\) is paired with an identical one from \(WnW^{-1}\), and the remaining sites are fixed on both sides. In particular \(nW=Wn\) as permutations. For such a tree and commuting images, write \(x_i\) for the oriented \(n\)-arrow at site \(i\), with \(x_{in}=x_i^{-1}\) and \(x_i=1\) at a fixed site. Contracting the two-colour tree makes all \(A,B\) transports trivial, so the two paths for \(Wn=nW\) give precisely
\[
                       x_{iU}\,x_{iW}=x_i\,x_{(in)U}
                       \qquad(i\text{ any site}).
\]
This balanced square presentation is exact; one unoriented row per transposition suffices. With \(n\) fixed-point-free it always has a \(C_2\) quotient by sending every generator to the same nontrivial involution. If its group is exactly \(C_2\), the index-two kernel transfer gives a sphere with constant size overhead. The unrestricted four-word criterion also includes disconnected two-colour incidence graphs.

The [rooted tree census](rooted-tree-square-census-for-the-four-letter-test.md) now reaches twelve copies. The relative-group verifier also compares 71 transitive lifts directly to their original six-word presentations, including 18 with trivial simplifications.
