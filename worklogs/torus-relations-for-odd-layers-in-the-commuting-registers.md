# Torus relations for odd layers in the commuting registers

This extends the [three-layer braid equation](the-braid-equation-for-cyclic-triple-returns.md).
The same count works for an arbitrary odd number of layers, including
composite periods. Use rightmost-first permutations and matrices
$g e_i=e_{g i}$.

## The layer system

Let $p=2t+1\ge3$. Order $pm$ names by a full row cycle $S$ on
$m$ rows, listing the $p$ slots of each row consecutively from slot
zero. Call this full cycle $C$. Use
$\sigma=C^{k+1}$ with $k+1=p l$, so that $\sigma$ acts by $P=S^l$
on every slot. As in the
[commuting register test](commuting-permutations-and-signed-packets-in-the-braid-mother.md)
write
$$
  R=U^{-1},\qquad F=C^{-1}\sigma R\sigma^{-1},\qquad
  \Delta=F R,\qquad \tau=F\sigma .
$$
Suppose $R$ permutes the layers and $\Delta$ fixes every name outside
the last slot of each row. If every $R$ cycle has length $p$, then
for each fixed $P$ there are at most $8^m$ labelled choices of $R$
passing the numerical tests and having trivial rational abelianization
after one additional relation. This includes the primitive relation.
Varying $l$ modulo $m$ costs at most $m$.

In fact the layer permutation of $R$ squares to the cyclic shift
of slots by one. The equality follows on all but one slot from the
fixed layers of $\Delta$, and hence everywhere by bijectivity.
A square root commutes with this full cycle, so oddness is necessary
and the root is the shift by $t+1$. Number layers $s=1,\ldots,p$
in this shift order, starting just after the exceptional layer,
so layer $s$ is slot $-1+s(t+1)$ modulo $p$. For $p=3$ these
are $B,A,D$ in that order.

## Equations allowing longer returns

Write $a_s$ for the row map of $R$ out of layer $s$, with subscripts
cyclic, and $a=a_1$. Our fixed-layer assumption reads
$$
   a_{s+1}=P^{-1}a_s^{-1}P\quad(1\le s<p),\qquad
   W=\Delta|_p=S^{-1}P a P^{-1}a_p .
$$
Put $L=R^p|_p$ on the exceptional layer. Since $F=\Delta R^{-1}$,
$F^p|_p=W L^{-1}$. Thus the numerical tests are exactly
$$
               W L^{-1}\text{ full},\qquad c(W)+c(L)=m+1,
$$
where $c$ counts cycles. Indeed $c(R)=c(L)$ and
$c(\Delta)=(p-1)m+c(W)$.

In layer $s$ change the row coordinate from $i$ to $v=P^{s-1}i$.
Put
$$
    X=P a,\qquad Y=P a^{-1}=P X^{-1}P,\qquad Q=Y X .
$$
The consecutive row maps of $R$ are $X,Y,X,Y,\ldots,X,Y$,
then $P^{-p}X$ at the closing step. The coordinate reached in
layer $s$ from $u$ in layer one is $H_s u$, where
$$
 H_{2j+1}=Q^j,\qquad H_{2j}=X Q^{j-1},\qquad
 T=R^p|_1=P^{-p}X Q^t .                                      \tag{1}
$$

Here is the exact group calculation before the extra word. The
[register equations](free-by-cyclic-groups-of-the-commuting-registers.md)
require labels $d$ constant on $\Delta$ cycles and $d_i d_{\tau i}$
constant on $R$ cycles. Use labels $e_i$ constant on $W$ cycles in
the original row indices, and $w(u)$ constant on $T$ cycles for
the common products. Write $d_s(v)$ in changed coordinates. Then
$$
\begin{aligned}
 d_1(v)&=w(v)e_{S^{-1}P a v}^{-1},\\
 d_s(v)&=w(H_s^{-1}v)\ d_{s-1}(a^{(-1)^{s-1}}v)^{-1}
                                      &&(2\le s\le p),\\
 d_p(v)&=e_{P^{1-p}v}.
\end{aligned}                                                 \tag{2}
$$
The last line is the closing relation. Indeed $\tau=C^{-1}\sigma R$
goes to the preceding layer by $P a_s$ in original indices, with
an additional $S^{-1}$ upon entering layer $p$. The coordinate
change turns $P a_s$ into $a^{(-1)^{s-1}}$ for $s>1$.
Thus the equations recover the original labels over any group.

## Short returns and a matrix identity

Now require $R^p=1$, equivalently $T=1$. Equation (1) gives
$X=P^p Q^{-t}$, whence $Q=P X^{-1}P X=P Q^t P Q^{-t}$. Put
$B=Q^t P$. Then
$$
             Q^{t+1}=P Q^t P,\qquad B^2=Q^p.                   \tag{3}
$$
Conversely, given $Q$ satisfying (3), define $X=P^p Q^{-t}$ and
$a=P^{-1}X$. Then $P X^{-1}P X=Q$ and (1) gives $T=1$. Thus
this recovers all short-return data before testing fullness. For a
preassigned $a$ the requirement $X=P^p Q^{-t}$ remains essential.

Work additively with $e=0$. The $w$ values are now unrestricted
until the last line of (2). The two alternating substitutions by
$a,a^{-1}$ cancel, leaving
$$
   0=\sum_{j=0}^t w(Q^{-j}v)-\sum_{j=1}^t w(Q^{-j}P v).
$$
For the even layers this uses $X^{-1}a=Q^{-1}P$. Write
$D_j(Q)=I+Q+\cdots+Q^{j-1}$. In row coordinates the last equation
says that $w Q^{-t}$ annihilates
$$
             N=D_{t+1}(Q)-D_t(Q)P
$$
on the left, since the equation matrix on the right of $w$
is initially $Q^{-t}N$. A singular $N$ over any field gives a
nonzero solution independent of the constants, since $d_p=0$
and $d_1=w$. One extra row cannot kill both. In particular a
rational pass requires nonsingularity over the rationals, and
trivial abelianization requires $|\det N|=1$.

Two identities are
$$
 \begin{aligned}
  (I-Q)N&=(I-P)(I+B),\\
  Q^t N&=D_p(Q)-D_t(Q)(I+B).
 \end{aligned}                                                 \tag{4}
$$
The first expands using $P B=Q^{t+1}$, the second uses $B=Q^tP$.
With $N$ nonsingular, every row fixed by $P$ is fixed by $Q$
by the first identity. Applying this to the indicators of the
$P$ cycles shows that $Q$ preserves each of them.

## The central quotient and the lift

Fix one $P$ cycle of size $a_0$. The permutation $Z=Q^p=B^2$
commutes with $Q,B$ and hence with $P=Q^{-t}B$. It is a power
of the given full cycle on this set, with at most $a_0$ choices.
Write $h$ for its orbit length and $r=a_0/h$. On the $r$ orbits
let $q,b$ be induced by $Q,B$. Then $q^p=b^2=1$ and
$\bar P=q^{-t}b$ is full. Restrict the second identity of (4)
to orbit-constant vectors over the rationals. The restriction on
the left is nonsingular and the two terms on the right have
ranks at most $c(q),c(b)$ by averaging. Consequently
$$
                     r\le c(q)+c(b)\le r+1 .
$$
The upper inequality is the transposition length inequality for
$q^{-t} b$, since $\gcd(t,p)=1$. Parity forces $r+1$. Therefore
$q^{-t}$ is a noncrossing prefix of the given $\bar P$, with at
most $4^r$ choices. It determines $q$ and $b$. Also the incidence
graph of $q,b$ cycles with one edge per orbit of $Z$ is a tree.

For fixed $P,Z,q,b$ there is at most one lift. Choose an origin
in each $Z$ orbit and use $Z$ as shift by one in $\mathbb Z/h$.
Both $Q$ and $B$ use shifts between the orbits. On each $q$
cycle of length $d$ the sum $u$ of its shifts satisfies
$(p/d)u=1$ in $\mathbb Z/h$, so there is at most one such sum.
The same holds on each $b$ cycle with $2$ in place of $p$.
Hence any two lifts have shift differences of sum zero on each
cycle, giving differences of potentials around that cycle.
The potentials can be made simultaneous by adding one constant
per cycle along the incidence tree. Conjugation by their orbitwise
shifts thus relates both lifts at once. It preserves $P$, so the
shifts agree on each step of the full $\bar P$. This conjugation
is a power of $Z$ and changes neither lift.

The cost on this cycle is at most $a_0\,4^r\le8^{a_0}$.
Multiplying on the prescribed cycles proves the claim with no
restriction on the odd period. The count leaves open the longer
returns in (1)–(2) and actions with further moving layers.

[Checks of the layer equations, matrices and lift uniqueness](verify_odd_layer_torus.py)
