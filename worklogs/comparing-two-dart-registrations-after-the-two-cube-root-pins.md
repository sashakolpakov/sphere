# Comparing two-dart registrations after the two cube-root pins

In the [four-port test](one-permutation-and-its-square-on-four-ordered-ports.md),
take \(m=3k\) and a freely chosen registration \(\pi\in S_k\) with
\[
        t(a_i)=b_{\pi i},\qquad t(b_{\pi i})=c_i,\qquad t(c_i)=a_{Li}.
\]
The prescribed permutation \(L\) may have arbitrarily many cycles.
This allows \(t^3=1\) as well as full \(t\).

Consider the following specific attempt to retain \(\pi\) while killing
the last free generators after [two exact pins](reading-a-scalar-copy-permutation-from-short-coarsenings.md).
Subscripts denote copy names and all four parameters \(A,B,C,D\)
below are fixed permutations of the \(k\) indices. Start with
the matching \(\psi_0\) consisting of the pairs
\[
\begin{array}{ll}
 (4_{c_i},3_{a_{Li}}), & (0_{a_i},2_{c_i}),\\
 (4_{a_i},2_{a_{Ai}}),& (0_{b_i},3_{b_{Bi}}),\\
 (2_{b_i},4_{b_{Di}}),& (0_{c_i},3_{c_{Ci}}).
\end{array}
\]
Suppose the coefficient chart has one component on the \(a,c\) copies
and one on the \(b\) copies. Make it connected by switching any two
exits of \(\psi_0\) across its components. At most \(k^2\,16^k\) choices
of \(\pi\) pass for a fixed such coefficient. In particular arbitrary
independent signed registrations on the two comparison systems here
cannot give a factorial lower bound. The estimate applies before
checking the full nonabelian group, and permits any prescribed \(L\).

## Static forest budget

Write \(S=\prod(0\,3\,2\,4)\) on copies and \(T_0=\psi_0^{-1}S\).
Switching exits between components decreases each of \(c(\psi_0)\)
and \(c(T_0)\) by one. Planarity after the switch therefore requires
planarity on the two original components. The forest test uses the
edges from the \(T_0\)-cycle of \(3\) to that of \(2\) on each copy.
The switch identifies one \(T_0\) vertex in each side, so the original
edge sets must already be forests.

On \(a,c\), trace \(T_0\) on the following four sets of starting ports.
The first returns at \(2_a,3_a,0_c,0_a\), respectively, are
\[
                         A,\quad LA^{-1},\quad C^{-1},\quad CL^{-1}.
\]
The other four port types are on these cycles. The \(a\)-forest has
vertices indexed by cycles of \(A,LA^{-1}\); its components correspond
to the \(h=o(A,L)\) joint orbits. It has \(k\) edges. Hence
\[
 k+h\le c(A)+c(LA^{-1})\le k+2h-c(L).
\]
The upper bound is the permutation cycle inequality. As \(h\le c(L)\),
equalities hold, \(h=c(L)\), and \(A\preceq L\) in transposition
length. The \(a\)-forest has one tree on every \(L\)-cycle.
The \(k\) edges of the \(c\)-forest go from those trees to the
\(c(CL^{-1})\) vertices of the fourth type. After contracting the
trees this is connected: the edge from \(3_{c_i}\) joins the
\(CL^{-1}\)-cycle of \(i\) (up to a cyclic choice of starting site)
to the \(L\)-cycle of \(i\). The generated partition is the single
orbit of \(\langle L,C\rangle\) since \(A\) already preserves
all \(L\)-cycles and the \(a,c\) coefficient chart is connected.
Thus \(|CL^{-1}|=c(L)-1\). In a shortest transposition factorization
these \(c(L)-1\) transpositions must join the \(L\)-cycles to a tree.
In particular \(C\) is full.

On the \(b\) copies the \(T_0\) cycles starting at \(0_b,2_b,3_b\)
are indexed by the cycles of \(B^{-1},D^{-1},BD\).
Planarity says \(c(B)+c(D)+c(BD)=k+2\).
The \(k\) forest edges join the classes of \(D\) to those of \(BD\);
this graph is connected by transitivity of \(B,D\). Hence
\(c(D)+c(BD)=k+1\), so \(B\) is full and \(D^{-1}\preceq B\).

## Two systems on the remaining free generators

The first two displayed pairs coincide with the variable edge matching
of the four-port test. The corresponding singleton words kill every
arrow out of \(c_i\) and set the arrow out of \(b_{\pi i}\) to the
inverse of the arrow \(g_i\) out of \(a_i\). This leaves precisely
\(k\) free variables before the other returns. The union of the two
matchings on the remaining slots consists of alternating polygons.
Introduce one potential per \(\psi_0\)-pair, pinning one per polygon.
The incoming labels are differences of these potentials, equivalently
their oriented products around the polygons equal one.

Put
\[
       M=\pi^{-1}B\pi,\quad N=\pi^{-1}D^{-1}\pi,\quad
       R=A^{-1}L,\quad P=LC^{-1}.
\]
After eliminating the potentials on the \(b\)-pairs, the two systems
are exactly
\[
            u_{Mi}g_{Mi}=u_{Ri}g_i,\qquad
            v_{Ni}g_{Ni}=v_{Pi}g_i.
\]
For the first formula use potentials \(u_i\) at \(4_{a_i}\) and
\(w_i\) at \(0_{b_{\pi i}}\). The edge labels give
\(w_{M^{-1}i}=u_i g_i\), \(w_i=u_{Ri}g_i\).
For the second use \(z_i\) at \(0_{c_i}\) and \(s_i\) at
\(2_{b_{\pi i}}\). They give \(z_{C^{-1}i}=s_{Ni}g_i^{-1}\)
and \(s_i=z_{L^{-1}i}g_i\). Set \(v_i=z_{L^{-1}i}\).

For two permutations \(M,R\), the first system yields at most
\(c(MR^{-1})-o(M,R)\) independent abelian equations on \(g\).
In fact the \(u\) differences telescope around each \(MR^{-1}\)-cycle
and summing all the resulting rows on a joint orbit gives zero. Thus
its rank is at most
\[
                 |R|-\big(c(M)-o(M,R)\big)-2g_{M,R},
\]
where \(2g_{M,R}=k+2o(M,R)-c(M)-c(R)-c(MR^{-1})\ge0\).
Reaching \(|R|\) requires \(R\preceq M\), by the equality in the
cycle inequality within each \(M\)-cycle. The same statements apply
to \(N,P\).

Switching two coefficient exits cuts or joins two original return
words. Their total exponent sum across the affected returns stays
fixed. This changes the span of all abelianized return rows by at most
one dimension before or after imposing the old square equations.
Therefore a pass after the switch requires rank at least \(k-1\) on
the \(g\) before it. But the sum of the two rank budgets is
\[
                     |R|+|P|=k-1-|A|.
\]
Thus \(A=1\), both budgets are reached, and
\[
                         L\preceq M,\qquad P\preceq N\preceq M.
\]
The known \(L,P\) together are transitive. Record their noncrossing
cycle systems in the order of the unknown full cycle \(M\) starting
at one fixed site. There are at most \(4^{2k}\) pairs of records.
A starting image and the recorded permutations recover all indices
by transitivity, giving at most \(k\) possible \(M\) per record.
Since \(B\) is full, at most \(k\) conjugators \(\pi\) yield that
\(M\). This proves the estimate.
