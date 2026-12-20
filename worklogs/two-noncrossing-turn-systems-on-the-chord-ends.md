# Two noncrossing turn systems on the chord ends

In the mother $F(t,p,q)$, let $C$ be a specified cyclic order
on $2m$ sites. Choose a perfect matching $D$. Give the sites
letters $x_{Di}=x_i^{-1}$, one generator per chord. Use all
cycle words of $CD$ once, in the indicated cyclic orders.
These are the registration. In particular $CD$ may have any
number of cycles.

On each of two sides choose an independent order of inserting
the chords. At any prefix with active sites $A$, take any subset
of cycles of
$$
                             C_A D|_A
$$
where $C_A$ is the order restricted to $A$. Impose their words
as well. Write $L$ for the combined length of the selected words
on both sides, counting only active sites. If $B_{m,L}$ counts the
matchings for which some such test gives the trivial group,
then for an absolute $K$,
$$
                   B_{m,L}\le K^{2m+L}S_{4(2m+L)}.              \tag{1}
$$
The same conclusion holds with arbitrary compatible noncrossing
turns as specified below.

## Two matchings on occurrences

Give a letter use at $i$ an incoming slot at $i$ and an outgoing
slot at $Di$. Pair the two slots by $I$. The turn $J$ between this
use and the next one at $k$ joins its outgoing slot to the incoming
slot at $k$. Thus in each registration word the turns run along
the gaps of $C$, and each gap is used once altogether. These turns
connect all sites. On each side a turn goes along one active gap,
from $Di$ to its next active site $k$.

Use the following rotation at each site, with subscripts indicating
the registration and the two sides. Order times by prefixes.
$$
    \left(\mathrm{in}_0,\mathrm{in}_1^\downarrow,
    \mathrm{out}_1^\uparrow,\mathrm{out}_0,
    \mathrm{out}_2^\downarrow,\mathrm{in}_2^\uparrow\right),
$$
where down means decreasing time and up means increasing time.
Empty blocks may occur. The matching $I$ carries this rotation
to its inverse at $Di$. Indeed each incoming block maps to the
outgoing block of the same side and time order at $Di$.

The registration rotation alone has two circuits. The turns on
side one are noncrossing in the order of its slots along the
first circuit. To check this, insert them in increasing time.
At each active gap the new turn goes between consecutive active
sites. All future sites in this gap lie on its gap side, as
do all later slots there at its endpoints. In fact the next
outgoing turn at its start lies closer to the following
registration edge. The next incoming turn at the end lies
closer to the preceding registration edge. This argument also
covers equal gaps at several times, the two gaps with only two
active sites and arbitrary omissions. On side two the order is
reversed on the second circuit. Each insertion therefore splits
a circuit. This gives exactly the plane equality for the
[signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).

The transfer uses the returns $t,p,q,pt,qt,qp^{-1}$ and costs
four times the total length. After at most 48 readings and
a fixed palette of slot marks the registration turns recover
$C$ and the opposite ends recover $D$. Choosing an origin costs
at most $2m$ more readings, proving (1).

## Arbitrary side turns and the shift-by-four test

Allow any numbers of slots on the two sides at each site. Give
opposite ends of a chord equal counts on each side. Pair them in
reverse order across the chord. On each side independently pair
all its slots by **any** noncrossing perfect matching in the
contour order on that side. This includes pairings within a site.
Read one word per alternating circuit of $I,J$, starting with $I$
and reading the letter of its starting site at each crossing of
$I$. The same rotation and counting proof applies, with $L$ equal
to half the number of side slots. There is no chronology or
incoming/outgoing restriction on this test.

For one slot on each side at every site this gives exactly the
[shift-by-four group](three-plane-pairs-from-the-shift-by-four.md).
There is a converse with linear cost. Double each side slot and
reverse the copies in both matchings. Each alternating circuit
gives two copies of its word, because the number of steps is
even. For a chord with original counts $a,b$ give each of its
ends width $w=2\max(1,a,b)$. Pad the side lists to this width,
with paired adjacent slots on one end and the opposite padding
in reverse order on the other end. Each pair of pads contributes
only the identity $x_i x_{Di}$. Now expand each site into $w$
consecutive sites with one slot per side. Let the new matching
send each block to its partner in reverse order.

The registration products in the expanded circle identify the
letters of consecutive copies. In fact for the $j$th copy of $i$
with $j>1$, the expanded successor times matching takes it to
copy $w+2-j$ of $Di$ and back. Its word identifies copies $j,j-1$
of $i$. The remaining first copies give exactly the original
registration. The expanded group is therefore unchanged, and
block marks recover the original matching. The expanded order
has at most $4m+4L$ sites. This gives both a direct transfer and
a reduction to two ordinary noncrossing matchings.

[Check of active orders and signed rotation lists](verify_two_chord_turn_systems.py)
