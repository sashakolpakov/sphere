# Reordering a common cycle of $a$ and $ay$

Use the [four-return mother](splicing-common-first-returns-in-the-mother.md)
$G=\langle a,x,y\mid x^2=y^2=1\rangle$ and write $D=AY$.
In each of $b$ disjoint passing inputs, mark a nonempty set of sites
on one cycle each of $A$ and $D$. Allow a different number of marks
in each input. Let $T$ be the union of the marks, $t=|T|$.
On $T$ the first-return permutations of $A$ and $D$ agree, say $R$.
Indeed $A,D$ have a common full order above them, by joining the
$A$ cycles along a tree of $Y$ edges. Write $P,Q$ for the first
returns of $AX,DX$ on $T$ and put
$$
                    U=R^{-1}P,\qquad V=R^{-1}Q.
$$
For an arbitrary permutation $W$ of the marks, fixing all remaining
sites, replace $A$ by $WA$ in the disjoint union. Set $B=WR$.
Then the new action passes **if and only if**

1. $B$ is one cycle.
2. $U,V$ are both noncrossing forward permutations in the
   order $B^{-1}$.

In particular the $t$ sites can all be reused. They still share
one cycle of $A$ and one of $D$. On those same sites $U,V$ are
unchanged by the operation. This is a different pair of common
cycles from the two sides in the [splice](splicing-common-first-returns-in-the-mother.md).

## The group test alone

The new binary square system has dimension exactly $c(B)$ before
pinning. When $B$ is full the signed square presentation is trivial.

To see this, let $z_s=z_{Xs}$ be the unknowns and put
$$
                     w_s=z_s z_{WA s}^{-1}.
$$
The square relations say $w_{Ys}=w_s^{-1}$. In the original $A$
cycles missing $T$, the products of these letters in cycle order
are one. On the marked cycle of each input, the product from a
mark $i$ up to but excluding $Ri$ is also one. Here is a direct
proof of the latter assertion.

In that input contract a tree of $Y$ edges on the $A$ cycles,
rooted at the marked cycle. Each child's equation solves for the
letter on the edge to its parent, replacing the opposite occurrence
in the parent by the other letters of the child in order. For
tracking the cuts, the replacement occupies the position of the
parent letter. No cut is lost if it immediately precedes that letter.
Equivalently keep all occurrences, including both ends of each
tree edge, in the order $F=Y_0 A$ where $Y_0$ is the tree. The
product of the inserted child word starting at its end of the
tree edge is one. In this description a cut before $i$ on the
original marked cycle is just before $Y_0 i$ in the full order.
Indeed left multiplication by a tree edge interchanges the arrivals
at its two ends.

The two return permutations on cuts are $F Y_0,F Y_1$ where
$Y_1=Y Y_0$, conjugate to $A,D$ by $Y_0$. The chords from each
part separately are noncrossing in $F$. Since the marked cuts
share a cycle of both returns, no chord of either part separates
any two cuts. Thus each segment consists of whole $Y$ pairs.
To see that its product is one even though the two parts can
cross, remove all tree insertions as in the preceding paragraph.
After substitution the surviving pairs are the non-tree $Y$
pairs, noncrossing in $F$ and wholly inside their respective
segments. They cancel in each segment separately.

Now telescope the original segment product. It is
$z_i z_{W R i}^{-1}$, so $z$ on the marks is constant on $B$
cycles. If $B$ is full, replacing $WA$ by $A$ changes no equation
on these values. The old tests force constancy on each input,
and the marks give one common value.

For exactness over the binary field, prescribe any bits $v$ on
$T$ constant on $B$ cycles. Extend the error
$e_i=v_i+v_{W i}$ by zero off $T$. Solve instead with
$w_s=z_s+z_{As}+e_{As}$. In each input the sum of the errors
is zero since $v_{W i}=v_{R^{-1}i}$. The old binary square
matrix on $m$ pairs has rank $m-1$ and its row sum is zero,
so the modified right hand side is attainable, uniquely modulo
one additive constant there. The same segment proof gives
$z_i+z_{Ri}=e_{Ri}=v_{Ri}+v_i$. Choose each constant to match
$v$ on that input. This solves the new equations. Uniqueness
for prescribed marks follows from the old rank, proving the
dimension assertion.

## The numerical test

Assume $B$ full. First returns on $T$ change from $R,R,P,Q$
to $B,B,BU,BV$. All other cycles persist. Since the group test
passes, the orbit argument gives transitivity of all four
comparison pairs. The two equalities for $A,AX$ and $D,DX$
therefore require
$$
              c(BU)=c(P)-b+1,\qquad c(BV)=c(Q)-b+1.
$$
On each input $A,AX$ are prefixes of a common full order. Their
induced permutations on the marks are thus also prefixes of
that order restricted to the marks, by deleting the other
entries from their noncrossing partitions. Since $A$ visits all
those marks in one cycle this restricted order is precisely
the indicated cycle of $R$. Likewise for $D,DX$. Hence
$c(P)+c(U)=c(Q)+c(V)=t+b$. The two required equalities become
$$
             c(BU)+c(U)=c(BV)+c(V)=t+1.
$$
These say exactly that $U,V$ are noncrossing in $B^{-1}$.
This proves the criterion.

As an illustration take two inputs with $r$ marks each, and let
$W$ exchange the two sets in reverse cyclic order by $r$
transpositions. Then $WR$ has $r$ cycles of length two. The
binary dimension after pinning is exactly $r-1$, independently
of all unmarked entries. The same argument applies to common
$AX,DX$ sites by replacing $(A,Y)$ with $(AX,XYX)$.

## Which permutations must be distinguished

Delete the $A$ arrows **ending** in $T$ from the original Schreier
graphs, retaining both matchings. The connected components of
the remaining graphs correspond exactly to the joint orbits
of $U,V$ on $T$.

First, each component meets the marks because a deleted arrow's
tail is joined backwards around its $A$ cycle to the preceding
mark. For $i\in T$ follow the $AX$ return from $i$ up to the
tail of the deleted arrow into $Pi$. This joins $i$ to the same
component as the preceding $A$ mark $R^{-1}Pi$. The argument
with $DX$ works as well, so every joint orbit is in one component.

Conversely let $S$ be a union of joint orbits. Give a directed
$A$ arrow ending at $i$ the bit
$$
               \mathbf1_S(i)+\mathbf1_{RS}(i)
$$
and give all matching edges zero. Every original first return
has sum zero, since $PS=QS=RS$. These bits integrate to vertex
potentials. Indeed their sums on loops give a homomorphism of
the stabilizer into the additive group of bits, zero on the
generating first returns with all access paths. Along an $A$
segment the endpoint potentials differ by the difference of
the indicators of $S$ at those marks. Thus on each input the
potential on marks equals $\mathbf1_S$ up to a single constant.
The potential is constant throughout every remaining component.
This separates any two distinct joint orbits in the same input.

Consequently when $X,Y$ are transitive on a single input, the
marked action of $U,V$ is transitive for **every** choice of
contacts. The number of successful reorderings of this fixed set
is at most $t\,\mathrm{Cat}_t^2$. To see this, write $U,V$ in
the numerical order of $B^{-1}$. Each becomes one of the Catalan
many forward noncrossing permutations. The image of one mark
determines the naming of all others by transitivity. For $b$
such inputs the bound is
$$
                   b!\,\mathrm{Cat}_t^2\prod_{j=1}^b t_j,
$$
where $t_j$ is the number of marks of input $j$. Assign the
numerical orbits to inputs and choose one root in each. If
some inputs with their marked sets are isomorphic, divide this
upper bound by the factorials of their multiplicities for unmarked
outputs. Indeed the bound counts numerical namings, on which
permutations of identical inputs with fixed identifications act
freely, and each such orbit gives a single unmarked output. The reordering test retains every
position, but iteration on one unchanged marked set still has
the same two permutations $U,V$.
[Exact dimension, marked components and signed checks](verify_common_cycle_reorder.py)
