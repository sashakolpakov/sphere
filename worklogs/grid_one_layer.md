# Complete elimination on two layers of the commuting grid

Use the notation of [the commuting grid](commuting_grid.md).
Permutations act rightmost first. On n sites let P,U be arbitrary
permutations. Put H=P² and K=P U. Require H,U transitive and
\[
                      cH+cU+c(HU)=n+2 .
\]
Use one group letter e_i per site. Impose
\[
             e_i e_{Pi}=e_{P^2 U i}e_{P U i}                     \tag{1}
\]
for every i. At a fixed site of U this just says \(e_i=e_{P^2i}\).
For each K-cycle of length l, choose any coprime integers a,b,
and impose at one of its sites i
\[
       (e_i e_{K^{-1}i}\cdots e_{K^{1-l}i})^a (e_i e_{Pi})^b=1.    \tag{2}
\]
Write w for the sum of \(|a|l+|b|\) over these cycles.

The number of simultaneous conjugacy classes of pairs (P,U) for which
some such choice at cost w gives the trivial group is at most
\[
                   48\cdot4320^{2n} S_{4(19n+w)} .
\]
For even cycles of P this gives the
[local pair test](local-pair-slopes-in-the-cubic-mother.md)
in the notation \(T=P,\ S_{\rm old}=K^{-1} P^{-1},\
D_{\rm old}=P^2,\ K_{\rm old}=K^{-1}\), when
\(a=1,\ b=-t_C\). Here arbitrary primitive slopes are allowed on all
cycles. There is no parity restriction on P.

## Proof

On 2n names (i,t) with t modulo 2 take
\[
 S(i,t)=(i,t+1),\quad W(i,t)=(P i,t+1),\quad
 \mathcal K(i,t)=(A_t i,t),\qquad A_0=1,\quad A_1=K .
\]
S,W commute. The first return of W to layer zero is H, hence cW=cH.
The permutation \(S\mathcal K^{-1}W\mathcal K\) acts by
\(U^{-1}\) at layer zero and HU at layer one. Thus transitivity and the
cycle equality follow exactly from those for H,U.

On every layer-zero singleton use slope (1,0) to set \(E_{i,0}=1\).
At layer one use (a,b) as in (2). Put \(e_i=E_{i,1}\).
The first grid words give \(D_{i,1}=e_i e_{Pi}\) and
\(D_{i,0}=D_{i,1}^{-1}\). The second words at layer zero are identities,
and at layer one they say
\[
        D_{K^{-1}i,1}=e_i^{-1} D_{i,1} e_i=e_{Pi} e_i .
\]
Putting Ki for i gives (1). The remaining slopes give exactly (2).
All substitutions are reversible. The total slope cost in the grid
test is n+w. Mark layer zero by a subset of the 2n sites to recover
P by SW and K from layer one via S. This recovers U also and gives
the claimed bound.
