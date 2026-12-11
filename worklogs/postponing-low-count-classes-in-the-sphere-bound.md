# Postponing classes with few earlier neighbours

Let \(H_N\) count unlabelled generalized triangulations of rational homology three-spheres with \(N\) tetrahedra. For each \(\epsilon>0\) there is a constant \(C_\epsilon\) with

\[
 S_N\le H_N\le C_\epsilon^N N^{(8191/28380+\epsilon)N}.
\]

This lowers the previous coefficient \(97/336\) by \(19/264880\). We use the same meridian diagram, rooted planar blocks, and seed decoder as in the [four-neighbour peeling bound](four-neighbour-peeling-in-the-sphere-count.md). The estimate below changes only the order of quotient classes in a block.

In the notation of that proof, let a step remove \(k\) raw nonroot vertices from a planar block with \(m\) edges, and put \(D=3k-m\). There are \(u\) new classes of single occurrence and \(v\) of multiple occurrence. Write \(f=u+v\). These classes have quotient degree at least \(d=4\) and \(d=8\), respectively, and \(k\ge u+2v\). Old classes include the attachment vertex class. A class with \(r\) earlier neighbours costs at most \(p(r)=1/((r+1)(r+2))\) in the expected seed count.

## Four further orders from one greedy order

Put the old classes first and perform maximum-adjacency growth. For every new class \(x\), record its number \(r(x)\ge1\) of earlier neighbours in this order. For fixed \(s\), a new vertex has at most \(s+1\) earlier neighbours whose recorded counts are at most \(s\). Indeed, just before the last such neighbour was selected, the vertex itself was eligible and had at most \(s\) earlier neighbours by the greedy choice.

Keep the old classes in front. Place all new classes with \(r>s\) in their original order, then place the others in reverse original order. In this new order the number of earlier neighbours is at least

\[
 T_s(d,r)=
 \begin{cases}
 \max(0,d-r),&r\le s,\\
 \max(0,r-s-1),&r>s.
 \end{cases}
\]

A postponed vertex sees all its formerly later neighbours before itself. Each other vertex loses at most the \(s+1\) earlier neighbours just counted. This argument permits a zero earlier-neighbour count in the new order. It keeps the old attachment class first, as required by the decoder. Group all occurrences of a new class together when realizing any of these quotient orders on the block.

For the certificate, put

\[
 G_s(d,r)=(d+s+1-2r)\mathbf1_{r\le s}-(s+1),
 \qquad G_*(r)=4\mathbf1_{r=1}-2 .
\]

In the original greedy order, \(\sum_xG_s(d_x,r_x)\le0\). Indeed a low-count class \(x\) has at least \(d_x-r_x\) later neighbours. Those later neighbours that are themselves low-count receive at most their recorded counts from earlier low-count classes. Each other later neighbour receives at most \(s+1\). Taking the uniform degree lower bound four with \(s=1\) gives \(\sum_xG_*(r_x)\le0\).

## An exact certificate

Let

\[
 A=8191/56760,\quad C=423/9460,\quad B=3C/2,
 \qquad a=423/473 .
\]

Give weight \(a\) to the previously proved planar order with bound \(13u/180+4v/45+D/20\). Give the four new orders, for \(s=1,2,3,4\), the respective weights

\[
 h=(846/101695,\ 143997/20339000,\ 21786249/4840682000,\ 3249373/968136400).
\]

Give the remaining weight \(h_0=1-a-\sum_s h_s>0\) to the original greedy order. Define \(q_4=13/180\), \(q_8=4/45\), and \(t_4=1\), \(t_8=2\). For \(d\in\{4,8\}\) and every \(r\ge1\),

\[
 a q_d+h_0p(r)+\sum_{s=1}^4 h_s p(T_s(d,r))
 \ \le\ t_d(A-3C)+B +\sum_{s=1}^8\lambda_s G_s(d,r)+\lambda_*G_*(r),
\]

where \(\lambda_*=13/85140\) and

\[
 (\lambda_1,\ldots,\lambda_8)=
 (23/665640,\ 2203/61017000,\ 184163/1659662400,\ 0,
 74815109/193627280000,\ 20392123/145220460000,\ 0,\ 51588857/193627280000).
\]

This is a finite rational inequality: for \(r\ge9\) the right side is constant and the left side is nonincreasing. The [exact verifier](verify_postponed_sphere_seed_bound.py) checks the eighteen cases \(d\in\{4,8\},\ 1\le r\le9\).

Summing over classes drops the nonpositive greedy terms. The remaining deficit charge is \(aD/20=CD\). Since \(A-3C>0\), one of the orders has cost at most

\[
 (A-3C)k+Bf+CD=Ak+Bf-Cm .
\]

For the individual degree-\(r\) peeling steps, \(p(r)\le A+B-Cr\) and \(0\le A-Cr\) for \(1\le r\le3\). Over the entire diagram this gives

\[
 W/2+A(U-K)+B(2e-W)-CL
 \ \le\ 2Ag+(1-2A)b
\]

using \(L\ge3(e-b)\), \(K\ge W\), \(U\le2g\), \(W\le2b\), and \(2B=3C\). The existing normalization gives \(g=N+o(N)\), \(b=o(N)\). The seed registrations therefore give the displayed factorial exponent at the original tetrahedron count.
