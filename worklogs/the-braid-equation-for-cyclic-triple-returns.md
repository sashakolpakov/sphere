# The braid equation for cyclic triple returns

Take the [commuting register mother](cyclic-translations-in-the-commuting-register-mother.md)
on $3m$ sites. Let $S$ be a full cycle of $m$ row indices and
$$
      C:\ A_i\longmapsto B_i\longmapsto D_i\longmapsto A_{S i}.
$$
Take $k+1=3l$ so that $\sigma=C^{k+1}$ acts as $P=S^l$
on each bank. Let $R=U^{-1}$ have the form
$$
           A_i\mapsto D_{a i},\quad D_i\mapsto B_{b i},
              \quad B_i\mapsto A_{c i}.
$$
The lower construction needs $F=C^{-1}\sigma R\sigma^{-1}$
full and $c(R)+c(\Delta)=3m+1$ for $\Delta=F R$.
Here $c(g)$ is cycle count. Use $g'=P g P^{-1}$ on row indices.

## Exact equations with two fixed banks

Require only that $\Delta$ fix the $A,B$ banks pointwise.
This gives
$$
 b'a=a'c=1,\qquad b=P^{-1}a^{-1}P,\quad c=P a^{-1}P^{-1}.
$$
Put
$$
        W=S^{-1}c'b,\qquad \theta=b^{-1}a'b',\qquad r=cba .
$$
Then $\Delta$ acts by $W$ on $D$, and $F^3$ there acts by
$S^{-1}c'a'b'=W\theta$. Also $\theta=a r^{-1}a^{-1}$.
The numerical conditions are exactly
$$
              W\theta\ \text{full},\qquad c(W)+c(\theta)=m+1 .
$$
Indeed $c(R)=c(r)$ since $R$ carries the banks in a single cycle.
Thus the two permutations on $m$ indices form a tree of cycles.

Before the final relation, take $x_i=d_{A_i}$ and $e_i=d_{D_i}$.
For $d_{B_j}$ write $v_j$. The [free-by-cyclic equations](free-by-cyclic-groups-of-the-commuting-registers.md)
have $e_{W i}=e_i$. The remaining conditions say that the
three values
$$
        x_i v_{P a i},\qquad e_{a i} x_{P b a i},\qquad
           v_{b a i} e_{S^{-1}c' P b a i}
$$
are equal, and that the common value is constant along $r$.
These are the values of $d_j d_{F\sigma j}$ on the three
successive visits of $R$ starting at $A_i$. In particular
$$
               v_j=e_{b^{-1}j} x_{P j} e_{b^{-1}P j}^{-1}.
$$
This is a reduction over any group for arbitrary $a$.

## The condition that all $R$ cycles be triples

In the case $r=1$ put $Y=P^2 a P^{-1}$. Then
$$
                  P Y P=Y P Y.                                \tag{1}
$$
Indeed $r=1$ gives $a=(P^{-1}aP)(P a P^{-1})$, which is
(1) after substitution. Conversely (1) gives $r=1$.

A necessary condition for triviality after the extra primitive
relation, or after **any one** extra relation, is
$$
                    |\det(I-Y+Y P)|=1                           \tag{2}
$$
using matrices acting by $g e_i=e_{g i}$. To see this work
additively over any field. Set all $e_i=0$. Then $v_j=x_{P j}$
and the remaining equations are
$$
               x_i+x_{P^2 a i}=x_{P b a i}=x_{Y i}.
$$
Here $b a=c^{-1}$ and $P^2 a=Y P$. These solutions are
independent of the constant solutions of the full system,
since the latter have a common value also on $D$. One extra
row can kill at most that constant dimension. This proves
nonsingularity over every field, giving (2).

For instance the half-turn example has $m$ even,
$P=S^{m/2}$, $a=b=c$ of order three and $P a P=a^{-1}$.
The numerical tests hold with $W=S^{-1}$. For each pair of
triples exchanged by $P$ assign arbitrary $x$ summing to zero
on one triple and use $x_{P i}=-x_i$ on the other. Set $x=0$
elsewhere. Indeed $P^2 a=a$ and $Y=aP$ in this case. This
leaves at least two independent variables per pair of triples
after accounting for the one extra relation. The long return
is on $D$.

## A general count for the two braid generators

For any **prescribed** permutation $P$ on $m$ sites there
are at most exponentially many labelled $Y$ obeying (1) and
(2). Rational nonsingularity already suffices. This applies to
arbitrary $P$, with no assumption about its cycle type.

Put $D_0=I-Y+P Y$, conjugate to the matrix of (2) by $Y$.
The identity
$$
           D_0(I-P)=(I-P+Y P)(I-Y)
$$
follows by expanding and using (1). Hence every function fixed
by $Y$ is fixed by $P$. As $P$ and $Y$ are conjugate via
$Q=P Y$, these spaces coincide. In particular the two
permutations have exactly the same cycle partition. We can
treat each $P$ cycle separately without a factor for
permuting cycles of equal size.

Consider one such cycle of size $a$. Put $V=P Y P=Y P Y$.
By the braid relation $V$ interchanges $P,Y$ under conjugation
and $Z=V^2=Q^3$ commutes with both. In particular $Z$ is a
power of the given cycle $P$. There are at most $a$ choices.
Its orbits all have size $h$ with $b_0=a/h$ orbits.

On orbit-constant vectors, use bars for the induced permutations.
We have $\bar V^2=\bar Q^3=1$ and
$\bar P=\bar Q^{-1}\bar V$ full. The restriction of $D_0 Q$
is nonsingular. But
$$
            D_0 Q=I+Q+Q^2-(I+V).
$$
On this subspace the two terms on the right have respective
ranks $c(\bar Q),c(\bar V)$, by averaging in characteristic
zero. Hence their sum of ranks is at least $b_0$. The cycle
inequality for the full product $\bar P$ gives at most
$b_0+1$, and parity forces equality with $b_0+1$. Thus
$\bar Q^{-1}$ is a noncrossing prefix of the prescribed
$\bar P$, giving at most $4^{b_0}$ choices.

This recovers $\bar Y=\bar P^{-1}\bar Q$. Between two specified
$Z$ cycles there are only $h$ equivariant bijections, so each
$\bar Y$ has at most $h^{b_0}$ lifts. Altogether
$a\,4^{b_0}h^{b_0}\le16^a$ choices suffice, using $h\le2^h$.
Multiplying over the original $P$ cycles proves the count.

In the three banks, $Y$ recovers $a$, then $b,c$. Varying $l$
modulo $m$ costs only a factor $m$. Thus superexponential
growth with these two fixed banks requires allowing longer
returns of $R$. The general equations at the beginning retain
that freedom.

[Checks of the returns, braid identity and quotient ranks](verify_cyclic_triple_braid.py)
