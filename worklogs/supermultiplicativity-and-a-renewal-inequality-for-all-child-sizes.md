# Supermultiplicativity and a renewal inequality for children of all sizes

Let \(a_n\) count one-vertex triangulations of \(S^3\) with a fully flagged tetrahedron, and let \(\lambda_1=\limsup a_n^{1/n}\). The [size-congruence join](size-congruences-for-unrestricted-one-vertex-sphere-centres.md) gives
\[
  (n+m+10)a_{n+m+10}\ge216(m+10)n a_n a_m \qquad(n\ge1,\ m\ge2).
\]
For \(b_{n+10}=216n a_n\), this is \(b_{(n+10)+(m+10)}\ge(1+10/m)b_{n+10}b_{m+10}\). Thus the normalized counts are supermultiplicative on shifted sizes at least 12. Log-convexity would assert \(a_n^2\le a_{n-1}a_{n+1}\), which is a different coefficient inequality.

The actual flagged sequence violates log-convexity at size three. Its counts \((a_2,a_3,a_4)=(48,894,9288)\) give \(a_3^2=799236>445824=a_2a_4\). These are the exhaustive one-vertex rows in the `spheres_rooted` column. [Census counts](../sphere_census_counts.csv)

At fixed output size \(N=n+m+10\), the geometric factor is \(216n(N-n)/N\). Its maximum over real split positions is \(54N\), at \(n=m+10\); the nearest admissible integer split attains the integer maximum. If \(n\) is much larger than \(m+10\), the factor approaches \(216(m+10)\) from below. Thus a large host realizes almost the full factor for a given child. When balanced joins are iterated starting from a fixed positive size, the input size at level \(j\) grows on the order of \(2^j\) and each join gains \(O(j+1)\) logarithmic weight. Its contribution per final tetrahedron is \(O((j+1)2^{-j})\); the sum over levels converges.

Put \(u_n=n a_n\). Attaching \(k\) children of one fixed size \(m\ge2\) gives
\[
 a_{n+k(m+10)}\ge \frac{n a_n}{n+k(m+10)}[216(m+10)a_m]^k .
\]
Here one iterates the numerical inequality, so no additional assertion about simultaneously reading the entire construction history is needed. Taking roots gives an exact supremum formula
\[
 \lambda_1=\sup_{m\ge2}[216(m+10)a_m]^{1/(m+10)} .
\]
For any proposed base \(q>0\), a single size with \(a_m>q^{m+10}/[216(m+10)]\) gives \(\lambda_1>q\), and if \(\lambda_1>q\) some size satisfies that test. In particular, a certified family of size at least \(q^m f(m)/m\) on a subsequence with \(f(m)\to\infty\) already forces a strictly larger exponential rate across all large sizes, even for \(f(m)=\log^*m\). To deduce an infinite rate this way the test must succeed for arbitrarily large \(q\).

Each term is a lower bound by the preceding iteration from a fixed positive stock; their limsup is \(\lambda_1\) by the definition of the rate. This also holds for an infinite rate. At the level of the two-piece inequality, finite exponential growth and failure of log-convexity are both possible. For example let \(c_n=4^{n+10}/(512\,2^{\lceil\log_2(n+10)\rceil})\). These positive integers lie between \(4^{n+10}/(1024(n+10))\) and \(4^{n+10}/(512(n+10))\). Substitution of the lower estimate on the left and the upper estimate on the right verifies the inequality for all \(n,m\), using \(216\cdot1024\le512^2\) and \(n(n+m+20)\le(n+10)(n+m+10)\). The adjacent ratios drop from four to two when \(n+10\) crosses a power of two. This example is a comparison sequence, independent of triangulation counts.

A finite stock cannot yield an unbounded exponential rate by iterating this two-piece inequality alone, even when all sizes and shapes of join trees are allowed. For \(q^{10}\ge216\), the comparison sequence \(h_n=q^n/(n+10)\) satisfies
\[
 \frac{216(m+10)n}{N}\,\frac{h_nh_m}{h_N}
   =\frac{216}{q^{10}}\frac{n(N+10)}{(n+10)N}\le1,
 \qquad N=n+m+10 .
\]
Take \(q\) large enough that \(h_n\) dominates every initial stock entry. Induction on a join tree bounds every certificate obtained by this inequality by \(h_N\). This comparison concerns what the inequality can prove from those inputs. Counting a disjoint union of outputs from different splits would supply an additional inequality.

### The same rate holds at all sufficiently large sizes

The limsup in the rate formula is a limit, even if its value is infinite. The census gives \(a_2,a_3>0\), so joining pieces of shifted sizes \(12\) and \(13\) supplies positive counts at all sufficiently large shifted sizes. Explicitly the integers \(132,\ldots,143\) can be written as \(12(11-j)+13j\), \(0\le j\le11\). Adding twelves covers every integer above them.

Fix any child size \(m\ge2\) with \(a_m>0\) and set \(\mu_m=[216(m+10)a_m]^{1/(m+10)}\). For each residue \(r\) modulo \(m+10\), choose a positive seed \(a_{n_r}\) with \(n_r\equiv r\), using the interval \(122\le n_r\le m+131\). Every sufficiently large \(N\) of residue \(r\) is obtained by attaching \(k=(N-n_r)/(m+10)\) children. The telescoping inequality gives
\[
        a_N\ge {c_m\over N}\,\mu_m^{\,N},\qquad
        c_m=\min_r n_r a_{n_r}\mu_m^{-n_r}>0 .
\]
Thus \(\liminf a_N^{1/N}\ge\mu_m\) for every stock size, and taking the supremum proves the claim. An unbounded sequence of certified stock rates would force growth faster than every fixed exponential at all sufficiently large sizes. Passing from a flagged one-vertex sphere to its unflagged triangulation costs at most \(24N\) flags, so the same conclusion would hold for the original sphere counts.

## The strongest two-piece bound for any list of unequal sizes

Fix a list of \(k\) input sizes \(n_i\ge2\) and their counts. Put \(N=\sum_i(n_i+10)-10\). Among all orders, assignments of parent and child, and binary bracketings of these same inputs, the greatest lower bound obtained by iterating the displayed two-piece inequality is
\[
 \frac{n_*a_{n_*}}{N}\prod_{i\ne *}216(n_i+10)a_{n_i},
 \qquad n_*=\max_i n_i .
\]
Start with a largest piece as the parent and attach the other pieces individually. Any attachment order gives this bound.

To see optimality, assign to each intermediate assembly its original root leaf by following the parent at every join. Write \(u_n=n a_n\). A join with child of assembled size \(m\) supplies \(u_N\ge216(1+10/m)u_nu_m\). In the resulting product each join can be assigned to the root leaf of its child. This uses every leaf exactly once except the root of the final assembly, since a join retains the parent root and consumes the child root. If the assigned leaf has size \(n_i\), the child has \(m\ge n_i\), so its residual factor is at most \(1+10/n_i\). Attaching singleton pieces realizes all those factors simultaneously. The choice of final root contributes \(n_i/(n_i+10)\) relative to the common product, maximized at a largest input.

In particular, a hierarchy assembled from a finite stock with effective bases \(\mu_m=[216(m+10)a_m]^{1/(m+10)}\) can certify at most \(\max_m\mu_m\) as its exponential rate by this inequality alone. Repeating a maximizing size attains that rate in the resulting lower bound. New gains from different decompositions at the same output size require a counting argument for their combined images, as in the renewal inequality below.

### When a piece has one tetrahedron

The restriction \(m\ge2\) matters for a list containing one-tetrahedron pieces. Here is the exact extension. Suppose the list contains \(p\ge1\) pieces of sizes \(t_i\ge2\) and \(q\) pieces of size one. Set \(f(t)=1+10/t\). Give every size \(t_i\) one factor \(f(t_i)\) except for a largest size, which initially receives none. Allocate \(q\) more factors in succession. A size \(t_i\) that has already received \(d_i\) factors offers \(f(t_i+11d_i)\). At each step take a largest available factor. If \(P\) is the product of all \(p+q-1\) factors taken, the optimal two-piece lower bound is
\[
 \frac{216^{p+q-1}}{N}\,a_1^q\left(\prod_{i=1}^p t_i a_{t_i}\right) P .
\]
Two or more size-one inputs alone admit no first join.

Write a join as \(J(U,V)\) with child \(V\). Whenever \(V\) is eligible as a child, the rotation \(J(U,J(V,W))\longmapsto J(J(U,V),W)\) replaces \(f(|J(V,W)|)\) by the larger \(f(|V|)\), preserving the other factors and every size seen above this subtree. Rotations terminate because the sum over joins of the number of leaves in their child subtrees decreases. After all rotations, every child subtree is a single eligible leaf or a chain of size-one parents wrapped around such a leaf. The final assembly therefore joins \(p\) chains, each with base size \(t_i\). A chain with \(l_i\) wrappers contributes the first \(l_i\) factors \(f(t_i+11j)\), starting at \(j=0\). Its final attachment supplies the next factor, except for the chain retaining the final parent root.

Equivalently the numbers \(d_i\) of factors taken from each decreasing list sum to \(p+q-1\), and at most one \(d_i\) vanishes. Every such allocation is realizable by the chains just described. If a size omits its first factor, moving its zero allocation to a largest size can only improve the product, by exchanging the two entire allocations. We may therefore require one initial factor from every size except a largest, as in the rule. All remaining choices are prefixes of decreasing lists, so successively taking the largest available factor gives the maximum.

## Giving every child size a geometric weight

For a flagged child \(Q\) of size \(m\), install its two incoming pillows and keep the slit pairing closed. The resulting dual has \(m+4\) chambers. Root it at one of the two inner pillow chambers. In the dual call a pair of folds a candidate when it passes the [collar and arch-map tests](activating-old-folds-with-arbitrary-size-sphere-leaves.md) and deleting it leaves two components. Its away shore is the chamber set of the component missing the root. Each candidate avoids both inner pillow chambers. The choice between them does not affect a shore, since they have direct parallel edges.

For a chamber \(x\) of the prepared child put \(j_Q(x)=\#\{\text{away shores containing }x\}\), with ordinary open component sets, excluding the two removed folds. Define
\[
 w_j(Q)=\#\{x:j_Q(x)=j\},\qquad W_{m,j}=\sum_{Q\text{ flagged of size }m}w_j(Q).
\]
Thus \(\sum_j w_j(Q)=m+4\), and \(w_0(Q)\ge4\). Every original fold pair leaves the four pillow chambers joined to one another. If the child has no folds then \(w_0(Q)=m+4\). Otherwise the score is still directly computable from its flagged table.

For every \(j\ge0\), uniformly over unrestricted parent and child sizes, there is a coefficientwise renewal inequality
\[
        u_N\ \ge\ 432\sum_{n+m+10=N}u_n W_{m,j}.                     \tag{1}
\]
Prepare any of the \(2n\) faces in a flagged parent, join it to the incoming face of \(Q\) and insert the two arches. There are 216 registrations for each parent slot. Mark an additional chamber chosen among the \(w_j(Q)\) chambers. The original parent flag remains the root; unfolding it is part of the usual one-vertex inverse.

In the output list the candidate shores away from the root that contain the additional mark. They are ordered by inclusion, by the [laminarity of the collared cuts](size-congruences-for-unrestricted-one-vertex-sphere-centres.md#a-test-on-the-entire-progression-with-no-size-cutoff-on-the-centre). The true pair is collared, and its away shore is the entire prepared child. The strictly smaller candidates containing the mark are precisely those counted by \(j_Q(x)\). To check this, any old pair in the parent can only retain or detach the entire mounted branch, since all its interior connections survive deletion of parent folds. A pair with just one true arch, or two old folds from different original bodies, cannot separate, by the [one-vertex join proof](arbitrary-size-leaves-on-one-vertex-sphere-centres.md). Finally, the local neighbours and maps of every two old child folds are the same as in the prepared child. The slit between the inner chambers is replaced by a network leading out to the parent. Its two ends already have two unaffected parallel connections, and none of its internal chambers is a neighbour of an old child fold. Thus the same pairs pass the collar and disconnection tests, with the same away chambers inside the child. In particular ties in cardinality require no choices. Taking the \((j+1)\)-st shore from the inside recovers the true pair even when \(j>0\) and earlier joins imitate it. Its arches and both pillows recover both full inputs and the registration. An output of size \(N\) has \(N\) choices for the extra chamber. This proves (1).

For a finite or infinite stock, set \(K_j(z)=432\sum_m W_{m,j} z^{m+10}\). Multiplying (1) by \(z^N\) and summing gives \(U(z)\ge U(z)K_j(z)\) for \(U(z)=\sum_nu_nz^n\). At any finite positive radius \(R_1=1/\lambda_1\), monotone convergence gives \(K_j(R_1)\le1\). Therefore a finite stock with \(K_j(1/q)>1\) certifies \(\lambda_1>q\). All child sizes enter the same sum. The ranks are separate tests; a chamber marking does not also specify an unknown rank.

More generally keep one marked chamber in each of \(k\) children, always using the same known rank. Take an unordered set of marks and decode at each one as above. Other branches are attached entirely on the parent side of its true seam. This gives
\[
 {N\choose k}a_N\ \ge\ 216^k
 \sum_{n+m_1+\cdots+m_k+10k=N}
     {2n\choose k}a_n\prod_{i=1}^k W_{m_i,j}.
\]
The canonical order of the occupied parent slots specifies which factor belongs to which leaf. A one-vertex sphere forgets its full flag in at most \(24N\) ways. These tests need geometric inventories with enough mass to exceed arbitrarily large proposed bases to prove superexponential growth for unflagged spheres.

[Native rank checks on nested mixed-size stars](verify_mixed_leaf_shore_ranks.py)

Even assigning every child the maximum weight \((m+4)a_m\), the marked-star coefficient inequalities for all \(k\) are compatible with a finite exponential rate. The same numerical sequence satisfies the unmarked fixed-modulus star inequalities simultaneously. Its coefficients are \(\lfloor q^{n+10}/(4096(n+10)^3)\rfloor\) for any integer \(q\ge8\). Thus improving the lower growth rate beyond every fixed base requires information beyond these two summed inequalities and any finite initial stock. [Comparison for both sums](finite-rate-comparison-for-summed-one-vertex-star-inequalities.md)

## Reading both pieces from the middle of the chain

There is a joint estimate in which all depths can contribute to the very same output count. Let \(V_{m,j}\) be defined as \(W_{m,j}\) using only the \(m\) original child chambers for the mark. Thus \(u_m=\sum_j V_{m,j}\). Set \(N=n+m+10\). For each nonnegative integer \(s\) choose a pair of indices \(i_s+j_s=s\). Then
\[
 N a_N\ \ge\ 432
 \sum_{n+m+10=N}\sum_{s\ge0} V_{n,i_s} V_{m,j_s}.                  \tag{2}
\]
One choice keeps \(i_{2r}=j_{2r}=r\), covering all the equal-depth products. The rule can use another pair for each odd total. At each fixed \(N\) the best right side selects a largest summed product on each diagonal.

To see this, prepare the chosen exit face of the parent before mounting its child. Let \(i\) be the number of collared pairs separating the old root chamber from the inner pillow, excluding any pair deleting the root. Let \(j\) be the corresponding depth of the old marked chamber in the prepared child. The proof of (1) applies to each side separately. Both pairs of inner pillow chambers have parallel alternatives to their slit; replacing the slit by the opposite side changes neither the collar tests for old folds nor the partition of surviving old chambers. The entire output chain of candidate shores containing the extra mark therefore has length \(i+j+1\). Exactly \(j\) strictly smaller shores precede the true join. The decoder knows \(s\) by counting the chain and takes shore \(j_s+1\). It needs no index or size for either source.

It remains to justify the symmetry factor in (2). In one unlabelled piece \(T\), fix an old chamber \(x\) and a physical face \(f\). The separation count between \(x\) and the inner pillow depends only on this incidence data and the original table. Changing the bank or corner order at \(f\) exchanges the guard names or parameter coordinates. It leaves the prepared dual graph up to an isomorphism fixing the old chambers, and the surviving old folded face maps do not change. The only candidate folds are in old chambers. A fold pair deleting \(x\) contributes zero in both readings. There are 24 flags on \(x\) for the parent interpretation and 12 flags designating \(f\) for the child interpretation. Dividing both counts by \(|\operatorname{Aut} T|\) is exact since flags rigidify a connected table. Thus there are \(2V_{n,i}\) flagged parent and exit choices at depth \(i\), and \(V_{m,j}\) flagged children bearing an original mark at depth \(j\). Multiplying by the 216 registrations gives (2). In particular for \(V_j(z)=\sum_m V_{m,j}z^m\) and \(0<z<R_1\),
\[
 U(z)\ \ge\ 432z^{10}\sum_{s\ge0}\max_{i+j=s} V_i(z)V_j(z).
\]
For each fixed \(z\) choose the maximizing indices before applying (2). The sum is bounded by the full convolution \(U(z)^2\). The gain depends on how much of the two stocks lies at jointly decodable depths. Establishing a diverging growth rate still requires controlling these inventories.
