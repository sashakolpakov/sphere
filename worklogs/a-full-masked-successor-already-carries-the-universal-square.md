# A single full masked successor already carries the universal square

Write $s=(0\,1\,\ldots\,m-1)$ and use left composition. Take $Z\le s$. For any $D\in S_m$ set
$$
 Y=D^2Z^{-1}D^{-1},\qquad
 G(D,Z)=\langle d_i\mid d_i d_{Di}=d_{Zi}\rangle.
$$
The [universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md) asks for $Y\le s$ and $G(D,Z)=1$. The extra cycle restrictions there are optional in the lower-bound direction.

**Theorem.** This exact test is a special case of the [masked successor](masked-successor-returns-in-the-double-matching-mother.md) on $2m$ inner sites. One may prescribe the entire tree, select every other site of its full cycle and require the **unknown successor to be a single cycle**. Moreover, dropping that last requirement gives an exact positive integer weight per successful square.

For a permutation $L$, define
$$
 C(L)=\prod_{J\in\operatorname{Cyc}(L)}\frac1{|J|+1}\binom{2|J|}{|J|},
 \qquad
 T(L)=\prod_{J\in\operatorname{Cyc}(L)}\frac1{2|J|+1}\binom{3|J|}{|J|}.
$$
Then the unrestricted unmarked count satisfies
$$
       576m\,S_{24m}\ \ge\
       \sum_{\substack{Z\le s,\ D\in S_m\\ Y\le s,\ G(D,Z)=1}}
                         C(Y)\, T(Y^{-1}s).                      \tag{1}
$$
The subfamily with a single full successor admits the same inequality with $C$ in place of $T$. Both choices give equivalence for the growth dichotomy, since even the unweighted maximum at fixed $Y,Z$ is universal.

## Inner permutations and the group calculation

Take two lists $L_i,R_i$ and put
$$
 f=(s,1),\quad K=\prod_i (L_i\,R_i),\quad
 \lambda=K f,\quad \psi=(1,Z^{-1}),\quad S=\{R_i\}.
$$
The full cycle $\lambda$ alternates the two lists in $s$ order. Both $f$ and $\psi^{-1}$ are prefixes. With $H=D^{-1}$ and a free parameter $g\in S_m$, put $J=gD$ and
$$
                       v L_i=R_{Hi},\qquad v R_i=L_{Ji}.
$$
Thus $v^2$ on the left is $g$. The [two-potential form](recovering-the-masked-successor-from-two-restrictions.md#two-systems-of-potentials) has $z$ constant on $f$, $d$ constant on $K$ and
$$
                       z_{\psi x}=d_x(z_{vx}^{-1}d_{vx})^{[x\notin S]} .
$$
Pin the common $z$ on the left to one. This is allowed by simultaneous left multiplication of all $z,d$. Write $d_i$ for the value on the $K$ pair. The right rows say $z_{R_i}=d_{Zi}$. The left rows now say
$$
                          1=d_i d_{ZHi}^{-1} d_{Hi}.
$$
Substituting $i=Dj$ gives $d_jd_{Dj}=d_{Zj}$ in this exact order. Thus the full group equals $G(D,Z)$ for **every** $g$.

## All numerical choices

Assume the group trivial. For the two masked returns one has
$$
 X=v^{-1}\psi,\qquad
 Y_0=\psi^{-1}f^{-1}v^2=(s^{-1}g,Z H J).
$$
The permutation $X$ exchanges lists. Thus $h=0$, $u=c(s^{-1}g)$, and the product of the two first returns, on left and right respectively, is
$$
 Z_0=\big(D Z^{-1} J^{-1},\, Z H J\big).
$$
Consequently $K v Z_0^{-1}$ acts on the two lists by
$$
                   H J Z H,\qquad D Z^{-1}.
$$
The first is conjugate to $gY^{-1}$ and the second to $Y$. The exact remaining distance equality $|K v Z_0^{-1}|=u+h-1$ therefore reads
$$
            |gY^{-1}|+|Y|+|s^{-1}g|=m-1.                      \tag{2}
$$
Equivalently $Y\le g\le s$. Taking $g=s$ works for every passing square and is the only full-cycle choice on this interval.

For each such $g$, the final permutation $\alpha$ of the masked construction maximizes $c(\alpha P)+c(Q\alpha^{-1})$ for its two fixed first-return coefficients. This holds precisely for $\alpha P\le QP$. The product $QP$ there is
$$
        \rho^{-1}\lambda^{-1}Z_0=(Z_0^{-1} K v)^{-1},
        \qquad \rho=f^{-1}v .
$$
Thus it has the cycle lengths just computed. The number of prefixes is $C(Y) C(gY^{-1})$. These choices affect neither the group nor any earlier comparison.

As $g$ ranges over $[Y,s]$, $Y^{-1}g$ ranges over the prefixes of $Y^{-1}s$. The equality follows by splitting shortest transposition paths at $Y$. Now $\sum_{x\le L}C(x)=T(L)$. Indeed the sum factors over cycles of $L$. On one full cycle it counts noncrossing partitions with an independent noncrossing partition inside each block. If $F(z)$ counts these objects with the empty one included, the block containing the first site yields
$$
 F(z)=\sum_{j\ge0}\operatorname{Cat}_j (zF(z))^j
      =1+z F(z)^3 .
$$
Coefficient extraction gives the stated ternary Catalan number by Lagrange inversion on $F-1=z(1+(F-1))^3$.

## Recovering the names and the parameters

For clarity, use $n=2m$. The [three-bank formula](two-tree-returns-and-interval-pivots-in-the-double-matching-mother.md) has $3n$ names $A_i,B_i,D_i$ for inner sites $i$, distinct from the square permutation $D$. It prescribes
$$
\begin{array}{c|ccc}
 & A_i&B_i&D_i\\\hline
p&A_i&D_{\lambda i}&B_i\\
q&D_i&A_{\psi^{-1}i}&B_{\psi i}\\
t&B_{\rho i}&A_{\alpha i}&D_{v i}.
\end{array}
$$
Then $t'=t\prod_{i\in S}(B_{\psi i}\,D_i)$. On two copies $\ell,r$ of the names put $F=(p,q)$, let $C$ exchange corresponding names, and match $r_j$ with $\ell_{t'j}$ by $T_0$. The three rows are $F^{-1},T_0F^{-1},C$.

The [three-row inverse](native-sphere-tables-from-three-set-partitions.md) gives at most 48 readings of these permutations up to simultaneous conjugacy on $6n$ sites from one unmarked output of size $12n=24m$. In each reading $F,C,T_0$ are recovered. Mark just $\ell_{A_{L_0}}$. The pair $F,C$ reaches all sites since $p,q$ are transitive together. Its paths distinguish the two copies since $F$ preserves each and $C$ interchanges them. Use $C$ for their identification, recovering $p,q,t'$.

The fixed points of $p$ are exactly the $A_i$. From $A_i$ obtain $D_i=q A_i$ and $B_i=p D_i$. On the $D_i$ the action of $p^2$ gives the full $\lambda$ and the marked start determines all inner names. Now $q$ gives $\psi$, hence $Z$. Undo the known switches on $S$ to obtain $t$, which gives $\alpha$ and $v$. The two restrictions of $v$ determine $D$ and $g$. Thus at most $48\cdot12m$ inputs give the same unmarked output, proving (1).

[Direct checks of the three matching comparisons, the inverse after renaming and the Catalan sums](verify_full_masked_square.py)
