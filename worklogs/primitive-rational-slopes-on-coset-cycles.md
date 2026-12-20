# Primitive rational slopes on coset cycles

The [integer powers in the square relations](letter-choices-in-the-square-relations.md)
allow a primitive pair of integers on **every** cycle, including
a zero coefficient of the cyclic product. We give a transfer over
groups with an explicit size bound.

Use permutations $R,P$ on $d>0$ contacts with $\langle R,PRP^{-1}\rangle$
transitive and $2c(R)+c(RPRP^{-1})=d+2$. At each contact impose
$$
 W_{Pi}=x_i^{-1}W_i x_i,\qquad W_i=x_{Ri}x_i^{-1}.
$$
At one contact $i$ per $P$-cycle $J$ of length $l_J$ put
$$
 C_i=x_i x_{Pi}\cdots x_{P^{l_J-1}i},
 \qquad W_i^{a_J} C_i^{b_J}=1,\qquad \gcd(a_J,b_J)=1.             \tag{1}
$$
The squares give $[W_i,C_i]=1$ by a whole turn. They transport
both elements by conjugation by $x_i$ at each step. Thus any
starting contact gives the same test.

Put
$$
                 T=\sum_J\bigl(|a_J|+l_J\max(1,|b_J|)\bigr).
$$
The number of rooted inputs up to renaming with this $T$ and
trivial group is at most
$$
                   K^T\sum_{j\le9000T} S_{4j}                    \tag{2}
$$
for an absolute $K$. In particular bounded product coefficients
$b_J$ cost linearly in the number of contacts and the total
absolute $W$ exponent. The construction below gives an isomorphism
of the presentations before testing triviality.

## Coordinates on a single cycle

Fix a cycle, write $W=W_i$ and $C=C_i$, and omit its subscript
on the length and coefficients. We keep a distinguished cycle
during the operations. Other cycles created along the way are
given ordinary integer shifts immediately.

Use the two [signed insertions](letter-choices-in-the-square-relations.md#inserting-a-signed-power)
on the arrow entering $i$. A negative insertion adds one contact
to the cycle and one fixed contact of shift zero. A positive one
adds two contacts to the cycle and one fixed contact of shift one.
The new squares and the extra fixed word determine the inserted
letters uniquely from the old squares. They contribute $W^{-1}$
or $W$ respectively at the end of the product starting at $i$.
They keep $W$ unchanged. These facts use no word on the
distinguished cycle, so they apply to (1).

If $l$ is odd first make one negative insertion. We now have
even length $L_0\le2l$. For the current length $L=2n$ and current
product $C'$ use coordinates $W,D=W^n C'$. The starting word is
$$
             W^{u_0}D^{v_0},\qquad
             u_0=a-\lfloor l/2\rfloor b,\qquad v_0=b .
$$
Indeed the extra half-length step in the odd case cancels the
negative insertion.

## Two elementary changes

Maintain the word $W^u D^v=1$ on the distinguished cycle.

* Two negative insertions change $D$ to $W^{-1}D$. To obtain the
  same group replace $(u,v)$ by $(u+v,v)$. One positive insertion
  changes $D$ to $W^2D$ and the pair to $(u-2v,v)$. Consequently
  either change $u\mapsto u\pm v$ costs at most seven new
  contacts and one unit of extra integer shift. It increases the
  distinguished length by at most four.
* Apply the [parallel expansion](parallel-expansion-of-an-even-coset-cycle.md#a-calculation-over-groups)
  with two copies. On the first lifted cycle take integer shift
  $n+\epsilon$, $\epsilon=\pm1$. On the second keep the pair
  $(u,v-\epsilon u)$ in the corresponding $W,D$ coordinates.
  By the expansion rule the old squares remain, and at $i$ the
  new variables satisfy
  $$
    W=A_2 A_1,\qquad [A_j,D]=1,\qquad
    A_1^\epsilon D=1,\qquad A_2^u D^{v-\epsilon u}=1.
  $$
  Thus $A_1=D^{-\epsilon}$ and $A_2=W D^\epsilon$ are forced,
  and the last relation is the desired word. This implements
  $v\mapsto v\pm u$ with $L$ new contacts and shift of absolute
  value at most $L$. The distinguished length is unchanged.

Each operation preserves the connected plane test. In a parallel
step the old letter is the first physical slot. The distinguished
cycle follows alternating physical slots. These two conventions
need not identify the same letters.

## Termination and accounting

For $v=0$ the word is just $W=1$ since $u=\pm1$. Take two
parallel copies of shifts $n+1,n-1$, which impose exactly this
condition by the expansion rule. For $|v|=1$ the word is already
an integer shift $n+u/v$.

Otherwise apply subtractive Euclid. If $|u|>|v|$ decrease $|u|$
by $|v|$ with the first change. If $|u|<|v|$ decrease $|v|$ by
$|u|$ with the second. Coprimality excludes a tie or a zero
during this part of the calculation. Stop at $|v|=1$.

Let the cost be the number of contacts plus the sum of absolute
integer shifts on the final system. Include the old $l$ contacts
and the optional initial insertion at cost at most $3l$. For
$b\ne0$ there are at most $|u_0|$ changes of $u$, costing at most
$8|u_0|$. The changes of $v$ cost at most
$$
                         2L_0|b|+8|u_0|.
$$
In fact each costs twice the then current length at most.
An increase of length by at most four during a change of $u$
can be charged by at most $|v|$ subsequent changes of $v$,
using its value at that increase. These values sum to at most
$|u_0|$, by the decreases of $|u|$. Finally the last integer
shift costs at most $L_0/2+3|u_0|$. The total is at most
$20(|a|+l|b|)$ using $L_0\le2l$. When $b=0$ the cost is at most
$3l+2L_0$. Summing gives $d'+w'\le20T$ on the final system with
$d'$ contacts and total absolute integer shift $w'$.

## Recovering the action

For the purposes of names in a parallel step retain the old
names on the distinguished copy. It maps to itself because the
cycle is even. When finishing with two copies either can retain
the old names. The first return of the new row permutation on
the old names is the old row permutation. The same first-return
property holds for both permutations at every insertion.
Consequently one bitmap marking just the original contacts
recovers $R,P$ after all operations. The root may be retained
on an old name. The original signed integer pairs in the
recovered cycle order cost $O(T)$ bits by unary magnitudes
and signs. There is no need to specify an order for undoing
the operations.

The [integer transfer](letter-choices-in-the-square-relations.md#inserting-a-signed-power)
uses $j\le150(d'+3w')\le9000T$. Summing over $d',w'$ and including
the markings proves (2).

[Euclidean changes, word and permutation checks](verify_primitive_coset_slopes.py)
