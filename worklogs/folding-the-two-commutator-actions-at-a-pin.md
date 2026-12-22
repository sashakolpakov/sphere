# Folding the two commutator actions at a pin

The [pinned matching criterion](a-pinned-matching-in-the-contact-permutations.md)
also has [two commutator actions](two-commutator-actions-from-bipartite-pinned-matchings.md)
without any bipartiteness condition. They use a full cyclic generator
on all nonzero names and a symmetry exchanging the two lists of letters.
The symmetry must be imposed in the group test over arbitrary groups.
Over the binary field the additional equations can be omitted.

Take an odd $m\ge1$, a full cycle $T$ on $m$ names with distinguished
name $1$, and put $P=T^{(m+1)/2}$. Let $S$ be any permutation
such that $B=PS$ is an involution fixing just $1$.
Use the commutator notation
$$
       R=ST,\quad V=TST^{-1},\quad W=TRT^{-1},
       \qquad C=SV^{-1}=RW^{-1}.
$$
Put $l=P^{-1}1$. Use the following tests.

1. Both $S,V$ and $R,W$ are transitive and plane with the second
   factor inverted, with $2c(S)+c(C)=2c(R)+c(C)=m+2$.
2. On generators $u_i,v_i$ use the two lists
   $$
   v_{S i}=v_{T^{-1}i}u_i v_i,\qquad
   u_{S^{-1}i}=u_i v_i u_{T i}.
   $$
   Replace just the left side $v_l$ of the first row at $i=1$
   and the left side $u_1$ of the second row at $i=l$ by
   the identity. Require the trivial group after imposing
   $v_i=u_{P i}$ for every $i$.

At fixed $T,1$ the passing $S$ correspond bijectively to the passing
pinned matchings on $m+1$ sites. Thus both transitive plane actions
are available even in the general case. The extra involution test on
$PS$ replaces the unrestricted choice of the two-track action.

## Why the cycle counts agree

Extend $P,T$ to fix the extra name $0$ and extend $B$ by the pair
$(0,1)$ in place of its fixed point, giving a perfect matching $A$.
Number the nonzero sites along $P$ starting at $1$.
Use a subscript $*$ for $S_*=P^{-1}A$ and the three other permutations
and the commutator formed from this $S_*$ and $T$. Thus $S,R,V,W$
are obtained by erasing $0$ from the corresponding cycles.
Both $S_*0$ and $R_*0$ equal $l$. We have
$$
   R_*=P^{-1}S_*^{-1}P,\qquad
   P C_* P^{-1}=A P^2 A P^{-2}.
$$
In particular $c(S)=c(R)=c(AP)$ and
$c(C_*)=2q$ for $q=o(A,P^2 A P^{-2})$.
The names $0,l$ lie on distinct $C_*$ cycles. Indeed their images
under $P$ are $0,1$, joined by $A$, so belong to opposite alternating
classes for the product of the matchings.

The orbit partition of $S_*,V_*$ does not split on erasing $0$.
The incidence graph of their cycles uses the names as edges.
The two sides of edge zero belong to product cycles at $0,S_*0$.
A bridge would put them on the same product cycle, so this edge
is not a bridge. The two endpoint cycles survive, and its deletion
lowers the product count by one. Directly, extend $C$ to fix zero.
Then
$$
              C_*=(0,l)\, C\, (0,Tl).
$$
Left multiplication by $(0,l)$ joins distinct product cycles, and
right multiplication by $(0,Tl)$ then splits off zero.
The identical argument applies to $R_*,W_*$.
Consequently $c(C)=2q-1$, and the two cycle equalities are just
$c(AP)+q=(m+1)/2+1$.

For transitivity under the pinned binary rank, let a bit $f$
be constant on $S_*,V_*$ orbits. Then
$f_{Ai}=f_{P^{-1}i}$ and $f_{P A i}=f_{P^2i}$.
It follows that $z_i=f_i+f_{Pi}$ satisfies $z_0=0$ and
$$
              z_{Ai}=z_{P^{-1}i}+z_i+z_{Pi}.
$$
Thus $z=0$, making $f$ constant under $P$ and also under $A$.
These generate a transitive action. The pair $R_*,W_*$
is conjugate to the simultaneous inverses, proving both claims.


## The quotient and its binary version

Write $x_i=u_i$ and $y_i=v_{P^{-1}i}$. Reading the second list
at $P^{-1}i$, the two lists become
$$
         y_{Bi}=y_{P^{-1}i}x_i y_{Pi},\qquad
         x_{Bi}=x_{P^{-1}i}y_i x_{Pi},
$$
with both left sides replaced by $1$ at $i=1$. On identifying
$x_i=y_i=z_i$ these are two copies of the original pinned
presentation with $z_0$ eliminated. The construction is reversible
from $A$, using $S=P^{-1}B$ on the nonzero sites.

For a binary solution of the displayed lists, $x+y$ is a solution
after identification. If the quotient has only the zero binary
solution then $x=y$, so both are zero.

Over other groups it is essential to impose the identification.
Take $m=9$, $P=(1,\ldots,9)$, $B=(2\,6)(3\,7)(4\,9)(5\,8)$.
Here $c(S)=3$ and $c(C)=5$. For the pinned presentation eliminate
in order
$$
 z_1=z_9^{-1}z_2^{-1},\quad z_9=z_3z_4z_5,\quad
 z_5=z_4^{-1}z_6^{-1},\quad z_8=1,\quad z_2=z_4^{-1}.
$$
The remaining equations give $z_7=1$, then $z_3=z_6=z_4=1$.
But before the identification the two lists admit the nonzero
character modulo five
$$
     x=(0,1,3,2,3,2,0,1,4),\qquad y=-x .
$$

[Checks of the folds, the two planes, and the character](verify_folded_commutators.py).


## Counting using the involution

At given $a=c(S)$ and $b=c(C)$, all these $S$ number at most
$$
                   C_0^m \min\{a!,\lfloor b/2\rfloor!\}
                      \ \le\ C_0^m\lfloor(m+2)/4\rfloor! .
$$
Indeed fix the first plane pair up to naming at exponential cost.
One option is to record $T$ conjugating $S$ to $V$, costing at most
$a!$ times the product of the $S$ cycle lengths. Alternatively use
$$
       R=P^{-1}S^{-1}P,\qquad W=P^{-1}V^{-1}P,\qquad
       C=P^{-1}S^{-1}V P=(SP)^{-1}C^{-1}(SP).
$$
Thus $SP$, a conjugate of $B$, is an involution reversing the
known permutation $C$. Choose the cycles left setwise fixed, then
pair the remaining cycles. Given $2j$ cycles to pair there are
$(2j-1)!!\le 2^j j!$ possibilities. A single image suffices for
each reversal or pairing, costing together at most the product of
all cycle lengths. Now recover $P$ and $T$. In either description
one origin determines the numbering in the full order. This proves
the estimate since $2a+b=m+2$.
