# One matching suffices for the commuting registers

Use $C=(0\,1\,\ldots\,n-1)$, $k\ge0$, $R=U^{-1}$ and
$\sigma=C^{k+1}$. Products of permutations act rightmost first.
The [two numerical tests](commuting-permutations-and-signed-packets-in-the-braid-mother.md)
are
$$
 c(C^{-1}R)=1,\qquad c(\Delta)=q+1,\qquad
 \Delta=C^{-1}(\sigma R\sigma^{-1})R,\qquad q=n-c(R).        \tag{1}
$$
Indeed $F=C^kR C^{-k-1}$ is conjugate to $C^{-1}R$.
The [filled group](free-by-cyclic-groups-of-the-commuting-registers.md#consecutive-products-in-a-free-basis)
is given in ordered products by
$$
 Q_i=y_{C^{-k}i}\cdots y_{C^{-1}i},\qquad
                         y_i=Q_i^{-1}Q_{R i}.               \tag{2}
$$
Take $Q_i=1$ for $k=0$. For each $R$ cycle the ordered product
of its $y$ letters is one. With that relation imposed, the last
equation on that cycle follows by telescoping.

We can always take $R$ to be a partial matching, even one whose
support is disjoint from its translate by $\sigma$. The cost is
linear. There is also an exact matrix test for the cycle counts
using the exponent matrix of (2).

## Four slots

Replace site $i$ by four consecutive slots
$$
        Y_i^-,Y_i^+,X_i^-,X_i^+
           \quad\text{at positions }4i,4i+1,4i+2,4i+3 .
$$
Use the full order $C'$ of these $4n$ slots and $k'=4k+1$.
Thus $\sigma'=(C')^{4k+2}$ takes $X_i^\pm$ to $Y_{\sigma i}^\pm$.
Cut each $R$ cycle once to obtain a list $i_1,\ldots,i_s$ in
forward order. Use the matching $R'$ with the $s-1$ pairs
$$
                     X_{i_j}^+ \ \longleftrightarrow\
                     X_{i_{j+1}}^- \qquad(1\le j<s).         \tag{3}
$$
Every other slot is fixed. In particular $4n-c(R')=q$.

Both $C'^{-1}R'$ and
$\Delta'=C'^{-1}(\sigma' R'\sigma'^{-1})R'$ have a first
return to the last slots $X_i^+$ of the blocks. For the former
the return on $i$ is $C^{-1}R$, for the latter it is $\Delta$.
To see this, first use just two slots $-,+$ at each site in one
layer with matching (3). On entering at $+$ of $i_j$ for $j<s$,
the matching jumps to $-$ of $i_{j+1}$ and the predecessor
step exits that layer immediately. At the last $+$ the matching
fixes the slot, so the predecessor goes to $-$ at $i_s$.
From there each step through a paired $-$ leads to the previous
$-$ on the list until the fixed $-$ at $i_1$ exits. Thus the
exit site is $R i_j$ in all cases and every slot is used by these
paths. An empty matching gives the identity. Apply this first to
the $X$ layer, which exits to $Y^+$ at the same site, then to
the $Y$ layer with either the empty or the shifted matching.
Exiting $Y^-$ leads to $X^+$ at the preceding site. This gives
the stated $C^{-1}$ shift and excludes hidden circuits. Both
conditions (1) are preserved in both directions.

Put $p_j,p_j^{-1}$ at the two slots of (3), in the displayed
order, independently on each list, and set $p_0=p_s=1$.
The product in block $i_j$ is
$$
                         y_{i_j}=p_{j-1}^{-1}p_j .            \tag{4}
$$
These are precisely free coordinates subject to the cycle product
being one, since $p_j=y_{i_1}\cdots y_{i_j}$. All fixed-slot
letters are one by (2). In the expanded equation the $4k+1$
slots before $X_i^-$ start at $4(i-k)+1$, and those before
$X_i^+$ start at $4(i-k)+2$. Thus
$$
                 Q'_{X_i^-}=Q_i,\qquad
                 Q'_{X_{i_j}^+}=Q_{i_j}p_{j-1}^{-1}.
$$
This includes $k=0$ and repeated windings. The equation at
$X_{i_j}^+$ for $j<s$ becomes
$p_j=p_{j-1} Q_{i_j}^{-1}Q_{i_{j+1}}$, exactly (2) in (4).
The inverse equation on the other slot is redundant. This gives
an isomorphism over arbitrary groups.

With $C'$ fixed, one choice of the first position modulo four
recovers the block system and both ports. Arrows (3), read out of
the $+$ ports, recover the directed paths and closing each path
recovers $R$. Hence at most four simultaneous classes of original
inputs give any one expanded class. For fixed $n,k$ let $A_{n,k}$
count the classes passing (1) and triviality of (2), and let
$B_{n,k}$ restrict this count to matchings with support disjoint
from its translate. Then
$$
                B_{n,k}\le A_{n,k}\le4 B_{4n,4k+1}.
$$
The transfer at the expanded size uses $144n+32k+12$ tetrahedra.

## A signed crossing matrix

For a partial matching on a cyclic order of $N$ slots, orient its
$q$ pairs. Let $P$ have column $e_a-e_b$ for the pair $(a,b)$.
Put $W_{ij}=[j<i]$ using any cut of the order. Define
$$
                       A=I+P^\top W P .
$$
It is skew since $W+W^\top=\mathbf1\mathbf1^\top-I$ and
$P^\top P=2I$. Its off-diagonal entries are zero for
nonalternating pairs and $\pm1$ for alternating pairs.
Its nullity over **every field** is $c(C^{-1}R)-1$, where $C$
and $R$ now mean the slot order and the matching. Indeed for a
column vector $v$ put $g=W P v$. It has initial value zero and
$g_{Ci}-g_i=(Pv)_i$, also across the cut by zero sum. At $(a,b)$
the equation $(Av)_{ab}=0$ is $g_b-g_a=v_{ab}$, so the condition
on all slots is $g_{Ci}=g_{Ri}$. Conversely such a $g$, zero
at the cut, determines $v$ by those differences and is recovered
by the prefix sums. The invariant functions are constant on
the $RC^{-1}$ cycles. In particular $A$ is unimodular exactly
when the first test in (1) holds.

Use permutation matrices $C e_i=e_{Ci}$ and put
$$
         L_k=\sum_{j=1}^k C^j,\qquad M=I+P^\top L_k P .
$$
This $M$ has the relation rows of the filled group in oriented
pair variables, by (2). Write $A^{-\top}=(A^{-1})^\top$ when
an inverse exists. If the first test in (1) holds, the second
test is equivalent to
$$
                        M^\top A^{-1}M=M^\top-M .             \tag{5}
$$
In particular if $M$ is invertible over the rationals then
$$
                         A^{-1}=M^{-1}-M^{-\top}.             \tag{6}
$$
This also yields $|\det(M^\top-M)|=|\det M|^2$ under (1),
including for singular $M$.

To prove (5), double the order by placing a shifted slot
immediately **before** each original slot. Put $R$ on original
slots and $\sigma R\sigma^{-1}$ on shifted slots, using the
corresponding orientations. Composing this disjoint matching
with the predecessor on the left gives first return $\Delta$
on the original slots, alternating between the layers.
Its crossing matrix in original, shifted order is
$$
       \begin{pmatrix}A&B\\-B^\top&A\end{pmatrix},
       \qquad B=P^\top(W+I)\sigma P.
$$
The shifted copy has the same crossing matrix because it keeps
cyclic order. The $+I$ in the mixed block counts shifted slots
at the same index. Now $(W+I)(I-C)$ is the identity modulo a
matrix with constant columns. Therefore
$$
 A-B=I-P^\top P+P^\top(W+I)(I-\sigma)P
     =I+P^\top L_k P=M .
$$
The nullity of the doubled matrix is $c(\Delta)-1$. Eliminating
its first block leaves $A+B^\top A^{-1} B$. Nullity $q$ means
this whole block vanishes. Substituting $B=A-M$ gives (5).

## Computing without expansion

For arbitrary $R$ choose the same lists as in (3). Use columns
$e_{i_j}-e_{i_{j+1}}$ of $P$ on the original $n$ sites, and let
$D$ be block diagonal with a unit lower bidiagonal block
of size $s-1$ for each list, with $-1$ on its subdiagonal.
Then the matrices of the four-slot expansion are exactly
$$
           A=D+P^\top W P,\qquad M=D+P^\top L_k P.             \tag{7}
$$
For $A$, strict prefix sums between different sites give the
$W$ term. At a shared site the incoming negative occurrence
precedes the outgoing positive one, giving the $-1$ on the
subdiagonal. For $M$ use (4) and the rows
$y_{i_j}=Q_{i_j}^{-1}Q_{i_{j+1}}$. Thus the unimodularity test
for $A$ and the identity (5) apply directly to all permutations,
without any assumption on the lengths of their cycles.

[First returns, free-word substitution and matrix checks](verify_commuting_matching_expansion.py)
