# A mixed direction at the original index

Use the [one-permutation test](one-product-equation-for-each-paired-triple.md) of the flag mother $\Gamma=A_4*_{C_3}S_3$. The restriction that both marks occur at every triple can be imposed on every one-vertex sphere input **without increasing its size**.

Use the following coefficients for the test. Start with the rotation of the complete graph on four vertices at Euler equality. Replace a vertex by three vertices joined in a triangle, inheriting the cyclic order of its three external darts, keeping Euler equality. Repeat until there are $2g$ vertices. Call the rotation $W$, and let $J'$ pair darts across edges. Choose one $a$ and one $b$ on each edge, with both marks present at every vertex. The coefficients are now fixed.

Vary only the bijection $\pi$ between the $g$ triples with two $a$ marks and the $g$ with two $b$ marks. The involution $J$ pairing the triples reverses their cyclic orders and exchanges marks. On the $a$ darts require $Q=JJ'$ to have $g$ cycles. Use one letter per cycle. At the two-$a$ triple $(i,j,k)$ in $a,a,b$ order, impose
$$
                           s_{[i]}s_{[j]}=s_{[kJ]} .
$$
Let $B_g^*$ be the maximum number of $\pi$ passing this cycle test and presenting the trivial group on the letters, over the specified fixed coefficients.

**Theorem.** With $g=N+1$ there is an absolute constant $C$ such that
$$
 \frac{B_g^*}{12g\binom{2N}{N-1}}\ \le\ S_N^{(1)}\ \le\ C^g B_g^* .     \tag{1}
$$
This removes the size change in the [substitution argument](forcing-both-signs-at-every-triple-of-the-five-point-lift.md) for native one-vertex inputs.

## A direction lemma for unimodular signed occurrences

Take a square signed occurrence matrix with determinant $\pm1$, in which each row contains at least two occurrences before cancellations. A choice of column signs makes **every row mixed** at the level of occurrences. In fact there is a certificate for any prescribed perfect matching of actual occurrences between rows and columns.

Reorder the columns by the matching. Normalize each pivot occurrence by a row sign to have coefficient $+1$. Write the resulting matrix as $I-D$. Each remaining occurrence in row $i$, column $j$, of sign $c$ gives a directed arc $i\to j$ of sign $-c$ in $D$. Keep loops, parallel arcs and opposite contributions distinct.

For a column signing $\epsilon_i\in\{1,-1\}$ the row is mixed precisely if at least one outgoing arc of sign $t$ satisfies $\epsilon_i=t\epsilon_j$. This is possible simultaneously if and only if **each sink strongly connected component contains a positive directed cycle**. Necessity follows by taking one satisfied arc at each vertex and iterating inside the sink. For sufficiency pick one positive cycle per sink. Every vertex can reach their union. Use one arc decreasing distance to the union at every remaining vertex, and solve the signs on the cycles and then backwards along these arcs.

Each sink has a directed cycle because every vertex has an outgoing arc. Its diagonal block of $I-D$ has determinant $\pm1$ by block triangularity and integrality. If all directed cycles there were negative, the determinant would be at least two. Indeed it expands over disjoint collections of directed simple cycles with a factor minus the product of signs on each cycle. This follows by choosing either the diagonal identity entry or an individual arc in each row of the Leibniz formula. Under the proposed signs every contribution is $+1$, including the empty collection and a nonempty one. This proves the lemma. A matching exists by the same determinant expansion of the original matrix.

The direction can be found in polynomial time without listing cycles. Within a sink partition the terms other than the selected pivot product by the first row using a different occurrence, and by the occurrence chosen there. The sum over these terms is $\det(I-D)_{\rm sink}-1\le0$, with at least one term present. Each part can be tested for nonemptiness by matching the remaining rows and columns on actual occurrences. Its signed sum is a signed minor, including the fixed factors. Choose a nonempty part with nonpositive sum. Refine using one further row at a time, keeping that same property, until there is one negative determinant term. Its disjoint cycles must include a positive signed cycle. This argument retains terms even when the corresponding matrix entries sum to zero.

For three occurrences per row and nonzero determinant of absolute value $d$, at most $\lfloor\log_3 d\rfloor$ rows need be left unmixed. A sink of size $b$ with only negative cycles has $2b$ arcs and at least $b+1$ directed simple cycles. Indeed the rational circulation space has dimension $2b-b+1$. It is spanned by directed cycles because every arc belongs to a directed cycle, giving a strictly positive circulation. Add enough of that circulation to make any circulation nonnegative and decompose it by removing cycles. Thus this block contributes a determinant factor at least $b+2$. Use one unconstrained root in each such sink in place of the positive cycle.

## Applying the lemma

For a one-vertex input the [signed word inverse](../sphere-whitehead-presentations.md) uses exactly the stated rotations. Each addition of one tetrahedron along a tree edge replaces a vertex of the initial four-vertex graph by a triangle. Take rows indexed by paired triples and columns indexed by the cyclic words. Their signed exponent matrix has determinant $\pm1$ since the words normally generate and the matrix is square. Column signs reverse whole cyclic words. By the lemma they can make every row mixed. Thus every pole contains both marks. The two-to-one majority selects the positive pole at each pair, and the induced $J$ must be the unique reversing correspondence exchanging marks. Normal generation transfers to the product list by the [two-pair integration](one-product-equation-for-each-paired-triple.md#two-pairs-on-the-same-darts).

Conversely any counted bijection supplies a signed cubic list with trivial group by the same integration. Its turns give precisely the prescribed rotation graph. The graph is simple, so there is no cyclic cancellation, and the registration reverses the orders. These are the hypotheses of the signed-word inverse. Therefore the list gives a one-vertex sphere input with a marked dual spanning tree.

There are at most $C^g$ coefficient choices up to simultaneous relabelling. For instance, the expansions are recorded by four rooted ordered ternary trees with $2g$ leaves in total. Expansions at distinct leaves commute. The marks cost one bit per edge. This gives the upper inequality of (1). For fixed coefficients a signed list determines the registration on the abstract turn graph. Transferring it to the prescribed graph costs at most $12g$ graph isomorphisms. Indeed the simple 3-connected graph has unique cyclic orders up to simultaneous reversal by the same signed-word inverse, and choosing the image of one dart determines a rotation-preserving isomorphism. Each unmarked output has at most $\binom{2N}{N-1}$ choices of tree edges. This gives the lower inequality.

In particular take any sequence of coefficients at $g=N+1$. If a uniform random bijection passes with probability $p_g$, then
$$
                  S_N^{(1)}\ \ge\
                    \frac{g!p_g}{12g\binom{2N}{N-1}} .
$$
There is no change of degree in this last estimate.

[Direction checks and verification on native flag words](verify_original_index_mixed_direction.py)
