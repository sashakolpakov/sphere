# Two characters and a cycle determinant in the eight-cycle mother

Use the [uniform $C_8*C_2$ action](a-uniform-eight-cycle-in-the-two-block-mother.md).
On $m$ indices let $U,V$ be involutions, $T$ a permutation,
$$
 \langle U,V,T\rangle\ \text{transitive},\qquad
 c(U)+c(V)+c(UT)+c(T^{-1}V)=2m+2 .
$$
We seek $p$ with
$$
 p T p=V p^3 U,\qquad
 \langle x_i\mid x_i x_{p i} x_{p^2 i}=x_{U i}x_{T p U i}\rangle=1.       \tag{1}
$$
Every pass needs a fixed point in at least one of $U,V$. In the order-three search the most tightly balanced even-cycle inventory is impossible above six indices, even if its two signed incidence matrices have maximal rank.

## An alternating path is necessary

Include isolated vertices as paths and common transpositions as alternating circuits. Let $g$ count the circuits of $U,V$ and $h$ their paths. Put
$$
       H=UV,\qquad D=UT,\qquad E=T^{-1}V.
$$
Then $DE=H$, $c(H)=2g+h$, $c(U)+c(V)=m+h$ and $c(D)+c(E)=m+2-h$.
On the $k$ orbits of $D,E$ the cycle inequality gives
$$
                m+2+2g=c(D)+c(E)+c(H)\le m+2k .
$$
Each circuit joins at most two of these orbits since it consists of two $H$-cycles interchanged by $U$. Each path lies within one orbit. These joins connect the orbits because $U,D,E$ generate the coefficient action. Hence $k=g+1$, the joins are a tree and the cycle inequality is tight in each orbit.

If $h=0$, colour the orbits by the two parts of this tree. The colour $f_i\in\mathbb F_2$ is reversed by $U,V,T$ since $U$ crosses a tree edge and $V=UH,T=UD$. Set
$$
                   x_i=f_{p i}+f_i+1 .
$$
Both sides of the additive equations in (1) equal $f_{p^3 i}+f_i+1$, using $p T p U=V p^3$. If this character is zero then $p$ also reverses the colour. In $\mathbb F_3$ take $x_i=(-1)^{f_i}$. The left side is $x_i$ and the right side $-2x_i$, giving a nonzero character. This proves $h\ge1$ for every pass.

## One path and a square root

If the whole graph is one path, $H$ is full and (after numbering) $U$ is a reflection of $H$, with $V=UH$. Now $D$ can be **any** prefix of $H$ in transposition length, meaning $c(D)+c(D^{-1}H)=m+1$. Set
$$
      L=U T V=D V,\qquad a=U p U,\qquad b=U T p U .
$$
Here $a,b$ are permutations of the indices. For $p^3=1$ the exact numerical search becomes
$$
               b^2=L,\qquad a=H b^{-1},\qquad a^3=1.             \tag{2}
$$
Indeed $a b=U p T p U=H$ and $b^2=U T V$ by (1). Conversely set $p=U a U$. Then $U T p U=D U a=b^2 V U a=b^2 H^{-1}a=b$. Thus $a b=H$ gives the permutation equation in (1). Setting $z_i=x_{U i}$ gives precisely the words
$$
                  z_i z_{a i} z_{a^2 i}=z_{U i} z_{b U i}.        \tag{3}
$$
In particular every passing $b$ for fixed $H,U,D$ gives a distinct $p$ on that same input. The simultaneous centralizer of $U,V$ has size at most two since a path has at most two automorphisms. A role system has at most four readings in the eight-cycle proof, so $w$ such roots give $S_{24m}\ge w/384$.

## The determinant at one surplus cycle

The calculation applies to (3) for arbitrary $a^3=1,b,U^2=1$ without needing (2). Put
$$
 k=c(a),\qquad f=|\operatorname{Fix}a|,\qquad
 e=\#\{\text{even cycles of }b\},\qquad o=c(b)-e .
$$
Let $J$ be the $m$ by $k$ matrix of $a$-cycle indicators and $K$ the $m$ by $e$ matrix with one alternating $+1,-1$ column per even $b$-cycle, zero elsewhere. Use capitals $\mathcal U,\mathcal B$ for permutation matrices with $(\mathcal B z)_i=z_{b i}$. Write
$$
             F=J^t K,\qquad G=J^t\mathcal U K.
$$
If the abelian relation matrix $M$ of (3) is unimodular, $k\ge e+1$. When $k=e+1$ delete any one row in each of $F,G$, writing $F_*,G_*$ for the resulting square matrices. Then
$$
        |\det M|=\frac m6\,3^f 2^o\,|\det F_*|\,|\det G_*|.     \tag{4}
$$
In particular a pass with $m>6$ requires $k\ge e+2$. If $H$ is full and every $b$-cycle even, it requires **$k\ge e+3$**, since $ab=H$ makes $k-e$ odd.

**Proof.** With $\Delta$ diagonal, entry $3$ on singletons of $a$ and $1$ on its triples, we have
$$
        M=J\Delta J^t-\mathcal U(I+\mathcal B).
$$
The right kernel of $I+\mathcal B$ over the rationals has basis $K$. Thus $F$ needs rank $e$ for $M$ to be nonsingular. Its column sums vanish, proving $k\ge e+1$. The same column sums vanish in $G$.

For the exact calculation start from the bordered matrix
$$
       \begin{pmatrix}
           I+\mathcal B & \mathcal U J\\
           J^t          & \Delta^{-1}
       \end{pmatrix}.
$$
Its absolute determinant is $3^{-f}|\det M|$ by eliminating the lower right block. On each even cycle replace the last column of the first block of columns by the alternating sum, and do the same for rows, with the same choice of starting sign. These changes are unimodular. In the upper left block the indicated row and column now vanish. The remaining principal minor on the cycle is triangular with determinant one in cycle order. Odd cycles contribute determinant two apiece.

Let $Q$ invert these remaining minors, using zero rows and columns at the positions removed. Eliminating them gives absolute determinant
$$
     2^o\left|\det
      \begin{pmatrix}0&G^t\\ F&\Delta^{-1}-J^t Q\mathcal U J\end{pmatrix}
      \right| .
$$
For $k=e+1$ add all other lower rows to the last row and all other right-block columns to the last column. They now vanish on the first $e$ columns and rows respectively. Expansion on those first rows and columns leaves precisely the two minors and the sum of all entries of the lower right block before addition. The sum is
$$
               \frac m3-\mathbf 1^t Q\mathbf 1=-\frac m6 .
$$
Indeed on an odd cycle the solution of $(I+\mathcal B)y=\mathbf 1$ is constant $1/2$. On an even cycle $Q\mathbf1$ alternates zeros and ones with the omitted coordinate zero. In either case the sum is half the cycle length. This proves (4), including when one of the two minors vanishes.

[Exact integer checks on the relations, the two characters and the determinant](verify_eight_cycle_determinant.py)
