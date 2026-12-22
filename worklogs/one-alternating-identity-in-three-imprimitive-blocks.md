# One alternating identity in three imprimitive blocks

Work with the free mother $F_3$ on three permutations, with all six
two-colour returns on the cosets. Products act rightmost first. On
$t$ sheets fix the numerical full cycle $H$ and two arbitrary prefixes
$p,r\le H$ in transposition length. Set
$$
                         q=r^{-1}H p^{-1}.
$$
The three permutations on the other side are $s,u,v$. Require
$$
                q v r u p s=1,\qquad T=v u s,\qquad s,v\le T .    \tag{1}
$$
In particular $u$ is determined by $s,v$. The order $T$ need not
be full. Write $[a,i]=f_i f_{ai}^{-1}$ in an arbitrary group.
The whole return test is
$$
       [s,i]\,[u,p s i]\,[v,r u p s i]=1\quad\text{for all }i
       \quad\Longrightarrow\quad f_i=f_{Ti}\quad\text{for all }i. \tag{2}
$$
Equivalently, replace $s,u,v$ by their lifts conjugated by the
same diagonal assignment of group elements at the sheets. Every
such conjugation preserving the alternating identity must leave
the three lifts unchanged.

For fixed $H,p,r$ there are at most $144t S_{6t}$ successful
triples. The maximum over the two prefixes has unbounded normalized
logarithm if and only if the unrestricted count does. In fact the
reverse comparison only needs $s=v=T$, with $u=T^{-1}$. Thus
the enlarged family allows two independently chosen noncrossing
partitions on each cycle of the unknown $T$.

## The homomorphism and stabilizer

On three blocks of $t$ names use the block action
$$
           a=(0\,1),\qquad b=(1\,2),\qquad c=(0\,1\,2).
$$
Take fibre permutations $\sigma=(s,u,v)$, $\tau=(p,r,q)$ in block
order. Use the lifts
$$
 \begin{aligned}
   A(j,i)&=(aj,\sigma_j i),& B(j,i)&=(bj,\sigma_j i),\\
   C(j,i)&=(cj,\tau_j\sigma_j i).
 \end{aligned}
$$
The four matchings are $1,A^{-1},B^{-1},C^{-1}$. Both $AB^{-1}$
and $C$ have $t$ cycles of length three, by the common transports
and (1).

Take $C^{-1}$ as reference on the three nonidentity matchings.
The resulting two permutations $C A^{-1}, C B^{-1}$ generate
transitively. Their group contains the pure block shift $AB^{-1}$
as a difference, so it can use any of $p,r,q$ on the fibres,
and $r q p=H$. To count cycles, conjugate each permutation
separately by the corresponding bare block permutation. The
two resulting block actions are $a^{-1}c=(1\,2)$ and
$b^{-1}c=(0\,2)$, both with the transports $\tau$. The counts are
$$
                 c(p)+c(qr)=c(r)+c(qp)=t+1
$$
by the two prefixes of $H$, where $c(\cdot)$ denotes cycle count.
Together with the $t$ difference cycles this gives $3t+2$.
Thus after the three nonidentity matchings are pinned by the
[plane pair argument](a-single-walk-group-in-the-three-layer-action.md#elimination-on-two-rotation-pairs),
the remaining relations are precisely the positive cycle products
on $A,B,C$ in one letter per site.

The $A,B$ orbits are the three copies together of each $T$ cycle,
since $AB^{-1}$ shifts blocks and $T=v u s$, with $s,v\le T$.
Their respective counts satisfy
$$
          c(A)=c(us)+c(v)=t+c(T),\qquad
          c(B)=c(s)+c(vu)=t+c(T)
$$
by the two prefixes of $T$. Hence their pair equality holds
separately on all orbits. The
[two-list elimination](matching-layers-in-the-prism.md#relation-to-the-contracted-free-mother)
applied there gives exactly the values $[\,\sigma_j,i\,]$ for
the letters at $(j,i)$, since $AB^{-1}$ has one cycle per sheet.
The remaining $C$ words are exactly the hypothesis of (2).
All site letters are one if and only if $f$ is $T$-invariant.
This proves the full stabilizer test even for disconnected $A,B$.

In the [four-colour transfer](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations)
there are at most $48$ readings before simultaneous renaming.
Choose the block of one site in three ways. The equivariant map to
the prescribed three-block action then propagates everywhere by
transitivity. The shift $AB^{-1}$ identifies the sheets of the
blocks, so all six transports are recovered up to simultaneous
renaming. The product $r q p$ fixes the numerical order, leaving
only $t$ possible origins. This proves the count.

## The pure twisted square inside (1)

Start with a [universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
on $t$ sheets with full $L$, $Y,Z\le L$ and
$$
          S^2=Y S Z,\qquad
          \langle x_i\mid x_i x_{S i}=x_{Z i}\rangle=1 .
$$
Put
$$
 \begin{aligned}
      E&=S Y^{-1},& H&=Y^2 L Y^{-2},& r&=Y,\\
      T&=H^{-1}r E^{-1}r^{-1}E,& p&=T E T^{-1},& q&=r^{-1}H p^{-1}.
 \end{aligned}
$$
We have $r\le H$ and
$$
    HpH^{-1}=r E^{-1}r^{-1}E r E r^{-1}
             =Y^2 Z Y^{-2}\le H,
$$
where $Z=S^{-1}Y^{-1}S^2$. Thus $p\le H$ as well. Set
$s=v=T$, $u=T^{-1}$. The alternating identity becomes
$q T r T^{-1}p T=1$, which follows on substituting $H$ and $p$.
For fixed $Y,Z,L$ the normalization of $H$ to the numerical cycle
can be chosen once. Then $S=E r$ is recovered.

Put $z_i=f_i f_{Ti}^{-1}$. The three factors in (2) are
$z_i,z_{E i}^{-1},z_{r E i}$. Thus the equations say
$$
                         z_{E i}=z_{r E i} z_i .
$$
Invert the letters and conjugate both index permutations by
$S^{-1}Y^{-1}$. This takes $r E,E$ to $S,Z$ respectively,
so the twisted square makes every $z$ one. The conclusion of (2)
follows without requiring $T$ full. In the reverse direction one
must also remember the automatic products of the $z$ around $T$
cycles. The implication just proved suffices for the unrestricted
comparison.

## Keeping the extra words

More precisely, **the exact group test in the square variables is**
$$
 \left\langle x_i\ \middle|\ x_i x_{S i}=x_{Z i},\
     \prod_{i\text{ on }J}x_i=1\ \ (J\text{ a cycle of }K^{-1})
 \right\rangle=1,\qquad K=S^{-1}Y L^{-1}Z .                       \tag{3}
$$
Here one must track orientation. Before inversion the products of
$z_i$ around $T$ in forward order must be one. They suffice for
the existence of $f$ by integrating on each cycle separately.
After inverting individual letters the cycle words run in reverse
order. The permutation of the forward cycles after renaming by
$M=S^{-1}Y^{-1}$ is
$$
                         M T M^{-1}=S^{-1}Y L^{-1}Z .
$$
This gives the $K^{-1}$ in (3). For fixed $L,Y,Z$, the recovered
$S$ shows that the number passing (3) is at most $144t S_{6t}$.

For example on $\{0,1,2\}$ take $S=L=(0\,1\,2)$,
$Y=Z=(1\,2)$. The square alone says $x_1=1$ and
$x_2=x_0^{-1}$ with no other condition. But $K=1$, so (3)
is trivial.

## Counting short alternating identities

Define the excess
$$
       e=|q|+|v|+|r|+|u|+|p|+|s|-2(t-1).
$$
It is a nonnegative even integer. At fixed $e$, even before
(2), the number of lists in (1) with numerical $H$, allowing
both its prefixes to vary, is at most
$$
                        C^t t^{4e+1}.                            \tag{4}
$$
This bound comes from two spanning trees of transpositions.
Expand the six factors in their displayed order into shortest
transposition lists. Their union connects all names because
$r q p$ is full. The transpositions which first join different
components merge permutation cycles, and as many splits are
needed to reach the identity. This gives the length and parity
assertions.

Select a spanning tree among the transpositions. Move selected
terms to the front in original order, leaving their values
unchanged and conjugating each term they pass. The selected
product $P$ is full. The rest have product $P^{-1}$ and length
$t-1+e$. Retain a spanning tree in this second list in its own
order, deleting $e$ terms. The new product $Q$ is full and
at distance at most $e$ from $P^{-1}$.

Take $P$ numerical up to simultaneous conjugacy. Record $Q$ by
at most $e$ transpositions from $P^{-1}$. In each tree the products
of the selected terms from each original factor form a shortest
factorization of the corresponding full cycle into six permutations.
Each factor is a prefix since it can be moved to the front unchanged.
Thus these twelve permutations cost at most $4^{12t}$ choices.
The six products of the second list before deletion are recovered
by at most $e$ more transpositions in total, recording the factor
index for each edit. Indeed deleting a term alters its factor by
one transposition in the bi-invariant metric. To undo the first
move, conjugate each restored second product back by the product
of later selected blocks. This recovers that block's original
product of unselected terms after the selected terms within it
have been collected at its start. Multiplying on the left by its
selected product restores the original factor. This inverse needs
no order of the individual edges of either tree. Finally $H$
leaves at most $t$ possible origins. This proves (4).

[Permutation, group and two-tree checks](verify_alternating_three_blocks.py).
