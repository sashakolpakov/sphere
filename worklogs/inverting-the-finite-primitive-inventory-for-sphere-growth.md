# Recovering the weight of unseen primitive spheres from counts at individual sizes

The unrestricted number of unlabelled generalized three-sphere triangulations satisfies
\[
             \lim_{N\to\infty} S_N^{1/N}\ge 10.8096 .
\]
The inverse radius for the one-vertex flag count is at least \(10.6067\). The new contributions come from repeatedly using the same sphere as a parent or a guest at one, two, or three independently registered triangular faces.

A sphere assembled from two previously uncounted primitive pieces of sizes at least eight has at least twenty tetrahedra. The joining operation that brings their components together costs at least four tetrahedra. As a result, through size nineteen, the extra assembled sphere counts are **exactly linear** in the extra primitive counts. This remains true in the presence of unary insertions, which attach to just one donor. It allows finite counts from native moves to constrain the primitive series of an entire face-joining library, even when no individual large primitive count is known. The argument counts fully flagged one-vertex spheres first and transfers to unlabelled unrestricted spheres at their actual sizes.

## Finite inversion with a positive test

Fix a finite library of [recognizable sphere joins](joining-any-number-of-spheres-at-a-tree-of-triangles.md) and let \(R(H)=A\) denote its exact reassembly. Use \(M=17\), within the linear range. The coefficients of \(A\) through seven are exact from the census. Recover the corresponding polynomial \(H_0\) of primitive counts through seven by triangular substitution, since \([x^n]R(H)=h_n\) plus terms involving earlier degrees. Set all higher coefficients of \(H_0\) to zero. Let \(L_n\) be the existing rigorous flag floors at sizes through \(M\). These include the census and [repeated native moves and joins](recursive-join-floors-and-the-unrestricted-sphere-rate.md).

For \(8\le i,n\le M\) set
\[
 C_{ni}=[x^n]\{R(H_0+x^i)-R(H_0)\},\qquad p_n=\max(0,L_n-[x^n]R(H_0)).
\]
The matrix is lower triangular with diagonal one and nonnegative entries. For the actual unknown primitive coefficients \(d_i=h_i\) in this range, \(Cd\ge p\), by the linearity just proved. Solve \(Cc=p\) exactly. The comparison does not give \(h_i\ge c_i\) coordinatewise. For any \(0\le t\le 0.11\) consider the backward weights
\[
 v_i=1-\sum_{n>i}C_{ni}t^{n-i}v_n .
\]
The certificate checks \(\sum_{n>i}C_{ni}(0.11)^{n-i}<1\) for every column. Backwards induction gives \(0<v_i\le1\) on this entire interval. Therefore
\[
 \sum_{i=8}^M (d_i-c_i)t^i
      =\sum_{n=8}^M v_n t^n (Cd-p)_n\ge0.
\]
Thus \(H(t)\ge H_0(t)+\sum c_i t^i\). For a larger argument, the same polynomial evaluated at \(0.11\) is still a lower bound, by monotonicity of the true series. The bound uses the actual sizes at which extra spheres are forced. For example, for the four-cell join alone the floor at size sixteen exceeds the complete reassembly of the earlier primitive floors through fifteen by 6,920,646,771,594,775 flags. Some of those can come from additional smaller primitives. The matrix charges each of those possible contributions exactly once.

## The all-size test

Use the template polynomial \(\Phi(t,b)=\sum f_{kr}t^k b^r\), where the positive rational weights count the chosen libraries at size \(k\) and arity \(r\). The exact equations for the one-vertex series at an internal assembly point are
\[
 b=H(t)+12\sum(2k-r)f_{kr}t^k b^r,\qquad
 s=1+12\sum r f_{kr}t^k b^{r-1},\qquad
 t=z s^2,\qquad A(z)=b s .
\]
For unrestricted triangulations replace the argument \(z\) of the one-vertex series by \(X(u)/(1-w)^2\) inside the [six-tetrahedron face-tree calculation](infinite-primitive-tail-in-the-sphere-growth-rate.md). The remaining native marks and multi-vertex contributions in that calculation have the same coefficients. A pair of operations can both be used because the four-cell and general template joins here yield one-vertex pieces, and the six-tetrahedron operation joins those pieces with their original vertices distinct. Collisions with the separate coarse two-vertex inventory are subtracted as in the original calculation.

Under a hypothesis of convergence start all lower estimates at zero. Apply the displayed positive right sides, replacing \(H(t)\) by its certified pointwise lower bound at the computed argument. Every iterate minorizes the hypothesized finite variables, even if the calibrated polynomial has signed coefficients, since the true \(H\) is monotone. For \(D(t)=12\sum_{k}(2k-2) f_{k2}t^k\), finiteness requires \(b\ge H(t)+D(t)b^2\), hence \(4D(t)H(t)\le1\). Unary and higher-arity terms are included in the iteration before testing this necessary quadratic condition. A strict violation at a lower iterate rules out convergence inside that radius. The [exact certificate](verify_primitive_window_sphere_rate.py) rounds down rationally at every series evaluation. No finite-size regression is used. The [flagged-word construction](two-pillows-for-flagged-sphere-words.md) transfers inverse radius to the unrestricted all-size growth rate.

With just the four-cell collar the calibrated test gives one-vertex inverse radius at least \(10.4829\) and unrestricted rate at least \(10.6892\). Adding the five-cell wheel gives respective bounds \(10.5218\) and \(10.7270\). Every bound uses one-vertex flag floors only through size 17.

The combined certificate includes unary templates of sizes four through ten, binary templates of sizes five through thirteen as well as the four-cell collar, and ternary templates of sizes eleven through fourteen. Regina regenerates their weights from native sphere-preserving moves and exact automorphism counts. It enumerates the specified increasing-move families. The rate proof needs only these families. Their [unary and binary construction](five-vertex-sphere-templates-for-primitive-reassembly.md) and [ternary construction](joining-any-number-of-spheres-at-a-tree-of-triangles.md) allow every subsequently generated one-vertex sphere to be used again. The one-vertex test at \(10.6067\) exits after 643 iterations. At \(10.8096\) the unrestricted test exits after 789, when the rational lower estimate for \(4D(t)H(t)\) exceeds 1.33. Run `python3 -B worklogs/verify_primitive_window_sphere_rate.py` for the exact inequalities. The optional `--catalogues` flag also rebuilds every template weight using Regina.
