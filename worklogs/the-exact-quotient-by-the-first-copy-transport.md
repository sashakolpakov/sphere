# The exact quotient by the first copy transport

Use the [two cubic transports](two-cubic-transports-over-the-same-split-coefficients.md) in the flag mother $\Gamma=A_4*_{C_3}S_3$. Suppose $r,s$ are involutions and $B X B^{-1}=s$ numerically, with $X=srs$ and $B=rsA$. The [triangle action with $B,s$ pure](triangular-orbits-of-the-second-cubic-transport.md) is the **exact quotient** of the $7m$-letter group by the normal closure of the $m$ labels on $A$.

In particular, for every rigid relative action, the full word test is equivalent to killing the $A$ labels alone. There is no residual unknown group after those labels vanish. The numerical return must still be checked independently. We also reduce the unrestricted labels to two equations on two transports.

## Normal form before taking the quotient

Work in labelled right permutations, composing in traversal order. A pure transport has identity labels. Keep $r,s,X,\ell,I,J$ pure. Begin with independent labels on $A,N,E,F,C,G,S$ as in the [seven equations](two-cubic-transports-over-the-same-split-coefficients.md#full-check-and-recovery). Define
$$
 B=rsA,\quad U=B C^{-1},\quad R=U s,\quad V=X C^2 U^2 X,\quad
                G=s C V s r C^{-2}s .
$$
Only the labels on $A,C$ are free. The two remaining equations are
$$
             G r G^{-1}=R,\qquad
             \ell ((A\ell)^2)^*=I V J.                             \tag{1}
$$
As before, the star deletes the first label when starting the square at 0. No labelled cube or conjugation equation is assumed beyond (1).

For the reduction, rows 6 and 3 give
$$
       E=N S C^{-1} s,\qquad G r G^{-1}=r S C^{-1} s .
$$
Comparing rows 1 and 2 now gives $S s S=S A$, hence $S=sA$. This is the first equation of (1) since $r S=B$. Use row 5 to solve $F=s C^2 r N^{-1}$ and row 2 to solve $G=s C A F^{-1}$. Abbreviate $A N s$ temporarily by $V'$. Then
$$
       G=s C V' s r C^{-2}s .
$$
Row 4 reads $F E=r S E s$. On substitution the sides become $s C^2 R$ and $rs V' A C^{-1}$. Since $A C^{-1}=s r U$, this gives
$$
            C^2 U s=X V' X s U .
$$
We have $R^2=1$ by the first equation of (1), so $sUs=U^{-1}$ even with labels. Consequently $C^2U^2=X V' X$ and $V'=V$. This solves $N=A^{-1} V s$ and leaves precisely row 0, the second equation of (1). All substitutions are reversible.

## Suppressing the labels on $A$

Suppose now $A$ is pure. Then $B$ is pure and the second equation of (1) makes $V$ pure. Its numerical value is $A^{-1}$, since numerically $N=A^{-1}(sA)^{-1}$ and $V=A N s$. Thus
$$
                   C^2 U^2=X A^{-1} X=B^{-1}
$$
where $A=X B X$ holds for pure transports by $B X B^{-1}=s$. Also
$$
              G=s C B^{-1} C^{-2} s
               =s U^{-1} C^{-2}s=R C^{-2}s .
$$
Substitute into the first equation of (1) and conjugate by $R$ to obtain
$$
             R=C^{-2} X C^2=U^2 B X B^{-1} U^{-2}=U^4 s .
$$
Here $C^{-2}=U^2 B$ follows from $C^2 U^2=B^{-1}$. Since $R=U s$, we have $U^3=1$. Then $C^2=B^{-1} U=C^{-1}$, so $C^3=1$ too. These are the complete relative equations.

Conversely a relatively labelled solution satisfies $C^2U^2=C^{-1}U^{-1}=B^{-1}$. Thus $V=A^{-1}$ is pure, and the calculations just given in reverse prove both equations in (1). The labels are recovered by $C=U^{-1}B$ and the five solved transports. These constructions work in every coefficient group, in particular each universal presented group, and are inverse on generators. This proves the quotient claim without abelianization.

For the [thirteen-site chart](a-thirteen-site-triangular-chart-for-the-universal-twisted-square.md), the quotient on its sites is therefore the pure twisted-square group, whenever the numerical data extend to the two-transport table. The relative reduction cannot by itself show that a given extension kills the first transport. In fact setting $r=s=1$ and $C=A$ numerically gives an example where (1) has $C=A$ even with labels and $V=A^2$. The relative group is trivial but the remaining group is the whole original fixed-origin cubic test.

[Word and quotient checks](verify_first_transport_quotient.py)
