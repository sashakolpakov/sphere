# Commuting with the tree matching still gives the full growth problem

Use the [fixed tree of crossing chords](a-tree-of-crossing-chords-and-one-matching-in-the-involution-mother.md)
with coefficients $A,B,C$. Even the following additional restrictions
suffice for the reverse comparison.

* Root the crossing tree of $C$ at a leaf. All its leaves are at
  even depth and all other vertices have degree two or four.
* Require $M C=C M$, using $M=C$ on every nonleaf and on no leaf.

In fact the unknown choice in this sector is one matching on the
leaves with each pair joining opposite parities in their induced
$A,C$ order. Fixing $C$ costs no entropy in the construction below.

Write $I_m$ for the maximum number of successful $M$ for a single
$C$ subject to these restrictions and the test in the tree chart.
Then
$$
 S_N\le 16^{12N+1}\max_{2r\le m\le 4r-1} I_m,\qquad r=12N+1.          \tag{1}
$$
The upper comparison for $I_m$ follows immediately from that for
$J_m$ in the tree chart.

## The two orders on chords

Start with a rooted ordered tree. Give each vertex a chord, starting
from one chord at the root, with $A,B$ both initially pairing
its two ends. Orient the chords by walking around the $C,A$
Hamiltonian circuit, traversing each chord from its entrance
to its exit. Insert a child by the tree-chart triangle expansion
at the exit of its parent chord. This replaces that exit by three
sites, using the middle one for the old chord and the outer two for
the new one. The old $A$ and $B$ steps there continue from different
outer sites. Locally each also joins the middle site to the remaining
outer site. The new chord crosses just its parent. The construction
also works for the initial step from one chord to two.

In the $C,A$ circuit this inserts the new chord immediately **after**
the parent. In the $C,B$ circuit choose direction to agree at the root.
There the new chord is inserted after the parent if the two circuits
agree on the parent, and before it if they disagree. The new chord
has the opposite agreement status to its parent, since the $A$ and
$B$ steps continuing the old route are on opposite outer sites.
Thus agreement holds precisely at even depths.

Insert the children of a vertex in reverse of their desired order,
then grow their descendants. In either circuit the chords of each
descendant subtree form an interval. Erasing nonleaves now gives
the specified leaf order in the first circuit, and the order
reversing the child lists of all odd-depth vertices in the second.
Number the sites in the $A,B$ order so $A,B$ become the standard
alternating matchings.


## The words

Suppose there are $2r$ leaves at even depths, all nonleaves have
even degrees and the induced cyclic leaf orders just constructed
are $D,E$. Let $h$ be any pairing between even and odd ranks in
$D$. Set $M=C$ on nonleaf sites. At a leaf $i$ pair its entrance
to the exit of $h i$. This uses a matching commuting with $C$.

All three required alternating bits flip across $M$. On a leaf the
$C,A$ and $C,B$ entrances coincide, giving the first two flips.
For the $A,B$ bit, the parity of the number of sites strictly between
the ends of a chord equals the parity of its crossing degree.
Consequently the two ends of a nonleaf have opposite bits and the
two ends of a leaf have equal bits. From one leaf exit to the next
leaf entrance in the first circuit, $k$ intervening nonleaves cost
$k+1$ steps of $A$ and $k$ chords of $C$, all flipping this bit.
So leaf bits alternate. This gives the third flip. Conversely, under
the stated commuting and coincidence restrictions, any successful
$M$ must arise from such a pairing by the three forced flips.

Orient the $M$ edges at leaves from entrance to exit. Give the
edge from leaf $i$ the letter $x_i$. The $CM$ circuits kill
all nonleaf letters, and impose exactly $x_i x_{h i}=1$ on
each pair of leaves. After this substitution the $AM$ circuits
read the words on $D h$ and the $BM$ circuits those on $E h$,
with letter $x_i$ at $i$. Indeed the $M$ step from $i$ arrives
at the exit of $h i$, and the intervening nonleaves contribute
no letters. Neither order loses a circuit since without using a
leaf the steps just follow the original Hamiltonian circuit.
This is an isomorphism over arbitrary groups. The exact circuit
count also transfers, since the original three-family total is
$$
                m-r+c(Dh)+c(Eh).
$$

## Obtaining any ternary order pair

Use the [two ternary orders](two-ternary-orders-for-the-four-returns-of-the-free-mother.md)
on $2r$ leaves. Regard the extra root end $0$ as the root leaf.
The $r-1$ internal vertices have degree four. Prescribe their
depth parities by their bits and give all leaves bit zero.
Subdivide an edge once exactly where its prescribed bits agree.
This realizes the required depths, and the subdivisions create
only vertices with one child, leaving both leaf orders unchanged.
The resulting $m$ is odd because all odd-depth vertices have even
degree, and their degree sum is $m-1$.

For the reverse comparison in the ternary-order test the internal
bits can alternate along every branch. Complementing all of them
reverses the entire second order up to cyclic shift. This does not
change any group test, since
$E^{-1}h=h(Eh)^{-1}h$ and $x_{h i}=x_i^{-1}$.
Choose the complement if necessary so at most half of the $2r$
leaves have an even parent in the unrooted degree-four tree,
counting the neighbor of $0$ as its parent for this estimate.
Only these leaf edges need subdivision. Thus $m\le 3r-1+r$.
For any one ternary tree and its bits the construction is independent
of $h$. The resulting different pairings give different matchings
on the same numbered circle, proving (1).

[Checker for the rooted construction, three bits and nonabelian words](verify_commuting_tree_chart.py)
