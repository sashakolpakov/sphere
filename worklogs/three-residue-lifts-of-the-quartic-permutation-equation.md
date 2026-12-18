# Three residue classes in the quartic equation

Take $g=3m$ in the [parity-exchanging action](a-quartic-permutation-equation-from-the-two-rails.md) of the flag mother. We use a cyclic block action with $p$ permuting the three blocks and no arrows of $a,b$ between blocks. Concentrate $a$ on residue 0 and $b$ on residue 2. There is an exact equation on $m$ letters with all three transports eliminated in favour of one permutation $X$. Both the numerical reduction and the sheet equations work in the noncommutative order below.

Let $S=(0\,1\,\ldots\,m-1)$, and let $A,B$ be permutations on those $m$ letters with $M(A),M(B)$ noncrossing, where $M(A)$ pairs $2i$ to $2A(i)+1$. The tests are
$$
        S=X^{-3} B X^2 A X^{-3},\qquad S X^2\text{ full}.          \tag{1}
$$
Write $q=X^3(0)$. In $M(B)$ the edge ending at $2q+1$ must start to its left and must have no enclosing edge.

To test the stabilizer put a free label $z_i$ on each $X$ arrow starting at $i$, and use inverse labels for inverse traversals. Read (1) in walking order from right to left, ignoring $A,B$. On the unique trajectory ending at site 0, **omit all three letters of the final $X^{-3}$**. Impose the resulting $m$ words on the $z_i$. For each fixed $A,B$, if $F_m$ numerical permutations pass the tests and give the trivial group then
$$
                         S_{72(12m+1)}\ge F_m/1728.
$$
Allowing all noncrossing $A,B$ also works with the same divisor.

## Proof by simultaneous elimination in the coset action and its lifts

Number $3i+j$ by residue $j$ and coordinate $i$. The long clock $R$ advances the residue by 1 using identity transports except for the step $2\to0$, with transport $S$. Write $a$ as $A$ on residue 0 and the identity elsewhere, and $b$ as $B$ on residue 2 and the identity elsewhere. The expanded matching just inserts adjacent pairs between the old pairs, so the noncrossing conditions are precisely the stated ones. The quartic quotient on residues forces $p^{-1}$ to advance the residue by 1.

Write $U=p^{-1}$ with transports $C_j$ from residue $j$. In the quartic test all lifts of $p$ are by a permutation of sites followed by right multiplication on the extra sheets, with one label per source. Inverting gives arbitrary labels on $U$. Rewrite the equation with its sheet condition as
$$
                        R= U^\circ b U^2 a U .
$$
The circle suppresses the update on the arrow of $U$ **ending** at 0. This is inversion of the last $p$ passage in the original walking order, whose update at source 0 was omitted. In algebraic terms the rewriting solves $p^\circ R p a^{-1}p^2=b$ for $R$, with the other three occurrences of $p$ unchanged.

Starting in residues 0 and 1 gives
$$
                 C_0 C_2 C_1 C_0=1,\qquad
                 C_1 C_0 C_2 C_1=1 .
$$
Thus $C_2 C_1=C_0^{-2}$ and $C_0 C_2=C_1^{-2}$. Multiplying the first identity on the left by $C_0$ and using the second gives $C_1^{-1}=C_0^{-1}$. So $C_0=C_1=X$ and $C_2=X^{-3}$. This deduction and its converse hold for the lifted transports as well.

The remaining residue gives $S=C_2^\circ B C_1 C_0 A C_2$. This is (1) with the prescribed three-letter omission. The inverse step at 0 gives $p(0)=3q+2$, so the special exposed pair is exactly the one specified for $M(B)$. Numerically $Rp^2$ is conjugate to $bU^2a$. Its residue cycle is $0\to2\to1\to0$. The return at 0 is
$$
          X^{-4} B X^2 A=X^{-1} S X^3 ,
$$
conjugate to $S X^2$. This proves both tests. The two solved transport equations eliminate all extra labels since the label on each surviving $X$ arrow can be given arbitrarily before imposing the final residue. Thus the group as presented is the native one, not just a quotient obtained by identifying labels.

## Constraints on a factorial family

In this sector $X^3$ determines $X$ for fixed coefficients, since (1) determines
$$
                     X^2=B^{-1} X^3 S X^3 A^{-1}.
$$
Conversely $X^2$ determines $X$ up to at most $m$ choices. For $D=X^2$ one has
$$
                   X^{-1}(S D)X=D^{-2}B D A.
$$
The left conjugated permutation is a full cycle. Consequently a superexponential family here needs superexponentially many distinct squares and distinct cubes. In particular, internal permutations with $X^2$ or $X^3$ moving at most $O(m/\log m)$ letters give only an exponential inventory even with the two coefficients varying. Specifying the moved set and the permutation there proves the estimate.

[Permutation and free-word checks](verify_three_residue_quartic.py)

## Every odd number of blocks with both coefficients in one return

In fact **there are only two different systems** among these lifts, even allowing the number of blocks to grow. Let $d\ge3$ be odd, $g=dm$, $4r=1\bmod d$, and $R$ the full numerical cycle on $dm$ sites. As before the residue of $U=p^{-1}$ advances by $r$. Name block $i$ by the residue $ri\bmod d$, in increasing order within that residue. Put $a=A$ just on block $-3$ and $b=B$ just on block $-1$, with identity elsewhere. Write $C_i$ for the transport of $U$ from block $i$ to $i+1$. In these names the only nonidentity transport of $R$ is $S$ from $-4$ to 0.

At every block other than $-4$ we have the exact transport equation
$$
                   C_{i+3} C_{i+2} C_{i+1} C_i=1 .
$$
Write the $d+2$ consecutive terms starting at index $-3$. They have period four by comparing neighboring equations, which is valid also with noncommuting sheet labels. The entries at positions 0 and 1 in that list recur at positions $d$ and $d+1$ by the cyclic indices. So the four repeating entries have the form
$$
  \begin{array}{c|c|c|c}
    d\bmod 4 & \text{period from index }-3 & C_{-4}=C_{-1}=Y & s\\
    \hline
    1 & X,\ X,\ X,\ X^{-3} & X & 1\\
    3 & X,\ X,\ X^{-3},\ X & X^{-3} & -1
  \end{array}
$$
Here $s$ is the sum of the exponents over the first $d$ terms. Conversely either repeated list with the indicated congruence satisfies every nonspecial equation.

The one remaining equation and the exposure test are
$$
                 S=Y B X^2 A Y,\qquad q=Y^{-1}(0)
$$
with the leftmost $Y$ update suppressed at target 0, and the pair ending at $2q+1$ in $M(B)$ exposed as above. Indeed $p(0)$ is in block $-1$, and inserting all the other blocks only adds adjacent pairs. To check fullness of $Rp^2$, use $bU^2a$ starting on block $-3$. It advances by two blocks. Its first step uses $A$, then $X^2$, then $B$. No further coefficient is encountered before the return. Across $d$ steps every $U$ transport is used twice, so the first return equals
$$
                    X^{2s-2} B X^2 A .
$$
At $s=-1$ this is conjugate to $S X^2$ as before. At $s=1$ this is $X^{-1} S X^{-1}$, conjugate to $S X^{-2}$.

Consequently for every $d=3\bmod 4$ the smaller equation, full-cycle condition, exposed pair and filled group coincide with the three-residue case. For $d=1\bmod 4$ they are exactly the original quartic system at size $m$ with small permutation $X^{-1}$. These identities include the one suppressed update. The number of valid transports for fixed $A,B$ and a fixed congruence class is independent of the number of blocks. The statement uses the indicated support blocks, which ensure both coefficients occur in a single four-step return.
