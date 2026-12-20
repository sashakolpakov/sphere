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

Write $E(a,b)$ for the number of subtractions in Euclid's
algorithm on $|a|,|b|$ until one entry is zero. Subtract the
smaller from the larger and subtract either from the other on
equality. Equivalently this is the sum of the ordinary Euclidean
quotients. Put
$$
                   T=\sum_J\bigl(l_J+E(a_J,b_J)\bigr).
$$
The number of rooted inputs up to renaming with this $T$ and
trivial group is at most
$$
                   K^T\sum_{j\le4500T} S_{4j}                    \tag{2}
$$
for an absolute $K$. This is linear cost in the number of contacts
and the sum of the Euclidean quotients. In particular the primitive
pair of consecutive Fibonacci numbers $F_{j+1},F_j$ costs $O(j)$
in addition to the cycle itself. The construction gives an
isomorphism of the presentations before testing triviality.

## Moving the power equation to two contacts

Fix a cycle of arbitrary length $l$, and write $W=W_i$, $C=C_i$.
For any integer $p$ insert a contact $e$ immediately before $i$
in the cycle. Add a fixed contact $f$ of $P$ and a new $R$-row
$(e\ f)$. On the extended old cycle use the ordinary integer
shift $p$. Leave the equation at $f$ unspecified for now.

The square at $f$ implies that $x_e,x_f$ commute. Thus the square
at $e$ gives $W_e=W$ and $W_f=W^{-1}$. The square entering $e$
recovers the old square entering $i$. The old cycle product based
at $i$ gets $x_e$ appended, so the shift $p$ forces
$$
             x_e=W^{-p}C^{-1},\qquad x_f=W^{1-p}C^{-1}.          \tag{3}
$$
Conversely these values satisfy every new square and the assigned
integer word by $[W,C]=1$. They are uniquely determined even
when the old cycle was a singleton.

Now make one [negative insertion](letter-choices-in-the-square-relations.md#inserting-a-signed-power)
before $f$. This adds a contact $g$ in its cycle and a fixed
contact $s$ of shift zero with row $(g\ s)$. Hence $x_s=1$,
$x_g=W_f^{-1}$ and the new squares are satisfied uniquely.
On a cycle of length two put $D=W C$ using its current
$W$ and product $C$. On the resulting cycle $(f\ g)$ we have
$$
                W'=W^{-1},\qquad
                D'=W_f x_f x_g=x_f=W^{1-p}C^{-1}.                \tag{4}
$$
Both insertions preserve the connected plane test. Each replaces
one comparison edge by a three-edge path through the two copies of
the added row. They cost four new contacts and shift cost $|p|$.

Initially take $p=1$ and impose the word $(W')^a(D')^b=1$
at $f$. By (4) it is exactly the inverse of the desired word,
using commutation. All further changes need only operate on a
cycle of length two.

## Two elementary changes

Maintain the word $W^u D^v=1$ on the current distinguished
two-cycle, starting with $(u,v)=(a,b)$.

* Apply (3)–(4) with $p=2+\epsilon$, $\epsilon=\pm1$.
  As $D=WC$, the new values are $W'=W^{-1}$ and
  $D'=W^{-\epsilon}D^{-1}$. The new pair $(u-\epsilon v,v)$
  gives exactly the inverse of the previous word. This costs at
  most seven in contacts and absolute shifts.
* Apply the [parallel expansion](parallel-expansion-of-an-even-coset-cycle.md#a-calculation-over-groups)
  with two copies. On the first lifted cycle take integer shift
  $1+\epsilon$, $\epsilon=\pm1$. On the second keep the pair
  $(u,v-\epsilon u)$ in the corresponding $W,D$ coordinates.
  By the expansion rule the old squares remain, and at $i$ the
  new variables satisfy
  $$
    W=A_2 A_1,\qquad [A_j,D]=1,\qquad
    A_1^\epsilon D=1,\qquad A_2^u D^{v-\epsilon u}=1.
  $$
  Thus $A_1=D^{-\epsilon}$ and $A_2=W D^\epsilon$ are forced,
  and the last relation is the desired word. This costs two
  contacts and at most two units of absolute shift.

Both changes preserve the connected plane test. In a parallel
step the old letter is the first physical slot. The distinguished
cycle follows alternating physical slots. These two conventions
need not identify the same letters.

## Termination and accounting

For $v=0$ the word is just $W=1$ since $u=\pm1$. Take two
parallel copies of shifts $2,0$, which impose exactly this
condition by the expansion rule. For $|v|=1$ the word is already
an integer shift $1+u/v$.

Otherwise apply subtractive Euclid. If $|u|>|v|$ decrease $|u|$
by $|v|$ with the first change. If $|u|<|v|$ decrease $|v|$ by
$|u|$ with the second. Coprimality excludes a tie or a zero
during this part of the calculation. Stop at $|v|=1$. The unused
subtractions in $E(a,b)$ then number exactly $|u|$, so they
cover all but at most one unit of the last integer shift.

Each original cycle costs at most $l+5$ initially, at most
seven per subtraction, and at most four to finish beyond those
charges. For the final system with $d'$ contacts and total absolute
integer shift $w'$ this gives $d'+w'\le10T$.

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
recovered cycle order cost $O(T)$ bits. Record their signs and each
Euclidean subtraction by its direction, ending at $(0,1)$ or
$(1,0)$ in absolute values. Reverse addition recovers arbitrary
magnitudes. There is no need to specify an order for undoing
the operations.

The [integer transfer](letter-choices-in-the-square-relations.md#inserting-a-signed-power)
uses $j\le150(d'+3w')\le4500T$. Summing over $d',w'$ and including
the markings proves (2).

[Euclidean changes, word and permutation checks](verify_primitive_coset_slopes.py)
