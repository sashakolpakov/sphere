# Eight-site components on the fixed modular path

Use the [four involutions on a fixed alternating path](four-involutions-on-one-fixed-alternating-path-in-the-modular-mother.md),
replacing $24g$ sites by $16g$ and every twelve-site component
by an eight-site component. The new input still has one alternating
path for the fixed $p,q$, with $p$ perfect and $q$ fixing the two
ends. The involution $R$ has two fixed sites and is noncrossing in
$Y=qp$. There are two paths and $2g-2$ circuits of $q,R$,
each on eight sites, with the two ends of one path fixed by $q$
and those of the other by $R$. As before take $T$ fixed-point-free
with $TqT=R$. Permutations compose rightmost first.

Write $B_g^{(8)}$ for the maximum, at fixed $R$, of the number
of $T$ passing the same group test (2) of the linked note.
With $g=N+1$ one has
$$
 S_N^{(1)}\le
      4^g\binom{16g}{2}\operatorname{Cat}_{8g-1}\,B_g^{(8)},
 \qquad
 B_g^{(8)}\le 72\cdot2880\cdot16g\, S_{138240g}.               \tag{1}
$$
The second bound and group test follow verbatim by setting
$P=pT$, $Q=pqp$ in the
[two positive lists](two-active-roles-and-two-positive-word-lists-in-the-modular-mother.md).
The numerical stock before imposing the group test is
$$
                     2\cdot8^{g-1}(2g-3)!!
$$
at every admissible $R$. Indeed a colour-exchanging involution
of a single alternating eight-cycle cannot be free. An odd
rotation does not square to one and each colour-exchanging
reflection has fixed sites. Thus the circuits must be paired.

## One new slot at every pole

Start with the [native signed list](../sphere-whitehead-presentations.md)
on $g$ letters. Write $a_0$ for its matching of turns, $\lambda_0$
for its cyclic orders on $2g$ trivalent poles and $\mu_0$ for
its matching of occurrences at opposite poles. Its graph is
connected and $c(\lambda_0 a_0)=g+2$. The signed exponent
matrix is unimodular since the input group is trivial. Use the
[direction lemma](a-mixed-direction-at-the-original-index.md)
to orient each word so there is both an entry and an exit at
every pole. Both $a_0$ and $\mu_0$ exchange the entry and exit
marks.

For each entry propose a new slot just **after** it in rotation
order. For each exit propose one just **before** it. A gap
with two proposals keeps neither. Thus exactly one gap at
each pole receives a slot. It is the gap between the two
equal marks. Since $\mu_0$ reverses rotations and switches marks,
the surviving gaps are paired across opposite poles. Extend
$\mu_0$ to $\mu$ by these pairs and write $\lambda$ for the
new rotation. Thus $\mu\lambda\mu=\lambda^{-1}$.

Each face receives an even number of slots. Indeed the face
of the gap before $i$ is the $\lambda_0 a_0$ cycle of $i$.
If $i$ is an exit, it is followed by the entry $a_0 i$.
The gap after that entry belongs to the same face as the gap
before $i$, since its successor is $\lambda_0 a_0 i$. Thus
the proposals arrive in pairs on each face, and each deletion
removes two from one face.

Pair the new slots noncrossingly within the old faces to extend
$a_0$ to $a$. With the new slots initially fixed by the turn
matching the old face walks simply include the extra slots
in their indicated gaps. Each new transposition then splits
one face cycle. In particular for $m=8g$ slots,
$$
             c(\lambda a)=g+2+g=m/2+2-2g.
$$
We retain connectivity. Both $a$ and $\mu$ preserve the set
of old slots and the set of new ones separately. The $a\mu$
words on old slots are unchanged. The added equations use
one new occurrence per letter in total, taking one direction
of each new word. **Only preservation of passes is asserted.**
The enlarged presentation is a quotient of the original one.

## Fixed path and recovery

Use the same local matching construction as for twelve-site
components. Choose $b$ pairing slots noncrossingly at each pole
so that $a,b$ have one alternating circuit. On two copies put
$$
       p=a\oplus b,\qquad \bar q(i,e)=(i,1-e),\qquad
       T=\mu\oplus(\mu\lambda),\qquad \bar R=T\bar qT .
$$
As $c(\lambda^{-1} b)=m/2+2g$, the identities
$$
        \bar R\bar q=\lambda\oplus\lambda^{-1},\qquad
              c(\bar R\bar q p)=m+2
$$
give the two-copy calculation of the linked proof. Deleting
any pair from $\bar q$ and its $T$-image from $\bar R$ gives
$q,R$ with $c(Rqp)=m$. The two mergers there use distinct
poles of the second copy, independently of pole size. Hence
$R$ is noncrossing in $Y$. The $p,q$ path can now be
renamed to the prescribed order. On the first copy the group
reads the enlarged list and on the other copy all words
cancel. Thus this gives a pass.

Restore the deleted pairs by joining the two fixed sites of
each colour. The first copy is the unique orbit of size $m$
under $\bar R\bar q,p$, the other orbits having size four.
This recovers $\lambda,a,\mu$ on the first copy. On one
pole of each matched pole pair, mark the added slot in any
of four ways. Its mate gives the other added slot. Removing
these slots recovers exactly the old list. The choices of
the direction signs, the added turns and $b$ are unnecessary
in the inverse. There are at most $\binom{16g}{2}
\operatorname{Cat}_{8g-1}$ choices for $R$ by choosing its fixed
sites and pairing the others. The native inverse proves (1).

## Two forced bits still apply

For a fixed $R$ constructed above, every pass respects the two
copies by the same free-factor argument as for the twelve-site
case. On the first copy it gives a matching $J$ of poles
reversing their cyclic orders. There is also an alternating bit
on the slots at each pole that changes across every $a$ pair.
To see this put the entry and exit bits on the old slots.
At each new slot put the bit opposite to its two neighbours.
This alternates in the new rotations. For an added slot before
old $i$ the bit is opposite to the old bit of $i$. Along an old
face, passing from $i$ to $\lambda_0 a_0 i$ changes the old
bit precisely when the intervening gap received an extra slot.
Consequently the slots added on that face have alternating
bits. A noncrossing perfect matching pairs opposite bits as
required.

At each pair of matched poles $J$ either preserves or reverses
the bit throughout. Send a letter to one in $C_2$ precisely
in the preserving case. This records the change of bit under
$aJ$, so all words vanish. A pass forces reversal throughout.
Thus on a paired circuit only two of the four copy-preserving
phases survive. The prescribed path pair allows one. All
passes over such $R$ lie among
$$
                         2^{g-1}(2g-3)!!
$$
possibilities. This last restriction is asserted only for the
coefficient systems obtained by the construction.

[Checks of gap parity, the path, signed words, both bits and inverse](verify_eight_site_modular_path.py)
