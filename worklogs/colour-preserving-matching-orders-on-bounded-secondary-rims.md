# Independent sheet permutations on colour-preserving secondary rims

In the [bounded secondary rim family](a-trivial-face-potential-quotient-with-bounded-secondary-rims.md), fix an odd rim length \(d\ge3\). Let each of the two banks have \(h\) cyclically numbered rims. Write \((u,t)\) for sheet \(u\in\{1,\ldots,h\}\) at position \(t\in\mathbb Z/d\) on a rim. Choose one permutation \(p_t\in S_h\) per position and pair the opening \((u,t)\) to the closing \((p_t u,t)\). Thus positions, or colours, agree under every match. One can choose a different local comparison at each colour before specifying any of the sheet permutations.

For odd \(h\) the fraction of these matchings giving a full main contour equals
\[
  \frac1h\sum_{r=0}^{h-1}
             \frac{(-1)^r}{\binom{h-1}{r}^{d-2}}.
\]
In particular it is \((2+O(1/h))/h\), for each fixed \(d\). At least
\(\exp((d-2)h\log h-O_d(h))\) unlabelled registrations in the bounded secondary rim family admit these colours. Thus fixing the colour of every matched pair leaves the factorial exponent of the whole bounded-rim stock intact. This counts registrations before selecting disjoint additional signed returns.

## The single sheet word

Let \(C,D\) rotate the opening and closing banks. After deleting the private dummy of each matched pair, a single contour is equivalent to transitivity of \(C p^{-1} D p\) on the opening bank. Two matching steps send \((u,t)\) to \((p_{t+1}^{-1}p_t u,t+2)\). The rotation by two has one orbit since \(d\) is odd. The entire test is therefore that the product of \(p_{t+1}^{-1}p_t\), visited at \(t=0,2,4,\ldots\pmod d\) and composed in traversal order, be an \(h\)-cycle.

For the distribution of the product, use the ribbon graph with two vertices and \(d\) edges between them, each edge directed from the first vertex to the second. Give both vertices the cyclic order \(0,1,\ldots,d-1\). The boundary goes along edge \(t\) and returns along edge \(t+1\), then starts along edge \(t+2\). This is the single sheet word above, up to a cyclic conjugation or reversing the word convention. Contract one edge. The remaining free group has rank \(d-1\) and the surface has one boundary component and genus \(g=(d-1)/2\). Its standard free basis writes that boundary as \(g\) commutators. After the edge gauge the remaining \(d-1\) voltages are independent uniform permutations. A free-basis change acts bijectively on all homomorphisms to \(S_h\), so the word has the distribution of a product of \(g\) independent uniform commutators.

For an irreducible unitary representation of a finite group, Schur orthogonality gives expectation \(I/(\dim V)^2\) for the matrix of a uniform commutator. In a product of \(g\) commutators the exponent becomes \(2g\). Expanding the indicator of the full-cycle class in characters, its coefficient at \(V\) is \(\overline{\chi_V((1\cdots h))}/h\). Only the hook characters contribute, with values \((-1)^r\) and dimensions \(\binom{h-1}{r}\). Taking the trace gives the stated formula. The two endpoint terms are both one at odd \(h\). For \(1\le r\le h-2\) the two extreme reciprocal binomial coefficients total \(2/(h-1)\), and all the others together are at most \((h-4)/\binom{h-1}{2}\). This gives the error estimate, including at the smallest exponent \(d-2=1\). At even \(h\) the probability is zero because a product of commutators is even.

There are \((h!)^d\) labelled matchings. The opening and closing rims can each be permuted in at most \(h!\) ways once the colours are marked. Each dummy is specified by its opening. For fixed \(d\), roles, colours and local frames cost only exponentially many choices in \(dh\) when the marks are forgotten. Applying Stirling's formula gives the claimed lower count.

## Repeating a hidden permutation at the same named tiles

There is a one-permutation substock with independent multiplicities. Take \(p_0=1\), \(p_1=R=(1\cdots h)\), and \(p_2=\pi\) with \(d=3\). The sheet return is
\[
                           W=\pi^{-1}R\pi R^{-1}.
\]
For odd \(h\), precisely \(2h!/(h+1)\) permutations give a full contour. In fact \(\pi^{-1}R\pi\) is uniform on the full cycles. Averaging the full-cycle indicator against this conjugacy class, using the hook terms and the scalar by which a conjugacy-class average acts, gives
\[
     \Pr(W\text{ is full})=\frac1h\sum_{r=0}^{h-1}
          \frac{(-1)^r}{\binom{h-1}r}=\frac2{h+1}.
\]
The last equality follows by substituting \(\binom{h-1}r^{-1}
=h\int_0^1 x^r(1-x)^{h-1-r}\,dx\) and summing the geometric progression. For marked colours an equivalence must use the same tile permutation on both banks because \(p_0=1\); that permutation centralizes \(R\), costing at most \(h\) possibilities. Thus the colours \(0,1\) already register all tiles up to a cyclic shift.

Replace each of the three colours by a consecutive run of \(2s_t+1\) copies of its old permutation. The internal factors \(p_{i+1}^{-1}p_i\) are all the identity. If the old colour was \(t\), the last position of its run still has parity \(t\). The boundary factors thus occur in the same order, first at the even positions and then at the odd ones. The sheet test is identically the same commutator. The new length is \(d=3+2(s_0+s_1+s_2)\). Every matched edge of the unknown permutation can now occur on as many distinct colours as specified, while colours copying \(1\) and \(R\) give equally many independently accessible copies of the two fixed matchings.

This replicated family has at most \(O(dh)\) old slots. The three original runs can be marked by a fixed palette independent of \(d\), with the starts marked and the offsets then recovered along the oriented secondary rims. The inverse cost after erasing marks is therefore \(\exp(O(dh))\), with an absolute constant. Even with \(d=o(\log h)\), the marked factorial inventory still has an unbounded logarithmic rate per old slot. This is a supply of separately phased occurrences of the same tile pairing; it does not identify their individual group letters before additional return relations are imposed.

## Native disjoint returns

The [variable-width construction](variable-multiplicities-on-the-registered-corner-bands.md) permits the extra comparisons to depend on the tile and on its colour. The [six-pair native certificate](verify_sparse_filling_of_a_six_pair_rim.py) is a separate instance on a single long secondary rim, with matching order \((2,0,4,5,3,1)\). There the open presentation has first Betti number 36, so at least 36 added signed relations are required to make its group finite. Exactly 36 disjoint circuits of total length 386 give a trivial presentation. Their physical table has 2,408 tetrahedra and passes the checks of connectedness, closure, manifold validity and trivial fundamental group. This certificate does not extend the six-pair comparison to the general matchings counted above.
