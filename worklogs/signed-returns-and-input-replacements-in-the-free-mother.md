# Signed returns and input replacements in the free mother

Write $c$ for the number of cycles and compose permutations rightmost first. Use $n$ names, permutations $R,D,P$, signs $e_i=\pm1$ and a subset $S\subseteq\operatorname{Fix}(P)$. The group to kill is
$$
      x_i=x_{Ri}^{e_i} x_{Di}\quad(i\notin S),\qquad
      x_i=1\quad(i\in S).                                           \tag{1}
$$
On $3n$ names $+i,-i,s_i$ define
$$
\begin{array}{lll}
 X(+i)=-i, & X(-i)=+i, & X(s_i)=s_i,\\
 B(+i)=e_i Ri, & B(-i)=-e_i Ri, & B(s_i)=s_{Pi},\\
 L(+i)=+Di, & L(-i)=s_i, & L(s_i)=-i .
\end{array}
$$
Here the signs denote distinct copies even for an index called zero.
Put $A=BL^{-1}X$. Require
$$
 \langle A,L\rangle\ \text{transitive},\qquad
 c(A)+c(L)+c(L^{-1}A)=3n+2.                                         \tag{2}
$$

**Transfer.** The number of simultaneous conjugacy classes of $(R,D,P,e,S)$ satisfying (2) with trivial (1) is at most
$$
                         C^n \sum_{12n\le j\le15n} S_{4j}.
$$
Before choosing $S$, the data up to simultaneous conjugacy are exactly recovered from the conjugacy class of the point stabilizer of the transitive action $(X,B,L)$ of a rank-three free group. Indeed $A$ is a word in the action. The $X$-fixed sites are the $s$ names, their $L$ images are the negative names and $X$ recovers the positive partners. Thus the $B,L$ arrows read $R,e,P,D$ without auxiliary colours. The stabilizer assertion uses the bijection between transitive actions and conjugacy classes of subgroups.

For the counting transfer use the [commuting extension in the free mother](two-conjugate-pairs-and-the-orbits-of-a-commuting-extension.md#transfer-in-the-free-mother). We have $XB=BX$ and $B=AXL$. Choose the primitive return $(2,0)$ on each signed orbit, one per $R$-cycle. It is primitive even when $B$ changes sign on going around that cycle, since $X$ moves every signed site. The $X$ labels at $+i,-i,s_i$ are now $x_i^{-1},x_i,d_i$. The $B$ labels are those at the $L$ successors. Commutation at the positive site, then at the $s$ site, gives
$$
           d_i x_{Ri}^{e_i} x_{Di}=x_i,\qquad
           d_{Pi}=x_i^{-1}d_i x_i .
$$
The negative site repeats the first relation. On $s$-cycles outside $S$ choose $(1,0)$, killing the $d$ there by transport. At each singleton in $S$ choose $(0,1)$, killing $x_i$ and leaving the first equation to define $d_i$. This proves (1). The vectors recover $S$ and have total cost $2c(R)+c(P)$, giving $4(12n+2c(R)+c(P))$ tetrahedra.

## Removing the search over P

Suppose $\langle R,D\rangle$ is transitive and (1) has zero binary abelianization. Fix $R,D,e,S$. To decide existence in (2), put $A_0=BL^{-1}X$ at $P=1$. On the positive names outside $S$ take the inverse of the first return of $A_0$ and use it for $P_*$, extending by the identity on $S$. **It suffices to test $P_*$ alone.**

In fact every $P$ fixing $S$ gives transitivity in (2) under these hypotheses. For any binary function $f$ constant on $\langle A,L\rangle$-orbits label $X$ by $f(Xi)-f(i)$. These differences give the $B$ labels at the required sites since $B=AXL$. Commutation telescopes and the extra returns telescope as well. By trivial binary abelianization all labels vanish. Thus $f$ is constant also under $X$ and hence $B$. The three copies are identified via $X,L$, and $R,D$ force $f$ constant.

Write $a$ for the first return used above. Changing $P$ right multiplies $A_0$ by $P$ supported on the free positive names, so the first return becomes $aP$. From any witness successively split cycles of $aP$ by transpositions until it is the identity. Each step increases $c(A)$ by one and changes $c(L^{-1}A)$ by one in absolute value. The sum in (2) cannot decrease and transitivity bounds it above by $3n+2$. Hence equality persists to $P_*$. The empty free set causes no exception.

## Replacing the second input of a cubic return

For the [cubic equation](independent-return-replacements-in-the-cubic-mother.md) assume
$$
       K^2=YKZ,\quad \langle Y,Z\rangle\ \text{transitive},\quad
       c(Y)+c(Z)+c(Y^{-1}Z)=n+2 .
$$
The positive sign choice with $R=Z^{-1}$ and $D=KZ^{-1}$ gives the earlier replacement at the output. For the second input take
$$
 e_i=-1,\qquad R=K^{-1},\qquad D=ZK^{-1},\qquad P=HK.
$$
Then (2) holds exactly for $H$ a prefix of $ZY^{-1}$ in transposition length. At any subset of the fixed sites $i$ of $HK$, **replace** $x_j x_{Kj}=x_{Zj}$ at $j=K^{-1}i$ by $x_i=1$. This is (1), since $x_{Ri}x_i=x_{Di}$ elsewhere.

Indeed $A$ sends $+i,-i,s_i$ respectively to $s_{Pi},-Z^{-1}i,+Ri$. The $L$ and $A$ arrows identify $-i,s_i,+Ri$. On those classes the remaining links include $Z^{-1}$ and $R^{-1}DR=Y^{-1}$, giving transitivity. Now
$$
\begin{aligned}
 c(L)&=n+c(Y),\\
 c(A)&=c(Z)+c(RP)=c(Z)+c(H),\\
 c(L^{-1}A)&=c(D^{-1}R Z^{-1}P)=c(YZ^{-1}H).
\end{aligned}
$$
This proves the prefix condition. Also $K,Z,Y,H$ are recovered from $R,D,P$.

## An imprimitive root with a free group of rank m

Use $n=7m$ names $j_i$, with $0\le j\le6$ and $i$ modulo $m\ge1$. In each copy use
$$
 R:\ (0_i\,2_i)(4_i\,5_i),\qquad
 D:\ (0_i\,2_i\,4_i)(5_i\,6_i)
$$
and append to $R$ a single long cycle following
$1_i\to6_{i+1}\to3_{i+1}\to1_{i+1}$. Put $K=R^{-1}$, $Z=DK$, $Y=K^2 Z^{-1}R$. The three permutations respect the seven blocks given by $j$ and their action is imprimitive for $m>1$. Direct multiplication gives
* $Z$ fixes each $2_i$ and has the cycle following $0_i\to4_i\to6_i\to1_{i-1}\to3_{i-1}\to5_{i-1}\to0_{i-1}$.
* $Y$ has $(0_i\,2_i\,5_i)(1_i\,4_{i+1})$ for each $i$ and fixes all other sites.
* $YZ^{-1}$ fixes $0_i$, swaps $1_i$ with $6_{i+1}$ and has the cycle following $2_i\to5_i\to3_i\to4_{i+1}\to2_{i+1}$.

The pair $Y,Z$ is transitive and the three cycle counts are $m+1,4m,2m+1$. For this one fixed numerical root the group with no replacements is free of rank $m$.

Indeed the prefix condition permits pins only at $4_i,5_i,6_i$, since $Ki,i$ must lie in the same $ZY^{-1}$ cycle. Suppress the subscript $i$ for the letters. Rows $0,1,3$ give $x_0=x_6=x_1=1$ (row 1 uses the next copy). Row 2 gives $x_2=x_4$. Rows 4 and 5 both say $x_5=x_4^{-1}$ before replacement, and row 6 gives $x_3=x_5$. Replacing row 6 frees $x_3$. In the absence of this replacement the group is trivial exactly when at least one of rows 4 and 5 is replaced in **each** copy. Replacing both also works. In fact the free rank is the number of copies missing both pins plus the number of pins at 6.

### Counting the subgroups separately from the marks

Let $N_b(m)$ count named $H$ admitting a successful $S$ for $b=1$, and named successful $(H,S)$ for $b=3$. Then
$$
 N_b(m)=2^m\sum_{k=0}^m {m\choose k} b^k \operatorname{Cat}(2m-k)
       =\Theta\left(\frac{(32+8b)^m}{m^{3/2}}\right).
$$
Thus $N_1$ counts distinct actions before quotienting by conjugacy, with no marks. The loss on passing to conjugacy is at most $m$ for both counts. Indeed the centralizer of $Y,Z$ acts freely by transitivity and preserves the $m$ fixed sites of $Z$. All $m$ index translations are available, and the action with $X,B,L$ recovers $Y,Z,K,H$.

To count, prefixes are noncrossing partitions on each cycle with the induced cyclic order. This follows by splitting cycles along a shortest path back to the identity, or in reverse by successively splitting off interval blocks. The $m$ pairs of $ZY^{-1}$ give two choices each. On the long cycle its order runs
$$
                 5_i,\ 2_i,\ 4_i,\ 3_{i-1},\ 5_{i-1},\ \ldots .
$$
A repair requires $H(5_i)=4_i$ or $H(4_i)=5_i$. Thus $5_i,4_i$ are in the same block and $2_i$ is either alone or in that block. In the latter case the block must be precisely the triple, with just the pin at $5_i$ available. Contract the interval $5_i,2_i,4_i$ to one distinguished site. In a nonsingleton block of the contracted partition the unique expansion leaves $2_i$ alone and allows only the pin at $4_i$. A distinguished singleton has the triple expansion or the isolated pair and singleton expansion. The latter allows any nonempty subset of the two pins.

Consequently the weight of a distinguished singleton is $1+b$, and all other weights are one. Expand the singleton factors and delete the $k$ selected singletons to obtain the formula. The estimate follows from the two-sided Catalan bound uniformly between $m$ and $2m$. The growth rates $40$ and $56$ here are per seven original names before the transfer. In particular the marks alone do not give an unbounded log count per name.

[Checks of the signed coset actions, canonical return, free ranks and both counts](verify_signed_input_returns.py)
