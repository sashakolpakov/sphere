# Two periodic quotients force a single commutator cycle

Take the [two banks with an arbitrary matching between them](an-arbitrary-parity-exchanging-matching-over-the-long-return.md) over the long seven-block return of $\Gamma=A_4*_{C_3}S_3$. The permutations on $m$ names satisfy
$$
 ab\text{ full},\quad \kappa(a)+\kappa(b)=m+1,\quad
 c=s^{-1}b,\quad s a s^{-1}=c^2 a c
$$
with $\kappa$ denoting cycle count. There is **no order condition on $s$**. Put $U=c^{-1}ac$ and
$$
                   Q=bUb^{-1}U^{-1}=c^3.
$$
Write $G$ for the group of based returns.

**Theorem.** If $G$ is finite, then $c$ and $Q$ are full cycles, $\gcd(m,3)=1$, $m$ is odd and $\kappa(b)=\kappa(U)=(m+1)/2$. The number of these inputs up to simultaneous conjugacy is at most $\operatorname{Cat}_m$.

This extends the [three-step bound](the-cost-of-interleaving-cube-cycles-of-the-seven-block-commutator.md) for finite groups. The proof uses the same permutation Euler inequalities and a second quotient. Each quotient gives a direct test for an infinite image by linear algebra in the group of affine transformations.

## Two ways to read the periodic words

The two equivalent readings are
$$
\begin{split}
 x_i&=x_{ai} x_{a s i} x_{a c^{-1}s i} x_{c^{-2}s i},\\
 y_j&=y_{Uj}\,y_{U c^{-1}b j}\,y_{U c^{-2}b j}\,y_{Q^{-1}b j},
                 \qquad y_j=x_{cj}.
\end{split}
$$

Let $A=\operatorname{Orb}(b,Q)$ and $B=\operatorname{Orb}(U,Q)$. For **each** of the partitions $A,B$, the group $G$ surjects onto the group with one letter $z$ per class and the words
$$
                  z_i z_{c^{-1}i} z_{c^{-2}i}=1 .                \tag{1}
$$

* For $B$, impose $x_{ai}=x_i=x_{Qi}$. Cancelling the first letter on the right gives (1) on the classes of $a,Q$. Rename by $c^{-1}$, which conjugates those permutations to $U,Q$ and preserves the word pattern.
* For $A$, impose $y_j=y_{Q^{-1}b j}$. With $z_i=y_{Ui}$ this is $z_i=z_{bi}$ since $Q^{-1} b=U b U^{-1}$. Cancel the last letter on the right, obtaining $z_j z_{c^{-1}b j} z_{c^{-2}b j}=1$. Taking $i=bj$ gives (1). It implies $z_i=z_{Qi}$ by comparing consecutive words. Thus the quotient has exactly the required form.

## Ranks over the rationals and over the Eisenstein field

Let $t$ count cycles of $c$ of length divisible by three, so $\kappa(Q)=\kappa(c)+2t$. For either partition write $h$ for its number of classes. In (1) there is just one relation up to cyclic shift for each $c$ cycle, because $z_{c^3i}=z_i$. If $h>\kappa(c)$, rational abelianization already detects an infinite group.

There is also an infinite image whenever $h>t+1$. Fix a primitive cube root of unity $\omega$ and send each class letter to the affine map
$$
                            w\longmapsto\omega w+v_i
$$
on $\mathbb Q(\omega)$, with $v$ constant on its class.
On a $c$ cycle of length coprime to three the letters coincide, so the cube holds automatically. Each other cycle imposes only $v_i+\omega v_{c^{-1}i}+\omega^2 v_{c^{-2}i}=0$. The solution space has dimension at least $h-t$. If this exceeds one, take a nonconstant solution. The quotient of two maps with distinct translations is a nonzero translation of infinite order.

## The two bounds meet

The two factorizations of $Q$ as $b(Ub^{-1}U^{-1})$ and $(bUb^{-1})U^{-1}$ give
$$
  2\kappa(b)+\kappa(Q)\le m+2|A|,
  \qquad 2\kappa(U)+\kappa(Q)\le m+2|B|.
$$
Their sum gives $|A|+|B|\ge\kappa(Q)+1$. For finite $G$ use the affine bound on $A$ and the rational bound on $B$:
$$
          \kappa(c)+2t+1\le |A|+|B|\le t+1+\kappa(c).
$$
Hence $t=0$. Applying the affine bound again on both sides gives $|A|=|B|=1$ and $\kappa(c)=\kappa(Q)=1$. The two Euler inequalities are equalities, giving both cycle counts and odd $m$. Fullness and $Q=c^3$ give the coprimality.

Finally $b,U$ act transitively as they generate $Q$. Their cycle incidence graph is a tree with $m$ edges. The two vertex rotations and a root dart from the $b$ side give a rooted ordered tree. It determines $b,U$ up to simultaneous conjugacy by alternating the vertex types from the root. There are $\operatorname{Cat}_m$ such trees. Now $c$ is the unique cube root of $Q$, namely the power with exponent inverse to three modulo $m$ (trivial for $m=1$). Recover $a=cUc^{-1}$ and $s=bc^{-1}$.

[Checks of both quotients and the rank bounds](verify_periodic_quotients.py)
