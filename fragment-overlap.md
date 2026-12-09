# An upper coefficient of \(99/200\) from overlaps with elementary fragments

Let \(U_N\) count connected generalized triangulations of closed 3-manifolds with \(N\) tetrahedra. Both orientabilities are allowed. The following argument gives

\[
U_N\le e^{O(N)}N^{(99/200)N}.
\]

Use the circuits selected in [the initial fragment bound](fragment-upper-bound.md). An original circuit is the simple dual walk around a primal edge. Each nonsimple walk contributes two simple subcircuits called elementary fragments. An exceptional dual loop carries one original and two fragments of length one. A circuit of length \(d\) containing a paired face \(f\) has a last-face event of probability \(1/d\). Write \(q_f\) for the probability of the union of those events. The initial baseline assigns \(1/(2d)\) to each original and \(1/(4d)\) to each fragment at \(f\). Its sum over all \(f\) is \(E/2=(N+V)/2\). The improvement comes from counting the shared turns between an original and an elementary fragment.

## One common turn

Take a non-loop dual edge \(f\) belonging to an original simple circuit and an elementary fragment of lengths \(a\le b\), where \(a\) may be the length of either circuit. Both lengths are at least two. A shared turn of the two circuits must be the closing turn of the fragment: every other fragment turn is inherited from its own primal edge, and each unordered pair of local halfedges occurs just once in all primal edge walks. Among the common edges on the shorter circuit there is consequently at most one consecutive pair, counting cyclic adjacencies, including both turns of a two-edge circuit. For \(m\) common edges this implies \(2m\le a+1\): of the \(m\) successors of common edges at least \(m-1\) are outside the common set. This also excludes identical supports of length two.

The union probability for the two events is at least \(1/a+1/b-1/(a+b-\lfloor(a+1)/2\rfloor)\). Relative to the sum of the marginals, the subtracted fraction is \(ab/[(a+b)(a+b-m)]\), which decreases in \(b\ge a\) for fixed \(a,m\). At \(b=a\) it is at most \(1/3\) for even \(a\) and at most \(3/8\) for odd \(a\ge3\). Therefore the original–fragment union probability is at least \(5/8\) of their marginal sum. For two originals the corresponding ratio is at least \(2/3\), by their matching intersection.

## Simultaneous weights at each face

For every original of length \(d<N\) outside exceptional loops, add \(1/[24d(d+1)]\) per incident face to its previous weight. For every elementary fragment outside exceptional loops, add \(1/(60d)\) per incident face. The union probability \(q_f\) pays all the resulting weights at every face.

**Three originals.** Let \(a\) be their shortest length. With unequal lengths the [polynomial inequality](fragment-upper-bound.md) gives surplus at least \(1/[8a(a+1)]\). With equal length \(d<N\), start with all pair overlaps and the triple overlap at \(d/2\). If a pair overlap is deficient by \(h\ge1/2\), the triple overlap is deficient by at least the same \(h\). Set that pair and the triple to \(d/2-h\), leaving both other pairs at their caps. The triple-union size remains \(2d\). The improvement relative to the baseline is therefore at least

\[
\frac1{3d/2}-\frac1{3d/2+h}\ge\frac{2}{3d(3d+1)}
\ge\frac1{8d(d+1)}.
\]

Monotonicity in the remaining overlaps follows from the reciprocal-union comparison of the initial proof. Explicitly, one may first replace the actual triple overlap by this deficient pair value, then inflate the other pairs to \(d/2\). For each still-changing pair, the triple-union denominator is no smaller than its pair-union denominator throughout: the fixed deficient pair is canceled by the same imposed triple overlap, leaving the difference at least \(d/2\). If every pair is at its cap, the triple overlap must be deficient by at least one for \(d<N\), and this gives \(1/(4d^2)\). In particular three charges of \(1/[24d_i(d_i+1)]\) fit into the surplus. If all three lengths are \(N\) these extra charges are absent.

**Two originals and one fragment at a non-loop face.** Write \(X\) for the two original marginal probabilities summed together, and \(t\) for the fragment marginal. We have \(q_f\ge 2X/3\). Averaging the two original–fragment inequalities also gives \(q_f\ge 5X/16+5t/8\). The convex combination of these two bounds whose coefficient on \(X\) is \(37/72\) gives coefficient \(55/204\) on \(t\). Since \(55/204>4/15\), we obtain

\[
q_f\ge (1/2+1/72)X+(1/4+1/60)t .
\]

The \(1/72\) increment per unit marginal pays each additional original charge because \(d\ge2\). With two originals and no fragment, the \(2/3\) lower bound suffices.

**One original and two fragments at a non-loop face.** Write \(x\) for the original marginal and \(Y\) for the summed fragment marginals. We have \(q_f\ge 5x/8+5Y/16\) by the two pair inequalities, and \(q_f\ge Y/2\) by the largest fragment marginal. Giving the first bound weight \(37/45\) yields coefficient \(37/72\) on \(x\) and coefficient greater than \(4/15\) on \(Y\). The remaining cases have at most two objects including at most one original, or at most three fragments without an original. Their increased coefficients sum to at most one.

**Dual loops.** Every incident simple circuit object has length one. At most one is an original, since its loop turn belongs to just one primal edge. With an original and two fragments the loop is exceptional and its old charges sum to one. With fewer objects or no original the increased weights sum to less than one.

## Global bound

Let \(b\) count nonsimple primal edges, \(L\) count exceptional faces, \(x\) count original circuits outside them and \(y\) count the elementary fragments outside them. The equalities

\[
y=2b-2L,\qquad x=E-b-L=E-2b+y/2
\]

hold because each exceptional face carries exactly one original and two elementary fragments. Let \(x'\ge x-6\) count the outside original circuits of length \(d<N\); each of the discarded objects uses \(N\) of the available \(6N\) occurrences. After summing the simultaneous extra weights and applying Cauchy–Schwarz, the first selection gives

\[
\sum_f q_f\ \ge\ \frac{N+V}{2}+\frac y{60}
+\frac1{24}\sum_{x'\ {\rm originals}}\frac1{d+1}
\ \ge\ \frac{N+V}{2}+\frac y{60}+\frac{(x')^2}{24(6N+x')}.
\]

At least \(b-y\) nonsimple primal edges have both elementary fragments on exceptional loops. In the [third-fragment argument](fragment-upper-bound.md), all but at most \(V\) of these yield an additional occurrence-disjoint simple circuit. Returning to the initial weights for this augmented selection yields

\[
\sum_f q_f\ge \frac N2+\frac V2+\frac{\max(0,b-y-V)}4
\ge \frac N2+\frac{b-y}4 .
\]

If \(b-y\ge N/50\) or \(y\ge 3N/10\), one of these estimates gains at least \(N/200\) over \(N/2\). In the remaining case put \(t=y/N<3/10\) and suppose \(N\ge6000\). Then \(x'/N\ge959/1000-3t/2>0\). Since \(z^2/(6+z)\) increases for \(z>0\), the first estimate gives a normalized gain of at least

\[
\frac t{60}+\frac{(959/1000-3t/2)^2}{168}
\ \ge\ \frac{959}{90000}-\frac{168}{32400}
\ >\ \frac1{200}.
\]

The middle inequality is the minimum of the quadratic over all real \(t\). At least one selection therefore has expected witnessed-step count at least \((1/2+1/200)N\). Its circuits use at most \(6N\) dual-edge occurrences. Encoding the already exposed path at each witnessed step as in [the variable-length proof](fragment-upper-bound.md) costs \(e^{O(N)}\). Averaging over priority orders and dividing by the tetrahedral labellings gives the asserted upper bound.

The [overlap verifier](verify_fragment_overlap.py) checks the original–fragment intersection bound and the simultaneous marginal inequality with rational arithmetic. Applied to the output of \(\texttt{schreier_census --emit}\) for \(N=1,2,3,4\), it checked respectively 27, 212, 2661 and 33778 rooted manifold tables.
