# Closed sphere words inside the primitive inventory

Let \(S_N\) count unlabelled generalized triangulations of \(S^3\) of size \(N\). The all-size test below gives \(\lim S_N^{1/N}\ge10.925\), and inverse radius at least \(10.72\) for the fully flagged one-vertex sphere counts. It uses the full range of one-vertex flag floors through size 19 on which reassembly is exactly linear in unknown primitive components.

## Which word outputs count as primitive

Keep the earlier four-cell collar and the same types of [one-, two- and three-donor templates](joining-any-number-of-spheres-at-a-tree-of-triangles.md). The unary library here includes the [additional certified three-vertex spheres](five-vertex-sphere-templates-for-primitive-reassembly.md) through ten. Let \(H(x)\) count fully flagged one-vertex spheres avoiding every genuine occurrence in this finite library. The rooted cyclic constructions preserve this avoidance condition.

To see this, use the cycle of centre chambers and folded chambers of the [variable-length construction](three-way-folded-seams-and-variable-sphere-words.md). Each donor joins just its own centre by two dual edges. Every chamber on the cycle is an entire class for inseparability under removal of two dual edges: two cuts on the cycle separate any two of its chambers, and removing a donor's two attachments separates it from the whole cycle. This includes the two-chamber cycle with parallel edges. Classes of the old templates have at least three chambers, and the two twin pairs in a genuine four-cell collar are separately inseparable. No such support can meet a cycle chamber. Its support is connected and therefore lies in one donor \(X\).

Remove a putative old support while retaining all its attached wings except the wing containing the cycle. For a four-cell collar take its directed ball on this same side. By the [template cutting proof](joining-any-number-of-spheres-at-a-tree-of-triangles.md), what remains on the support side is a three-vertex ball \(Y\) whose boundary is two embedded triangles. It lies entirely in \(X\); every route out of \(X\) goes by the connected cycle. Closing the raw face of \(X\) preserves the entire inside table of \(Y\). If \(Y\) were all of \(X\), the raw face map would have to cyclically identify its three distinct boundary vertices to one. That closure has fundamental group \(\mathbb Z/3\), since the quotient boundary has one edge and one face of attaching degree three. If \(Y\) is proper, both its exits lead to its complement in \(X\), which is connected because every nonempty complementary component needs at least two of those two exits in the connected even dual. Flattening \(Y\) recovers an actual one-vertex sphere on the other side of the support. This gives a genuine old occurrence already in \(X\). In particular using only \(H\)-donors gives an \(H\)-output.

## The new primitive equation

First include the sphere cycles consisting only of copies of the one-tetrahedron folded ball, with misaligned seams. Their series over **all** flags is
\[
                         C(x)=\frac{12x}{1-2x}.
\]
In the [exact single-edge face identity](cyclic-reassembly-at-a-common-edge-of-sphere-triangulations.md#an-exact-inventory-at-embedded-and-one-edge-faces) these have \(J=0,K=x\), giving \(6x/(1-2x)\) flags on the seams. The other half of the flags belong to the folded self-faces. Each such face contains its own private longitudinal edge and has a side off that edge. Hence it is not a one-edge triangle and this counts each unflagged cycle with its correct total flag weight, including the one-tetrahedron cycle. The cycle chambers have singleton two-cut classes and these are all \(H\)-objects.

Now put any nonempty ordered list of \(H\)-donors at centres, with at least one folded chamber between consecutive centres. Align each seam incident to a centre. At every remaining seam choose either of the two misaligned odd maps. The output has one vertex. A centre with its donor and ensuing gap of at least one folded chamber has series \(b=x^2 H/(1-2x)\). The series of nonempty lists is \(L=b/(1-b)\).

Use any of the three centre roots or six first-blank roots in the [word inverse](two-tetrahedra-per-letter-in-a-folded-sphere-fan.md). When the first gap has at least two folded chambers, a root on its first folded chamber sees one centre and one folded chamber in its two nonself facets. This distinguishes its forward and backward shell facets directly. The twelve flags that put its two self-paired corners in their specified relative order now recover its whole frame. For a first gap of length one both shell neighbours are centres, so the two root cases are distinguishable from the table. Among all lists the subseries with first gap of length at least two is \(2xL\). Thus the nonempty-donor word images have rooted generating function \((9+12x)L\). They are disjoint from the pure cycles because a filled centre has no self-paired facet.

Subtract these two explicitly recognized rooted images from \(H\), and let \(P\) count the remainder. The preceding invariance and the flagged inverses give a formal identity with \(P\) coefficientwise nonnegative:
\[
 H=P+C+(9+12x)L,\qquad L=x^2 H+2xL+x^2 H L .
\]
It is immaterial whether opening a flag in a word would destroy its old word structure. Membership is tested on the rooted output, while \(H\) itself is available for every input.

## Exact positive calibration through size nineteen

Compose the preceding positive equations with the old exact reassembly \(A=R(H)\) for the one-vertex flags. At size \(n\) the new input \(P_n\) first appears with coefficient one. Recover \(P\) through seven using the exact census. In degrees eight through nineteen any term involving two unknown \(P_i\)'s has size at least \(8+8+4=20\): the least binary template costs four, and two filled centres with their separating folded chambers also cost four. Iterating unary constructions never combines two unknown inputs.

Use the triangular transfer matrix \(M\) and the nonnegative residual floors \(p\) of the [finite inversion](inverting-the-finite-primitive-inventory-for-sphere-growth.md), now for the full composed reassembly. The actual unknown vector \(d=(P_8,\ldots,P_{19})\) satisfies \(d\ge0\), \(Md\ge p\). Compute the feasible nonnegative vector
\[
 c_i=\max\{0,\ p_i-\sum_{j<i} M_{ij}c_j\}.
\]
It gives the exact least weighted mass consistent with those constraints at each \(0<t\le0.11\). Indeed on rows with \(c_i=0\) set \(v_i=0\), and on the other rows set \(v_i=1-\sum_{n>i}M_{ni}t^{n-i}v_n\), working backwards. The rational certificate checks that each column's off-diagonal sum at \(0.11\) with these powers is less than one. Hence \(0\le v_i\le1\), and \(\lambda_i=t^iv_i\) satisfies \(M^\top\lambda\le (t^i)_i\), with equality on the support of \(c\). At every row with \(\lambda_i>0\), \((Mc)_i=p_i\). Consequently
\[
       \sum_i d_i t^i\ \ge\ \lambda^\top Md\
       \ge\ \lambda^\top p=\sum_i c_i t^i .
\]
This uses the nonnegative primitive counts themselves as constraints and permits an unused floor at an overfilled size.

Evaluate this pointwise lower estimate for \(P\), iterate the positive equations for \(H\), then use the earlier [combined one-vertex and unrestricted pressure test](infinite-primitive-tail-in-the-sphere-growth-rate.md). All estimates round rationally downwards. The [executable certificate](verify_cyclic_word_primitive_rate.py) uses only the certified stocks. Convergence strictly inside the claimed radius would require the quadratic discriminant test to be at most one. Its violation proves the bounds stated above. The [sphere word padding theorem](two-pillows-for-flagged-sphere-words.md) gives the unrestricted limit over all sizes.

At the indicated rational rates the one-vertex test exits after 48 iterations and the unrestricted test after 89. The unrestricted rational estimate for the discriminant product exceeds 9.45.
