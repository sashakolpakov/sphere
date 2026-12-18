# Cubic factorizations in three square-root rails

Let $T:j\mapsto j+1\pmod h$ and $P^3=Q^3=1, PQ=T^{-1}$. The following $18h$-sheet square-root registration remembers the ordered pair $P,Q$. Its $C$-cycle count is $4h$ or $4h+2$, while $a$ has at least $h$ cycles. Even after filling every $a$-return, every $C$-return and every $E$-return, the stabilizer has free abelian rank at least
\[
                     h+1-c(P)-c(Q)-5.
\]
These are obstructions for this family in the [clock test](the-triangular-stabilizer-of-two-schreier-clock-words.md). The separate $a$-returns here are all imposed, including when $a$ has several cycles.

## The permutations

The letters $A,B,D$ indicate the three respective residues modulo three in the full numerical cycle $b$. An address on a rail is $3i+t$, with macro index $0\le i<2h$ and phase $0\le t<3$. Split macro indices into two halves of length $h$. Use $p=P$ on the first half and $p=Q$ on the second in their common local numbering. Put
\[
 r(A_{i,t})=B_{pi,t+2},\qquad
 r(B_{pi,t})=A_{i,t-1},
\]
with phases modulo three. On $D$, send the first half to the second with displacement $+2$ and the second to the first with displacement $-1$, on the address modulo $3h$. Then $r^2$ cycles the triples on $A,B$ and advances by one position within each half of $D$. Set
\[
       E=b^{-3}r^2,\qquad C=b^{-1}r,\qquad a=CE^{-1}.
\]
On each of $A,B$, $E$ decrements the macro index on phase 2 and fixes the other phases. On $D$ it exchanges the last positions of the two halves. Thus $|E|=4h-1$. The clock and named rails recover $P,Q$ directly from $r=bC$.

## Computing the first returns

First wrap the numerical clock separately on each half, obtaining $b_0$. Let $E_0$ decrement the phase-2 macros separately within each half of $A,B$ and fix $D$. Work with $C_0=b_0^{-1}r, a_0=C_0E_0^{-1}$. These reference permutations are only used to read the cycles.

On $A$, $C_0$ acts by $(i,t)\mapsto(pi,t+2)$. Every cycle has length three and contains one phase-2 site. There are $2h$ such cycles. The return of $a_0$ on the phase-2 sites advances once in each half, since $p^3=1$. Thus $a_0$ has two cycles there.

On the other rails, $C_0$ alternates $B,D$. Two steps switch halves on $B$ and preserve phase. Write $d=[t=0]$. The map from the first half to the second on the macro address is $T^dP^{-1}$. The reverse map is $T^{d-1}Q^{-1}$. Indeed the inverse $B$-to-$A$ registration changes the phase by $-1$ within its own triple, so wrapping contributes $+3d$ to its address. The backward numerical step then subtracts one. The $D$-shift adds two in the first half and subtracts one in the second. Four steps on the first half of $B$ therefore induce $T^{d-1}Q^{-1}T^dP^{-1}$. At phases 1 and 2 this is the identity. At phase 0 it is $Q^{-1}TP^{-1}=Q^{-2}P^{-2}=QP$, a full cycle. Hence $c(C_0)=4h+1$.

For $a_0$ the same readout holds on phases 0 and 1. At phase 2 there is one extra $T$ before leaving each half of $B$, giving $T^{-1}Q^{-1}TP^{-1}T=PTP^{-1}T$. This is conjugate to $Q^{-1}P Q^{-1}$ and hence to $PQ$, using $T=Q^{-1}P^{-1}$ and $P^3=Q^3=1$. It is full. Thus $c(a_0)=h+4$.

The actual $b$ joins the two cycles of $b_0$ by one transposition. Consequently $c(C)=4h$ or $4h+2$. The actual $E$ differs from $E_0$ by three transpositions, one on each rail. The transposition distance between $a$ and $a_0$ is at most four. This gives $c(a)\ge h$, independent of the registration.

## Surviving flow

Take a rational vector $x=(x_j)$ whose sum on each $P$-cycle and each $Q$-cycle vanishes. The bipartite incidence graph of these two partitions is connected because $PQ$ is full. Its oriented incidence matrix therefore gives
\[
                \dim\{x\}=h+1-c(P)-c(Q).
\]
Give the $r$-step out of $A_{i,t}$ value $x_i$ in the first half and $-x_{Qi}$ in the second, with $i$ now in local half coordinates. Give the $r$-steps out of $B_{pi,t}$ the opposite value to the corresponding $A$-step. All $D$-steps and numerical steps have value zero. Every $r^2$- and $E$-step then has value zero. Distinct $x$'s give distinct based characters before the $a,C$ equations, because the actual full $b$ accesses every $r$-step at zero cost. [General root-pair flow](the-flow-quotient-of-permutation-square-root-registrations.md)

In the reference table the $A$-returns vanish by the cycle sums on $P,Q$. At phase $t$, a four-step $C_0$ segment on $B,D$ out of first-half macro $j$ reads
\[
             -x_{P^{-1}j}+x_{T^dP^{-1}j}.
\]
This vanishes at phases 1 and 2. Phase 0 traverses a full macro cycle, and its complete sum vanishes. The $a_0$-rows agree on phases 0 and 1. On phase 2 the corresponding segment reads $-x_{P^{-1}Tj}+x_{TP^{-1}Tj}$, again summing to zero on a full cycle.

For $C$, the value at each starting sheet always equals the value of its $r$-step. For $a$, reindex the starting sheets by $E^{-1}$. Its successor now reads $E^{-1}C$, with that same fixed array of values. Use $E_0^{-1}C_0$ in the reference table. One transposition of a successor merges or splits two cycle sums and costs at most one additional linear constraint. The $C$- and reindexed $a$-systems differ from the reference by at most one and four transpositions respectively. This proves the asserted rank bound.

## Number of registrations with no fixed sites in either factor

Let $h=3u$ with $u$ odd. For a prescribed $T$, the number $M_h$ with cycle types $P,Q\sim 3^u$ satisfies
\[
      M_h=(2+O(1/h))\frac{h!}{3^{2u}(u!)^2},
      \qquad \log M_h=\tfrac13 h\log h+O(h).
\]
Each has initial flow dimension $h/3+1$. Simultaneous conjugation preserving the full clock loses at most $18h$ named readings.

The class factorization formula at a full cycle restricts to the hook characters of the symmetric group. For $K\sim3^u$, the exterior powers of the standard representation give
\[
 \sum_r\chi_r(K)z^r=(1+z^3)^u/(1+z)
   =(1-z+z^2)(1+z^3)^{u-1}.
\]
The degree of the $r$-th hook is $\binom{h-1}{r}$ and its value at the full cycle is $(-1)^r$. Thus the stated factorial factor is multiplied by $\sum_{r=0}^{h-1}(-1)^r\chi_r(K)^2/\binom{h-1}{r}$. [Frobenius formula and the long-cycle hook evaluation, Proposition 2.1 and Section 2](https://dmtcs.episciences.org/en/articles/6382/download)

The two endpoint terms are both one. For $r=3j+s$, $s=0,1,2$, the numerator is $\binom{u-1}{j}^2$. By symmetry it suffices to bound the sum of absolute middle terms for $1\le r\le(3u-1)/2$. Split the $3u-1$ objects into sets of sizes $u-1,u,u$ and choose $j,j,j+s$ from these. The term is at most $1/\binom{u}{j+s}$. At most three terms have $j+s=1$. For $u\ge7$ the rest have $2\le j+s\le u-2$, so their combined contribution is $O(1/u)$. Stirling's formula gives the logarithmic expression.

[Independent permutation, signed readout, seam and class-count checks](verify_cubic_square_root_rails.py)
