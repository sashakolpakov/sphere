# Interval swaps and the involution on unanchored orbits

In the [gap equations](short-active-words-and-exact-gap-equations-in-the-mother.md#a-separate-order-on-the-pairs-and-a-shorter-transfer)
for the six returns of $F(t,p,q)$ we can count **involutions
on a fixed set of orbits**. The orbit structure is computed
from two noncrossing partitions. The cost of recording the
partitions and going from the involution to a matching is
exponential. One can compute the two partitions without any
free reduction.

## A swap presentation of the equations

Work with a linear array of $d$ positions. Pair $2m$ of them
arbitrarily, leaving the others fixed. Number pairs in any
auxiliary order. Give each position a token carrying a word
in a common free group. Allow empty words. At step $i$ with
positions $l_i<r_i$, read one of
$$
                     (l_i,r_i]\quad\text{or}\quad[l_i,r_i).
$$
Require its current product to be one and exchange the two
tokens. The binary sums of the two token vectors in each pair
must be independent over the pairs. Let $b$ be $d$ plus the
total initial word length.

Write $y,x$ for the initial left and right words of a pair.
In the first case put $A=x^{-1}y$, and place $y$ immediately
before the opening and $x$ immediately before the close.
In the second put $A=y x^{-1}$ and place $y,x$ immediately
**after** the opening and close respectively. Leave fixed words
in their assigned gaps. Read gap factors in array order and
omit exterior words. Earlier insertions of $A^{-1},A$ at
open and close now have exactly the effect of exchanging the
two tokens in every subsequent reading. At the step itself
the choice of half-open interval specifies which one of the
two tokens is read. Thus the gap price is at most $2b$.
Deleting the fixed positions gives an ordinary endpoint
matching.

Conversely, for gap data use the first case with $y=A,x=1$
and put a fixed $A^{-1}$ just before the left token. Use one
fixed token per original gap. The two positions at an opening
then contribute one before the swap and $A^{-1}$ after it.
At its own step both are excluded. At a close one becomes $A$.
Hence $d=5m-1$ and $b\le 5m-1+2L$ suffice for price $L$.
In particular changing whether fixed positions are marked
costs at most an exponential factor.

## Reading the orbits

Give a token the binary column of the steps in which it is
read. Group tokens with equal nonzero columns, and keep all
zero-column tokens as separate singletons. In the initial and
final arrays let $P,Q$ rotate each such class by one in cyclic
array order. Let $\tau$ be the involution exchanging the pairs
of positions.

**Both partitions are noncrossing and $\tau P\tau=Q$.**
Indeed, the reading at every step is an interval of whole
classes. The exchange rotates the read interval and its
cyclic complement by one place each, with directions determined
by which endpoint was included. It preserves the cyclic order
within every class. Two different nonzero classes have a first
step distinguishing them. Until that step their joint cyclic
order is preserved. At that step they lie on separate arcs.
They can never alternate afterwards, since a step treating
them alike preserves their joint cyclic order and a step
separating them reverses neither internal order. Singleton
classes create no obstruction.

Record the fixed positions and the pairs involving a zero
column. The latter are recoverable from their two sets of
left and right ends. Indeed no two such pairs can nest.
At the step for the outer pair both tokens of an inner pair
would be read, whichever swaps had occurred. The left and
right orders thus agree.

The orbits of $\langle P,Q\rangle$ are fixed by this recorded
data in the sense that their sets of positions are known.
The unknown $\tau$ permutes them since it interchanges the
generators by conjugation. Call an orbit anchored if it
contains a position whose mate was recorded, counting a fixed
position as its own mate. Knowing one image determines all the
images on its orbit by
$$
                  \tau P=Q\tau,\qquad \tau Q=P\tau .
$$
It also determines the inverse on the image orbit, which is
anchored as well. On the remaining $k$ orbits record just
the induced involution $\eta$. It pairs or fixes orbits of
equal size. Given $\eta$, for each orbit choose the image of
its least position inside the assigned orbit. The number of
choices is at most the product of all orbit sizes, at most
$2^d$. Propagation determines every remaining mate. In
particular one counts no assignment of free-group letters.

Let $I(b)$ be the maximum over fixed $P,Q$, fixed positions
and zero-column pairs of the number of distinct $\eta$ realized
with budget at most $b$. The number of possible fixed data is
at most $C^b$ since noncrossing partitions have an exponential
count. With $C(m,L)$ from the gap equations and an absolute $C$,
$$
 \begin{split}
 I(b)&\le \max_{1\le m\le b/2} C(m,2b)
       \ \le C^b\sum_{j\le 6b} S_{4j},\\
 C(m,L)&\le C^{m+L} I(5m-1+2L).
 \end{split}                                                    \tag{1}
$$
Here $m\ge1$ throughout. For the first inequality, with the
data fixed, the endpoint matching determines $\tau$ and hence
$\eta$. The next bound uses $7m-2+2b\le 6b$. The reverse
bound uses the fixed-token construction, the count of fixed
data and propagation. Thus one can seek unbounded
$\log(1+I(b))/b$ on **one fixed pair of noncrossing partitions
per budget**, varying the homomorphism and auxiliary order.

## What binary rank forces

Let $q$ count the different nonzero columns and let $r$ be
their binary rank. Let $h$ count the orbits of $\eta$,
including its fixed points. Then
$$
                          k/2\le h\le q-r.                       \tag{2}
$$
To see this, sum the token vectors in each nonzero class to
form the rows of a matrix $D$. With $M$ the matrix of the $q$
distinct nonzero columns, every interval identity implies
$MD=0$ over the binary field. Hence $\operatorname{rank}D\le q-r$.

For each orbit of $\eta$ take the union of the underlying
position orbits. This is a union of entire $P$ classes with
nonzero columns. It is also a nonempty union of pairs of
$\tau$ with no fixed positions. Summing its rows of $D$ gives
the sum of the corresponding independent pair vectors.
Different unions give independent sums by disjointness.
This proves (2). In particular even a single unanchored
orbit requires a nonzero class sum. When every nonzero class
is assigned words with product one, the same proof gives
$h=0$ without a rank calculation on $M$.

For $u=\lfloor q-r\rfloor$ a crude bound on the number of
involutions of a given set of $k\le2u$ orbits is
$2^k(2u+1)^u$, by marking the fixed points and choosing
partners successively. Consequently the subfamily with
$q-r=O(b/\log(2+b))$ has an exponential bound. To exceed
this range the column matrix needs a large space of linear
dependencies and the same orbits must admit many realizable
involutions. The partition count by itself places no
sublinear bound on $k$.

[Checks of both conversions, the two rotations, rank and propagation](verify_interval_swap_orbits.py)
