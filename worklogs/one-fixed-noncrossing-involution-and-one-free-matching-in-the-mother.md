# One fixed noncrossing involution and one free matching in the mother

The full growth question can be posed with **one unknown
matching**, acting on two copies of an ordered set. There are
no word lengths to optimize in this formulation. All the
relators are read directly from permutations. It suffices to
find many matchings giving the trivial group for one fixed
noncrossing involution at each size.

## The two sets of relators

On $1,\ldots,2n$ choose a fixed-point-free involution $\lambda$.
Use $x_{\lambda t}=x_t^{-1}$, giving one generator per pair.
In each of the following two sets of slots use two matchings
$I,J$. Traverse each alternating component once, starting with
$I$. At each $I$ step read $x_t$ at the starting position $t$.
Impose the product as a relator. The reverse traversal gives
the inverse up to cyclic shift.

* Use slots $T_t,B_t$ in the cyclic order
  $T_1,\ldots,T_{2n},B_{2n},\ldots,B_1$. Pair
  $T_t$ to $B_{\lambda t}$ by $I$. Take $J$ to be a **fixed
  noncrossing perfect matching** of these slots.
* Use slots $L_t,R_t$. Pair $L_t$ to $L_{\lambda t}$ and $R_t$
  to $R_{\lambda t}$ by $I$. Use the second turn matching
  $R_t$ to $L_{t+1}$ for $1\le t<2n$. Impose the relators
  of closed alternating components only. There is a single
  exceptional path with ends $L_1,R_{2n}$.

Let $G(\lambda,J)$ be this group and let $M_n(J)$ count the
$\lambda$ for which $G(\lambda,J)=1$. With $M_n=\max_J M_n(J)$
and $m=N+1$ the bounds are
$$
 \sum_J M_n(J)\le 96 S_{16n+4},\qquad
 S_N\le c^N\sum_{a=3m-1}^{6m-4} M_{24a}                         \tag{1}
$$
for an absolute $c$. Thus the lower-bound problem is equivalent
to unbounded $\log(1+M_n)/n$. There is no shifted transitivity
hypothesis on $\lambda$ here. One can count every successful
pair $(\lambda,J)$ in the first bound.

## The imprimitive action

Make the [signed walk system](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
on one vertex. There is a loop with its two ends at each
pair of $\lambda$. The rotation at end $t$ is
$$
                          (L_t,T_t,R_t,B_t).
$$
The matching $I$ carries this to the opposite rotation at
$\lambda t$. Add one loop with two one-slot ends, matched
across the loop. Join its ends by turns to $L_1$ and $R_{2n}$
respectively. The old exceptional path now gives a single
relator using the new generator once, so eliminating it gives
exactly $G(\lambda,J)$.

The turns other than $J$ make a path through all the ends,
including the two one-slot ends. The rotation along this
tree has one contour. Its unused slots in cyclic order are
the displayed $T,B$ order up to reversal. Adding the turns
of $J$ splits a contour circuit at each step by noncrossing,
so the required plane cycle equality holds. The total number
of $I$ pairs is $4n+1$. Thus subdivision and the signed walk
transfer give size $4(4n+1)$ with at most 48 readings. The
mother is $F(t,p,q)$ with six returns $t,p,q,pt,qt,qp^{-1}$.
Equivalently use its three-block form with the cyclic block
shift $h$, repeated action $(t,t,t)$ and $(p,q,1)$.

In a reading, choose which of the two one-slot ends starts
the path. At every four-slot end continue by the turn at
the opposite slot in its rotation. This recovers the whole
numerical order and all $L,R$ slots. The rotation identifies
$T,B$, the loop ends give $\lambda$ and the unused turns give
$J$. This proves the first bound in (1).

## From the unrestricted involution to the first relators

Use the [global involution identity](one-global-involution-identity-for-the-unrestricted-mother.md)
on $2a$ positions, with words $v_t$ of lengths at most twelve.
Call the old matching $\mu$. It has a connected prefix path.
Allow temporarily a run of $|v_t|$ slots at $T_t$ and a run
of $|v_{\mu t}|$ at $B_t$. The second run is read in reverse
letter order with inverted signs. Match the two uses of each
slot by $I$. For $J$ use a noncrossing cancellation of the
first product followed by the inverted second product.

The first relators alone give the trivial group on the $a$
generators. To see this, use the proof by
[two systems of slots](direct-product-generation-on-the-schreier-graph-of-any-matching.md#the-group-of-the-two-matchings-of-slots)
for the global identity. There are initially $2a$ generators
$Y_t$ corresponding to the top positions. The generator
on the opposite dart at bottom position $j$ is
$Y_{\mu j}^{-1}$. For the free first labels shared by the
two ends of each pair use the noncrossing cancellation
matching the top and bottom positions of **identical index**.
This system of slots gives $Y_t Y_{\mu t}=1$ per pair.
Eliminate one generator per pair. At both top and bottom
the generator now read at position $t$ is $x_t$ as above.

The additional circuit relation from the prefix corners is
automatic. Give corresponding top and bottom prefix corners
the same potential $F_j$. At a pair $l<r$ require
$$
              F_{r-\delta}=F_{l-\delta}x_l
                             \qquad(\delta=0,1).
$$
The connected prefix path lets us do this for arbitrary
$x_l$ starting at $F_0=1$. These are exactly the required
right multiplications when crossing the darts from the
starting corners on either list. They make the circuit
product one by telescoping. What remains is precisely the
first relators of this note, in the temporary run lengths.
The direct product calculation proves their group trivial
by the two generation conditions of the global identity.

## Giving every position the same width

Double every slot of a top run and its matching bottom run.
Keep opposite order at the two uses. Double each cancellation
as two nested cancellations. Each alternating circuit makes
two copies of its relator since each matching reverses the
two copies and each circuit has even length. Pad each top
run to length 24 by adjacent pairs, and pad its corresponding
bottom run in reverse order. Pair each adjacent pair locally
by $J$ at both uses. This adds only $x_t x_{\mu t}=1$.
These operations keep $J$ noncrossing and work for empty
runs too.

Split each old numerical position into 24 consecutive
positions and set
$$
                 \lambda(t,k)=(\mu t,k),\qquad 1\le k\le24.
$$
The reversed bottom order puts the slots precisely in the
order required by the first test. Between consecutive copies
$k,k+1$ of $t$ the second test has a closed component with
relator
$$
                     x_{t,k}\, x_{\mu t,k+1}=1.
$$
It identifies $x_{t,k}$ and $x_{t,k+1}$. After all these
identifications the first test gives the trivial group as
proved above. Thus the new matching succeeds. It recovers
$\mu$ just by reading the first copy at every position.

The global involution bound gives the second inequality in
(1) since there are at most $4^{2n}$ noncrossing choices
for $J$ at size $n$, and $n=24a=O(N)$. In this direction
the unknown matching can even be required to respect the
blocks of size 24 with identity transport of the internal
index.

[Checks of rotations, relator elimination, doubling and splitting](verify_fixed_noncrossing_mother.py)
