# A signed permutation and one product on each cycle

Use the [commuting register construction](commuting_grid.md)
in the flag mother $\Gamma=A_4*_{C_3}S_3$. Here the entire group
test reduces to relations on a permutation $\rho$ and a signed
permutation $U$ of $n$ letters. A long cycle needs just one
product, even if the product occurs in every row on that cycle.

On $2n$ names $i,\bar i$ put $T i=\bar i$, $T\bar i=i$, and let
$$
            S i=\overline{\rho^{-1}i},\qquad S\bar i=\rho i .
$$
A signed permutation is an ordinary permutation $U$ of these
names commuting with $T$. Require
$$
 \langle S,U\rangle\text{ transitive},\qquad c(U)+c(SU)=n+2.   \tag{1}
$$
Write $z_{\bar i}=z_i^{-1}$ in the free group on the $n$ positive
names. For $i$ positive let $P_i$ be the product around its
$\rho$ cycle in forward order, starting at $i$. Use the test
$$
             \boxed{\qquad z_{U i}=P_i^{-1} z_i
                               \quad (i\text{ positive}).\qquad} \tag{2}
$$
Require that the group given by (2) be trivial. Thus a fixed point
of $\rho$ kills the letter at $U i$. A transposition forces
$z_{U i}=z_{\rho i}^{-1}$. For a triple the row is
$z_{\rho i}z_{\rho^2 i}z_{U i}=1$.

For each fixed $k=c(\rho)$ the number of passing pairs up to
simultaneous renaming of the $n$ positive names is at most
$$
                    48\cdot 2^{2n}2160^{2n} S_{80n+4k}.         \tag{3}
$$
The group and permutation tests have a version with a **single
fixed pair** $S,U$. Keep any fixed-point-free involution $S$
and any $U$ as in (1). Vary the fixed-point-free involution
$T$ commuting with $U$. Choose one of the two alternating
colourings on each component of $S,T$, declaring one colour
positive. The restriction of $ST$ to positives is $\rho$.
Conversely labelling each negative by its $T$ mate gives the
coordinates above. For a fixed $S,U$ the number of such
named $T$ and colourings is bounded by $2n$ times (3),
by transitivity. At most exponentially many $S,U$ are needed
up to renaming, by the common clock argument applied to $S,U^{-1}$.

## Derivation in the two registers

Let $K$ fix the positive sites and send $\bar i$ to
$\overline{\rho^{-1}i}$. Thus $K^{-1} S K=T$.
Put $W=K U K^{-1}$, so $S,W$ commute. Take slope $(1,0)$
at every positive site, giving $E_i=1$ there. At each
negative cycle take $(1,-1)$. Put $z_i=E_{S i}$ on positives.
For all sites $j$ write $X_j=E_j^{-1}E_{S j}$, so
$X_{K j}=z_j$ with the indicated sign convention.

The first family of register words says
$$
        D_j=E_j X_{W j}X_j^{-1}E_j^{-1}.
$$
In particular $D_{S j}=D_j^{-1}$, also immediate from
$D_j=F_j^{-1}F_{S j}$. The second family of words
$E_j^{-1}D_jE_j=D_{K^{-1}j}$ now gives
$$
                    D_i=z_{U i}z_i^{-1}
$$
on all sites. On positives this follows already from the first
family. In the other direction take the displayed $D_i$ on
positive sites and their inverses at their $S$ mates. Then
both families hold precisely when
$$
                 D_{\rho i}=z_i^{-1}D_i z_i
                                 \quad(i\text{ positive}).
$$
Indeed this is the commutation word at $S i$, since
$K^{-1}S i=S\rho i$, and the first family at $S i$ follows
from that at $i$.

Consequently the slope at a negative cycle says $P_i=D_i^{-1}$
at one site and therefore at all of them, since
$P_{\rho i}=z_i^{-1}P_i z_i$. Conversely these equalities
imply commutation. This leaves precisely (2), over an arbitrary
group. While the expanded list of $P_i$ can be quadratic, the
slope cost is just $n+(n+k)$. With $2n$ sites the transfer
costs $4(18n+2n+k)$. Mark the positive subset, recover
$U=K^{-1}W K$ and $T=K^{-1} S K$, and read $\rho$ as above.
This proves (3).

More generally one may use slope $(a,b)$ separately on each
negative cycle. In that case keep the commutation rows and
one equation $P_i^a=D_i^b$ per cycle. In particular $(1,1)$
changes $P_i^{-1}$ in (2) to $P_i$ without changing the cost.

## An exact binary test on the cycle sets

Let $R$ be the unsigned permutation of the $n$ pairs induced by
$U$. Use binary vectors throughout this paragraph. Let $P$ have
the indicators of the $\rho$ cycles as its columns, and $Q$ those
of the $R$ cycles. Write $N=Q^\mathsf{T}P$. On **both** choices
$(1,1)$ and $(1,-1)$, even mixed between cycles, a character
is a function $x$ with
$$
            x_{R i}+x_i=(P t)_i,\qquad t=P^\mathsf{T}x .
$$
It is necessary that $N$ have full row rank. Otherwise
$x=Q u$ gives a nonzero character for nonzero $u$ with
$N^\mathsf{T}u=0$. Thus $c(\rho)\ge c(R)$.

With this rank condition, put $B=\ker N$. Given $t\in B$,
integrate the first equations by successive sums around $R$,
starting at zero on each cycle. Let the result be $x(t)$.
Then the full binary test is nonsingularity on $B$ of
$$
      (s,t)\longmapsto s^\mathsf{T}(t+P^\mathsf{T}x(t)).
$$
Indeed every solution of the first equations requires $t\in B$
and has form $x(t)+Q u$. It satisfies the second equation
exactly when $N^\mathsf{T}u=t+P^\mathsf{T}x(t)$. This determines
$u$ uniquely if the right side annihilates $B$ and otherwise
is impossible. In particular for $c(\rho)=c(R)$, binary rank
is equivalent to invertibility of $N$ alone.

## A sufficient group criterion at equal cycle counts

Suppose the product of signs along each $R$ cycle is positive
and the bipartite occurrence graph between the $R$ cycles
and $\rho$ cycles has a unique perfect matching, with distinct
occurrences treated as distinct edges. This suffices for the
**full** group test for either sign choice of the product at
each $\rho$ cycle.

Indeed the matching can be ordered for leaf elimination from
either part. Contract its edges, directing all other edges
from the $R$ side to the $\rho$ side. A directed cycle, including
a loop, gives another matching. Hence the contracted graph is
acyclic. At a sink the corresponding $R$ cycle has just one
occurrence of an as yet unprocessed $\rho$ cycle. At other
positions of this $R$ cycle the product $P_i$ is already one.
Transporting $z$ along those rows just copies or inverts it.
The sign condition forces $z_{U i}=z_i$ also at the last
position, so its $P_i=1$ and this holds at all rotations.
Remove that matched pair and continue. Once every $P_i=1$,
each $R$ cycle carries one letter up to prescribed inversions.
Now eliminate from the other end of the order. Each next
product contains one remaining occurrence, killing its letter.
All arguments use arbitrary groups.

[Checks of the conjugations, the register substitutions and the
cycle-space test](verify_signed_cycle_product.py).
