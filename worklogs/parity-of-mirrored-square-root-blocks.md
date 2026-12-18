# A parity bound for mirrored square-root blocks

Let $b$ be a full cycle of degree $3L$. Its cube has three rails $A,B,D$ with $L$ positions each, in numerical order modulo three. Partition each rail into the same $k$ consecutive nonempty intervals, with lengths $\ell_i$ and phase $t$ modulo $\ell_i$ on interval $i$. Here $k$ is even. Let $p$ be any fixed-point-free involution with $\ell_{pi}=\ell_i$. Choose residues $f_i,g_i$ modulo $\ell_i$ subject only to $g_i+g_{pi}=1\bmod \ell_i$. Define the following square root, writing macro indices as subscripts.
\[
  r(A_i,t)=(B_{pi},t+f_i),\qquad
  r(B_{pi},t)=(A_i,t+1-f_i),\qquad
  r(D_i,t)=(D_{pi},t+g_i).
\]
Thus $r^2$ advances one phase in every interval on all three rails. Set $E=b^{-3}r^2, C=b^{-1}r, a=CE^{-1}$ as in the [two-clock test](the-flow-quotient-of-permutation-square-root-registrations.md). Write the phase-cycle counts as follows.
\[
 G_{\{i,pi\}}=\gcd(\ell_i,f_i+f_{pi}),\qquad
 H_i=\gcd(\ell_i,g_i-f_i).
\]
Then $|E|=3k-3$, and the exact number of $C$-returns is
\[
           c(C)=1+\sum_{\{i,pi\}}G_{\{i,pi\}}+
                       \sum_i(H_i-1).
\]
Whenever the required equality $c(C)=|E|+1$ holds, the other clock has at least $k/4-3/2$ cycles. In particular a bounded number of transposition changes to $a,C,E$ cannot turn these mirrored arrays into passing full-clock registrations as $k\to\infty$. This allows the two shifts to vary separately at every matched pair and the matched pairs to have different lengths.

On $A$, $C$ takes $(i,t)$ to $(pi,t+f_i)$, giving $G_{\{i,pi\}}$ cycles per pair. The $E$-moves are precisely one cyclic permutation of the final sites of all intervals on each rail. At most two sites in this pair can therefore have an $E$-move. At least $(G_{\{i,pi\}}-2)_+$ corresponding $C$-cycles persist verbatim in $a$.

On $B,D$, follow $C^2$ between visits to $B$. With the numerical predecessor wrapped separately inside each interval, its local successor on $B_{pi}$ is $t\mapsto t+g_i-f_i$. Restoring the actual numerical order changes precisely the arrow leaving phase $t=f_i-1$ there. Its new target is the former target of the exceptional arrow in block $p(i-1)$, with block indices modulo $k$. Indeed the predecessor out of phase zero on $A_i$ lands on the final phase of $D_{i-1}$. Its $r$-step reaches phase $g_{i-1}-1$ in $D_{p(i-1)}$, which the next numerical step reads on $B_{p(i-1)}$. The $k$ selected local cycles consequently make one cycle. The other $H_i-1$ cycles on $B_{pi},D_i$ persist. At most two of them use a final site of $B_{pi}$ or $D_i$, so at least $(H_i-3)_+$ survive verbatim in $a$. This also proves both cycle counts above.

Write $S=\sum(G-2)+\sum(H-3)$. Thus $c(C)=3k+1+S$, and the required count forces $S=-3$. In every pair it is impossible to have simultaneously $G=2$ and $H_i=H_{pi}=3$. The first equality forces even $\ell_i$ and an even $f_i+f_{pi}$. The other two make $g_i-f_i$ and $g_{pi}-f_{pi}$ odd since their gcd with the even modulus is odd. Adding gives $g_i+g_{pi}-f_i-f_{pi}$ even, whereas $g_i+g_{pi}=1\bmod \ell_i$. Thus $\sum|G-2|+\sum|H-3|\ge k/2$. The disjoint surviving cycles counted above have total at least half the sum of this absolute deviation and $S$, proving the bound. More generally if the cycle equality misses by at most $s$, the same argument gives $c(a)\ge k/4-(3+s)/2$.

[Verifier for unequal lengths, local shifts, the full cycle count and the lower bound on surviving cycles](verify_mirrored_root_block_parity.py)
