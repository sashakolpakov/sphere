# Independent terminal sources in a four-copy cubic clock

Start with any perfect matching \(D\) on a numbered clock with successor \(L\), with \(k\) pairs. Put \(F=LD\) on the \(2k\) ends and cut the edge returning to a chosen root in each \(F\)-cycle. Write \(T_{i,Fi}=1\) for the uncut edges and set all other entries to zero. Then \(U=(1-T)^{-1}\) is the inclusive forward path sum. Let \(S_{i,e}=1\) if \(i\) is an end of pair \(e\), and \(J\) be the binary chord interlacement matrix. All matrices below are over \(\mathbb F_2\), unless signs are specified.

There is a linear-size cubic clock for every choice of independent bits \(\xi_i\) at the ends. Its full native group is trivial for *every* such choice. Its coefficient Euler equality holds exactly when
\[
 J=J(B+B^t)J,\qquad B=S^t U\,\operatorname{diag}(\xi_i)\,S.             \tag{1}
\]
The criterion is linear in the \(2k\) bits. Its solutions describe planar reorderings of the dual rotations. This gives an exponential inventory for the passing templates of this type.

## The clock and its native group

Orient each pair, with its two old ends now denoted \(i,j=Di\). Replace the site \(i\) by consecutive active sites \(A_1,A_2,A_3,A_4\) and the site \(j\) by \(B_4,B_3,B_2,B_1\). Match \(A_h\) to \(B_h\) and use signed letters \(a_h,a_h^{-1}\). Initially put a single fixed site in every gap *within* the two lists. Omit the fixed site between \(A_1,A_2\) if \(\xi_i=0\), and between \(B_4,B_3\) if \(\xi_j=0\). In the external gap before each chosen \(F\)-root put one fixed site. All other external gaps have their ordinary successors. A fixed site carries the identity and has no native row.

Let \(X_i=a_1,\ X_j=a_4^{-1}\) be the first letters of the two lists. The two middle rows give \(a_2=a_3=1\). Thus the row for \(a_1\) identifies \(X_i\) with \(X_{Fi}\) on an uncut edge, and kills \(X_i\) on a cut edge. The row for \(a_4\) does the same for \(X_j\). This uses ordinary group elimination. The products need not commute. Following the resulting paths kills all generators. The fixed sites can subsequently be replaced by four matched sites each, preserving the group and Euler test. Marking the first sites, the inserted sites and an origin costs at most exponentially many choices and recovers the original matching. [Full cubic clock and fixed-site replacement](one-perfect-matching-on-the-full-cubic-clock.md)

## The exact inhomogeneous rows

Orient all four copies from the \(A\)-list to the \(B\)-list. In the integer successor matrix the internal block on this pair is
\[
 I_4+(1-\xi_i)E_{12}+(1-\xi_j)E_{43}.
\]
The second entry is positive since the successive \(B\) sites both carry negative signs. For the interlacement test, assign the same binary source \(w_e\) to each of the four rows of old pair \(e\). The middle equations give \(a_2=a_3=w_e\). The first and last imply, with \(X_j=a_4\) additively in characteristic two,
\[
 X_i=T_{i,Fi}X_{Fi}+\xi_i w_e,\qquad
 X_j=T_{j,Fj}X_{Fj}+\xi_j w_e .
\]
Hence \(X=U\operatorname{diag}(\xi)Sw\). The sum of all four observed variables of pair \(e\) is \(X_i+X_j\), because the two middle variables cancel. Thus \(B\) in (1) is exactly the compressed inverse of the expanded successor matrix on these sources and observations. In particular a cut removes just its continuation term, independently of the source bit there.

The four copies within a packet do not interleave. Copies in distinct packets interleave exactly when their originals do. If \(E_{(e,h),f}=1\) exactly when \(e=f\), the expanded interlacement is \(E J E^t\) and the calculation just gave \(E^t H^{-1}E=B\). The expanded signed matrix is nonsingular by the native elimination. The signed successor criterion, and the injectivity of \(E\), prove (1). [Successor and interlacement identity](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md)

## A planar decoding of the linear test

Regard the cycles of \(F\) as vertices and the pairs of \(D\) as edges of a connected graph. The circulation space \(C\) consists of binary edge vectors whose incident values sum to zero at every vertex, counting both ends of a loop. We have \(C=\operatorname{im}J\). Indeed let \(p_i(x)\) be the sum of \(x_{[h]}\) on the sites strictly before \(i\) in the numbered clock. Then
\[
                   p_i(x)+p_{Fi}(x)=(Jx)_{[i]}.
\]
This proves the inclusion by telescoping. The dimensions agree by \(\operatorname{rank}J=k+1-c(F)\).

For any circular orders \(G\) of the ends at the same vertices, give each cycle a temporary origin and set on \(C\)
\[
 \Phi_G(u,v)=\sum_g\sum_{i<_{g}j}u_{[i]}v_{[j]}+\sum_e u_ev_e .
\]
Moving an origin across one dart leaves this form unchanged by zero divergence. For the original order we have
\[
                        \Phi_F(Jx,Jy)=x^tJy.
\]
Indeed the sum of the \(Jx\) values before \(j\) at its \(F\)-vertex is \(p_j(x)+p_{\rm root}(x)\). The root contribution vanishes upon summing against \(Jy\). At the two ends of \(e\) the two \(p_j(x)\) values add to \(x_e+(Jx)_e\). The final dot product cancels the resulting \((Jx)^tJy\).

Scan each rooted \(F\)-list in order. Place its next dart at the front when its bit is one and at the back otherwise. Call the resulting rotations \(G\). The comparison of \(i<j\) flips precisely for \(\xi_j=1\). Consequently \(\Phi_F(u,v)+\Phi_G(u,v)=u^t(B+B^t)v\). The diagonal in the inclusive path sums cancels. Thus (1) is equivalent to \(\Phi_G=0\) on \(C\).

For completeness this last condition is precisely the permutation Euler equality for \((D,G)\). Contract a nonloop spanning-tree edge \(e\) joining orders \(e,A\) and \(\bar e,B_0\). The new rotation is their concatenation \(A,B_0\). The sums on \(A\) and \(B_0\) each give the value on \(e\) by zero divergence. Thus their new cross term equals the vanished dot term \(u_ev_e\), and the two contributions from the old initial darts cancel. The form and circulation space identify through contraction. The face count is preserved by bypassing the two deleted ends in the \(DG\)-cycles (with the single empty residual vertex assigned one face). After all tree edges are contracted there is one vertex, and on distinct edge unit vectors the form is exactly the parity of alternation of their ends. On the diagonal it is zero. Hence its rank is the interlacement rank of the residual circle, which is its permutation Euler deficit.

A passing record therefore gives an anonymously rooted planar permutation map \((D,G)\). For each vertex specify the old initial dart, the two parts of the deque in the final rotation, and the binary sequence of prepend/append operations. This recovers \(F\) up to exponentially many choices in the total number of darts. The vertex origins and split positions also cost at most exponentially many altogether. Then \(L=FD\) recovers the numbered clock up to its origin. Rooted planar maps have an exponential inventory, so the same is true here. The argument applies for any original cycle lengths of \(F\). [Checks of the local gates, matrix compression and rotation test](verify_four_copy_cubic_clock.py)
