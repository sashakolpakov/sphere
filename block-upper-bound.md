# A \(49/100\) upper coefficient from ranks of dual subgraphs

Let \(U_N\) count connected generalized closed 3-manifold triangulations up to isomorphism, including both orientabilities. Then

\[
U_N\le e^{O(N)}N^{49N/100}.
\]

Use the simple dual circuits around primal edges (called originals), the two simple subcircuits selected from each nonsimple edge walk (called elementary fragments), and the exceptional dual loops of [the fragment construction](fragment-upper-bound.md). Let \(N>100\), let \(V\) be the number of vertices, and set \(E=N+V\). At a dual edge (a paired triangular face) \(f\), let \(q_f\) be the probability that \(f\) comes last on at least one of its selected circuits in a uniform random order. The baseline weights \(1/(2d)\) per original and \(1/(4d)\) per elementary fragment, each of length \(d\), sum globally to \(E/2\).

We seek simultaneous increased weights \(u_f\). For an original outside the exceptional loops add \(1/[12d(d+1)]\) at every face it traverses when \(d\le100\). For an elementary fragment outside the exceptional loops add \(1/(12d)\), raising its coefficient to \(1/3\). All these increased weights at a face are added in \(u_f\). Deficits at certain faces shared by three originals will be covered by the cycle rank of a dual subgraph.

## Local bounds with elementary fragments

At a non-loop dual edge, two originals share at most half the shorter support. An original and an elementary fragment share at most \(\lfloor(d+1)/2\rfloor\le2d/3\) edges if the shorter length is \(d\ge2\), since at most the closing turn of the elementary fragment can be shared. The union of the two last-face events has probability at least \(2/3\) or \(5/8\) of the corresponding sum of marginals, respectively. [Proof of the overlap bounds](fragment-overlap.md)

For two originals of lengths \(a\le b\) and one elementary fragment of length \(c\), the union probability satisfies

\[
q_f\ge \frac{11}{20}\left(\frac1a+\frac1b\right)+\frac1{3c}.
\]

Indeed the pair intersections are bounded by \(m=a/2\), \(n=2\min(a,c)/3\), \(p=2\min(b,c)/3\). Put \(t=\min(m,n,p)\). In the inclusion–exclusion expression one may first increase the triple intersection to \(t\) and then increase each pair intersection to its cap. Each substitution decreases the resulting union probability. For a varied pair the triple-union denominator is at least its pair-union denominator, since this difference is smallest at the caps and is nonnegative there. Thus subtracting the proposed bound leaves at least

\[
\frac9{20}(1/a+1/b)+\frac2{3c}
-\frac1{a+b-m}-\frac1{a+c-n}-\frac1{b+c-p}
+\frac1{a+b+c-m-n-p+t}.
\]

The four substitutions below cover \(0<a\le b\), \(c>0\), with \(x,y,z\ge0\). Multiplying the displayed rational expression by its positive common denominator gives a polynomial with nonnegative coefficients in every case. The [exact verifier](verify_block_growth.py) checks the numerator and the three denominator comparisons.

| \(a,b,c\) | Number of nonzero numerator coefficients | Least nonzero coefficient in the verifier's normalization |
|---|---:|---:|
| \(x,x+y,x+y+z\) | 24 | 1134 |
| \(x,x+y+z,x+y\) | 24 | 1458 |
| \(4x+3y,4x+3y+z,3x+3y\) | 24 | 528 |
| \(4x+4y,4x+4y+z,3x\) | 25 | 485 |

With one original of marginal \(x_0\) and two fragments of summed marginal \(Y\), the union probability is at least \(5x_0/8+5Y/16\) and also \(Y/2\). Giving the first estimate weight \(22/25\) yields \(11x_0/20+67Y/200\), which suffices since \(67/200>1/3\). On a non-loop face the increment \(1/(20d)\) on an original pays its required \(1/[12d(d+1)]\). The two-original, original–fragment and all-fragment cases with fewer objects follow by the pair bounds or the largest marginal. For a dual loop all incident objects have length one. A loop with one original and two fragments is exceptional and keeps its old weights. Other loop weights total at most one. Therefore \(q_f\ge u_f\) in all cases with at most two originals.

## The only potentially deficient triples

Suppose three originals have lengths \(a\le b\le c\), all at least two. If \(a>100\), no increased weight is due. Otherwise first charge all three increases even when \(b\) or \(c\) exceeds 100; this only strengthens the local test. For \(c\ge a+4\) the [length-spread bound](fragment-upper-bound.md) gives surplus at least \((c-a)/(8ac)\) over the baseline, which pays the three increases: \((c-a)(a+1)\ge2c\) for \(a\ge2,\ c\ge a+4\).

For \(2\le a\le100\) and \(a\le b\le c\le a+3\), fix the actual triple intersection \(t\ge1\). Bound the pair intersections by \(m=n=\lfloor a/2\rfloor\) and \(p=\lfloor b/2\rfloor\). The same monotonicity comparison applies, leaving surplus over the increased weights at least

\[
\sum_{d\in(a,b,c)}\left(\frac1{2d}-\frac1{12d(d+1)}\right)
-\frac1{a+b-m}-\frac1{a+c-n}-\frac1{b+c-p}
+\frac1{a+b+c-m-n-p+t}.
\]

The case \(a=b=c=2t\) is impossible here: the \(t\) common matched edges cover all visited tetrahedra, at each of which the three circuits exhaust the four halfedges, so this is a whole connected component of size \(a\le100<N\). Apart from that case, the only potential failures are

\[
(a,b,c,t)=(a,a,a+1,a/2),\qquad a=2,4,\ldots,100 .
\]

There are twenty polynomial comparisons for this assertion. Substitute \(a=2x+2+\epsilon\), \(b=a+h\), \(c=a+j\), with \(x\ge0\), \(\epsilon\in\{0,1\}\), \(0\le h\le j\le3\). The expression decreases in \(t\). Thus it suffices to substitute \(t=\lfloor a/2\rfloor\), except when \(\epsilon=h=0\) and \(j\in\{0,1\}\), where the cases still requiring the local bound have \(t\le\lfloor a/2\rfloor-1\). Each cleared numerator has positive coefficients. In lexicographic order on \((h,j)\), the least coefficients for even \(a\) are \(3,5,2,16,3,144,66,32,54,112\); for odd \(a\) they are \(8,22,384,252,6,112,76,114,1152,176\). The [verifier](verify_block_growth.py) checks these formulas symbolically and independently compares all 24,950 required bounded integer tuples in rational arithmetic.

In each such tuple every pair intersection is exactly \(a/2\) because it contains the common matching of that size. Substituting these intersections and the lengths \(a,a,a+1\) gives the following upper bound on the deficiency \((u_f-q_f)_+\) of

\[
D_a=\frac{8a^3+a^2-22a-8}{12a(a+1)(a+2)(2a+1)(3a+2)}.
\]

## Ranks of matched-tetrahedron subgraphs

Index the deficient triples by unordered triples of original circuits, once per triple regardless of its number of common dual edges. For each triple take the subgraph \(B\) induced on the \(a\) endpoints of its \(a/2\) common matching edges. Enlarge the witness family by all simple cycles in these subgraphs except the two-tetrahedron pillows treated below, and write \(q_f^*\) for the resulting probability. In any ordering of the edges of \(B\), exactly \(\rho(B)=|E(B)|-|V(B)|+c(B)\) edges close a cycle: the others make a spanning forest. A tetrahedron lies in at most four such subgraphs, since each possible matched halfedge determines all three original circuits there. Every dual edge thus lies in at most four subgraphs. For \(u_f^0=\min(q_f,u_f)\), the excess \(q_f^*-u_f^0\) is nonnegative at every face and

\[
\sum_f(q_f^*-u_f^0)\ge\frac14\sum_B
\left(\rho(B)-\sum_{f\in E(B)}u_f\right)_+ .
\]

This uses \(\sum_{f\in E(B)}q_f^*\ge\rho(B)\) and \(u_f^0\le u_f\). [General cycle-rank argument](dual-cycle-blocks.md)

The two length-\(a\) circuits stay inside \(B\); the third visits precisely one outside tetrahedron. Exactly two dual edges leave \(B\). Indeed at each matched tetrahedron the three circuits use every halfedge and use each nonmatching halfedge once, so all outgoing edges are the two passages to the outside tetrahedron. Thus \(B\) has \(2a-1\) internal dual edges and \(\rho(B)\ge a\). Its edges are all nonloops. The three specified originals traverse \(a,a,a-1\) of their respective edges inside, leaving at most \(3a-2\) other circuit incidences. A remaining incidence contributes at most \(1/4+1/72\): every such original has length at least two and each fragment contributes at most \(1/6\). It follows that \(\sum_{f\in E(B)}u_f\) is bounded by

\[
W_a=1+\frac{a-1}{2(a+1)}
+\frac1{12}\left(\frac2{a+1}+\frac{a-1}{(a+1)(a+2)}\right)
+(3a-2)\left(\frac14+\frac1{72}\right).
\]

For \(a\ge4\) one has \(a-W_a\ge2aD_a\). Multiplying their difference by \(72(a+1)(a+2)(2a+1)(3a+2)\) gives, at \(h=a-4\), the polynomial

\[
90h^5+1755h^4+12683h^3+40288h^2+47514h+108.
\]

The rank contribution after dividing by four therefore pays the deficiency at all \(a/2\) common faces.

For \(a=2\), \(D_2=1/720\). The two tetrahedra of \(B\) are connected by three parallel dual edges \(f,g,h\). The two short originals use the pairs \(fg\) and \(fh\). If the third possible original of length two, using \(gh\), is absent, then no remaining original incidence inside \(B\) has length two: it cannot use the occupied turns \(fg,fh\), and a fourth parallel dual edge would close off the two tetrahedra. The four remaining incidences each cost at most \(1/6+1/144\), and the specified originals cost at most \(7/6+(3/4)/12\). This yields \(\rho(B)-\sum_B u_f\ge1/6-13/144>4D_2\).

If the third short original is present, each of the three internal face identifications respects the intersections with the other two internal faces because the corresponding short dual circuits have length two. It therefore matches the unique common corner of all three internal faces of the first tetrahedron to the corresponding corner of the second. These two corners form an entire global vertex. Distinct such two-tetrahedron pillows have disjoint tetrahedra and distinct global vertices. At most three choices of common \(f\) in each pillow can be deficient, so their *total* deficiency is bounded by \(3V/720=V/240\).

Each deficient face has just one triple. Summing all the rank contributions and allowing this pillow loss proves \(\sum q_f^*\ge\sum u_f-V/240\).

## Summation

Write \(b\) for the number of nonsimple primal edges, \(y\) for the number of elementary fragments outside exceptional loops, and \(x\) for the number of originals outside those loops. The [count of exceptional objects](fragment-overlap.md) gives \(x=N+V-2b+y/2\). The baseline sums to \((N+V)/2\). The added fragment weights contribute \(y/12\). The total original weight before discarding lengths over 100 is at least \(x^2/[12(6N+x)]\) by Cauchy–Schwarz and the total length budget \(6N\). At most \(6N/101\) originals exceed length 100 and each costs at most \(1/(12\cdot102)\) in the sum. Since \(V/2-V/240\ge0\), the resulting expected gain above \(N/2\) is at least

\[
\frac y{12}+\frac{x^2}{12(6N+x)}-\frac{N}{2\cdot101\cdot102}.
\]

Independently, the [third-fragment selection and barbell vertex count](fragment-upper-bound.md) give another family with gain at least \((b-y)/4\) over \(N/2\). If \(b-y\ge N/25\) or \(y\ge3N/25\), one of the estimates gains at least \(N/100\), using the nonnegative sum of retained original weights in the second case. Otherwise \(t=y/N<3/25\) and \(x/N\ge23/25-3t/2>0\). The first bound is at least \(N\) times

\[
\frac{t}{12}+\frac{(23/25-3t/2)^2}{84}-\frac1{2\cdot101\cdot102}.
\]

The expression increases for \(0\le t\le3/25\). At zero it is \(150653/15023750>1/100\). For at least one choice of circuits, the expected number of marked steps is therefore at least \(51N/100\).

All original and elementary circuit paths chosen at witnessed steps have combined length at most \(6N\). Each marked step using a newly added subgraph cycle has a path of length at most 100, so these paths add at most \(200N\) to the encoding. The random-priority path encoding and division by tetrahedral labelings from [the original proof](fragment-upper-bound.md) now give the claimed \(49/100\) upper bound. The finitely many small sizes are absorbed in \(e^{O(N)}\).
