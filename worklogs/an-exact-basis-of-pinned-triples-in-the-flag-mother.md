# An exact basis of pinned triples in the flag mother

Use the [order-three conjugator with one fixed site](a-universal-order-three-conjugator-with-one-fixed-site.md).
Take permutations $a,W$ on $h=3n+1$ names, with $W$ of
type $3^n1$. Products act rightmost first. Put
$$
          b=W^{-1}aW,\qquad L=aWa^{-1},\qquad q=c(a).
$$
Assume $a,b$ are a connected plane pair, meaning joint
transitivity and $c(a)+c(b)+c(ab^{-1})=h+2$.
This is equivalent to the connected plane condition on
$v=a,w=WaW^{-1}$ in the conjugator test. Write $[i]$
for the $a$ cycle of $i$. Give each such cycle a generator
$x_{[i]}$, and use the positive products around the cycles of
$W$, including the length-one pin. The exponent matrix has
the $a$ cycles as rows and the $W$ cycles as columns.

Suppose the exponent matrix has row rank $q$ over
$\mathbb F_3$. Choose **any** basis of columns. It necessarily
includes the pin since the other columns sum to zero in their
coordinates modulo three. Keep the slots of these columns and
take first returns on them. Then

* $a,b$ still form a connected plane pair on the retained slots,
  and $b$ is still the conjugate of $a$ by $W^{-1}$.
* All $q$ generators remain and the entire group is unchanged,
  including over noncommutative groups.
* On these $3q-2$ slots $W,L$ are also a connected plane pair,
  with $L$ computed from the retained permutations.

Thus any surplus of triangle words can be removed at once, even
when the generator degrees are unbounded. The group assertion
was also known for positive diagrams by
[deleting surplus words](positive-presentations-and-binary-planar-rotations.md#using-any-independent-set-of-cycle-words).
Here both the group and the recording cost follow in permutation
coordinates.

## Counting in both directions

Let $D_q$ count simultaneous classes of $a,W$ with $h=3q-2$,
$c(a)=q$, $W$ of type $3^{q-1}1$, $a,b$ connected plane
and the presented group trivial. In particular $D_1=1$.
There is an absolute constant $C$ such that
$$
      S_N\le C^N\max_{1\le q\le 12N+1}D_q,\qquad
      D_q\le C^q S_{8(3q-2)}\quad(q\ge2).                       \tag{1}
$$
Hence the unrestricted growth problem is equivalent to the
one with a square exponent matrix. Every such passing matrix
has determinant $\pm1$ by abelianization.

Indeed for fixed named $v,w$ in the original test, both $a=v$
and $w$ are known. The retained set $I$ costs at most $2^h$
choices. First return gives the known $a_I,w_I$, a connected
plane pair conjugate, up to exchange, to the retained $a_I,b_I$.
Any copy of a retained simultaneous class on these names is
determined by the image of one slot since $a_I,w_I$ are
transitive together. Thus there are at most $hD_q$ choices.
Each specifies $W$ on $I$. This already determines $W$
everywhere by $Wa=wW$, since every $a$ cycle meets $I$.
The [original upper comparison](a-universal-order-three-conjugator-with-one-fixed-site.md#counting-the-inverse)
at $n=12N$ gives the first estimate.

Conversely a connected plane pair $a,w$ has a common
[full cycle above both](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
Name it by the standard cycle. There are at most $4^{2h}$
such prefix pairs and each has at most $192h S_{8h}$ successful
conjugators by the original comparison. Every class counted by
$D_q$ occurs among them, proving (1).

## Deleting a basis complement without changing the group

First work on the original $h$ slots with $p=c(W)$.
The argument in this section allows arbitrary $W$ and full
row rank over any field. Let $r$ count joint orbits of $W,L$.
We have
$$
               c(WL^{-1})=h+2-2q,\qquad
               2p+c(WL^{-1})\le h+2r .
$$
Indeed $WL^{-1}=W a W^{-1} a^{-1}$ and conjugating by
$W^{-1}$ gives $ab^{-1}$. Consequently $r\ge1+p-q$.

Make a directed graph on the $r$ joint orbits with one edge
for every $W$ cycle $T$. Its source contains $T$ and its
target contains the $L$ cycle $aT$. The graph is connected
because the extra adjacencies join each $i$ to $ai$, and
$a,W$ generate a transitive group. In each orbit the totals
of the exponent columns on outgoing and incoming edges agree.
Both just count the $a$ labels in the orbit. Thus the
$r-1$ independent incidence rows of this graph lie in the
column kernel. Full rank gives $r-1\le p-q$. We have equality,
and $W,L$ satisfy the plane Euler equality on each orbit.

For any column basis the omitted edges form a spanning tree.
There are $r-1$ of them, and if disconnected a nonempty cut
would give a dependence supported on the basis. Now remove
leaves of this tree. In a leaf orbit the positive products
on the $W,L$ cycles are all known identities except one,
because on the $L$ cycle $aT$ the product in the $a$ labels
is precisely the product on $T$. In a connected plane positive
pair any one word is
[redundant](one-bijection-between-a-tree-and-its-complement-in-the-free-mother.md#a-group-substitution-and-one-missing-equation).
This remains true after identifying letters. Thus the unknown
product is also the identity. Continue along the tree to
recover all omitted products. This proves the full group
assertion, with no change of generators.

## Connectivity and a forest on turns

Take the retained columns. Full rank ensures that every $a$
cycle is represented and thus so is every $b$ cycle, since
the set is $W$-invariant. The first return of $b$ is
$W^{-1}a_I W$ on this set. Its incidence graph with $a_I$ is
the old plane graph with just the selected edges, since the
two rotations are restricted by first return. It remains to
check connectivity. We give the argument on the square data,
dropping the subscript $I$.

Form the simple bipartite graph $H$ of turns with two copies
of the $q$ names. Use one edge per distinct ordered pair
$A\to B$ occurring in a triangle, together with the turn
$O\to O$ of the pin at name $O$. A repeated turn is a single
edge even when one occurrence is at the pin. This is exactly
the simple support of the incidence graph of $a,b$ since
the $b$ cycle of $i$ corresponds to the $a$ cycle of $Wi$.
Write $m$ for its edge count.

Form another bipartite graph $J$ on the $q$ words and the
$m$ turns, joining a word to each of its turns, once at
the pin and three times at a triangle. No triangle is constant
since that would give a zero column modulo three, hence its
three ordered turns are distinct.

**The graph $H$ is connected and $J$ is a forest with
$m-2q+2$ components.** For the proof work over $\mathbb F_3$.
Suppose a function $z$ on the turns has the form
$z_{AB}=u_A+v_B$ and takes the same value around each triangle.
Put $s_A=u_A+v_A$. Then
$$
                      s_A+s_B+s_C=0,\qquad s_O=z_{OO}.
$$
The triangle sum holds for each triangle $ABC$. The invertible
exponent matrix forces $s$ to be constant with value $z_{OO}$,
since the constant vector solves these equations. Thus
$v_B-v_A=v_C-v_B=v_A-v_C$ around each triangle. This gives
$v_A+v_B+v_C=0$, and the same argument forces $v$ constant.
Then $u$ and $z$ are constant. Applying this to $z=0$ proves
connectivity of $H$, since each component would otherwise have
its own independent potential.

This proves the required connectivity after deletion. Applying
the preceding section again to the square data, now with
$p=q$, gives the asserted transitivity and plane equality for
$W,L$.

Finally the space of functions on the turns constant around
each word has dimension the component count of $J$. Modulo
constant functions it injects into all edge functions on $H$
modulo differences of vertex potentials by what we just proved.
This gives a dimension bound of $m-2q+1$ after removing constants.
But $J$ has $m+q$ vertices and $3q-2$ edges, so its component
count is at least $m-2q+2$. Equality proves the forest claim.
In particular the indicator functions of the components except
any one give a basis of the edge functions on $H$ modulo
vertex differences.

## Charging only the components of the forest

One may restrict $D_q$ to $m\le2q-1+t$ distinct turns, for
$t\ge0$. This part has at most $C_1^q t!$ classes. In particular
it is at most exponential if $t=O(q/\log(q+1))$.

Send the connected plane incidence graph with rotations
$a,b^{-1}$, including all parallel edges. Up to renaming
this costs at most exponentially many choices by the usual
plane tree, contour gaps and noncrossing pairs. To register
a name means matching its $b$ and $a$ cycles by $W$. Once
the two cycles are identified, a shift determines the match
on slots by $Wb=aW$. All such shifts together cost at most
$2^{3q-2}$ choices by the product of the degrees.

Mark the fixed slot, registering its name. When the endpoints
of a turn at $i$ are both registered, $W^{-1}i$ and $Wi$
are known and $W$ must send the latter to the former. Thus
the third name of this triangle is registered. All turns
parallel to the given turn are simultaneously usable. Since
the triangle also has both endpoints of each of its other
turns registered, this propagates across the whole component
of $J$.

Each further component of $J$ costs at most one extra
registration. Indeed connectivity of $H$ allows the components
to be taken in an order sharing an endpoint with the earlier
ones. A turn at such an endpoint needs at most its other
endpoint registered before propagation applies. Thus at most
$m-2q+1\le t$ further registrations suffice. Mark them by
subsets of the two vertex sets and a bijection. These cost
at most $4^q t!$ choices. The decoder simply closes under all
available turns and needs no schedule or names for the
components of $J$.


[Checks of the basis complements, two connected plane pairs,
noncommuting assignments, turn forests and registration
recovery](verify_basis_pinned.py)
