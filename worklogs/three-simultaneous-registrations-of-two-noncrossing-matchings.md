# Three simultaneous registrations of two noncrossing matchings

For the [half-turn test in the free mother](the-half-turn-and-two-noncrossing-matchings-in-the-free-mother.md),
all three rotations of the square action can be used in **one**
registration process. The count below allows a different rotation to
supply the needed information in different parts of the same action.
There is a family with two initial flag correspondences for this process
in which any of the three separate processes requires linearly many.

## Three plane pairs

Use $4k$ sites in the full order $P$, with disjoint noncrossing
matchings $L,W$ of $k$ pairs each. Each matching separately is
noncrossing. Let $Z$ exchange their supports and conjugate them to
each other, with $Z^2=1$. Use rightmost-first permutations
$$
  A=L W,\qquad R=Z A,\qquad
  H=P L,\qquad J=H Z,\qquad K=H A=J R=P W .
$$
The three matchings $Z,A,R$ give regular Klein squares. On a
passing input $c(H)=c(J)=c(K)=k+1$. We use the three plane pairs
$$
 \begin{array}{c|c|c}
    \text{pair}&\text{edge matching}&\text{two rotations read}\\ \hline
    HJ&Z&H,\ HZ\\
    HK&A&H,\ HA\\
    JK&R&J,\ JR .
 \end{array}                                                    \tag{1}
$$
For example $H,A$ act transitively since their orbits are invariant
under $L$ and hence under $P$. The other two transitivity statements
are in the half-turn reduction. The cycle sums in each pair give the
plane equality. In particular $H$ is the face permutation in the
$J,Z$ chart and can itself be used as a vertex rotation.

For a rotation $X$ in $\{H,J,K\}$ call the two matchings incident
to it in (1) $F,G$, in either fixed order. The square at $i$ then
has order $i,F i,FG i,G i$. Its four $X$ cycles are counted with
multiplicity. Select a pair of consecutive equal cycles whenever
possible, one pair per such square. Form $T_X$ on the $X$ cycles
by joining the two remaining occurrences of each selected square.
Call a component of $T_X$ an $X$ component. A site belongs to this
component when its $X$ cycle does.

For $X=H$ this selects loops of $W$ or $Z$ at $H$ vertices, since
$L$ itself is a tree on them. The incidence column at a $W$ pair
$(i,j)$ is
$$
                e_i-e_j-e_{Z i}+e_{Z j},                       \tag{2}
$$
where $e_i$ denotes the $H$ cycle of $i$. A selected column becomes
an incidence edge of $T_H$ up to sign. For a pass these columns
are independent by the half-turn test. Thus if $q$ squares are
unselected, $T_H$ has $q+1$ components, including isolates.

The estimate from $T_H$ alone is a change of rotation in the
[previous square registration bound](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md#exponential-count-when-the-square-equalities-connect-the-letters).
It gives $C^k(q+1)!$ possibilities. We need its data for all
three rotations at once.

## Registering the three pairs

Mark some initial components, allowing different choices of $X$.
An $X$ mark registers that component between the two charts in
(1) containing $X$. Close the marks by the following rules.

1. If three sites of a square are marked for $X$, mark its fourth
   for $X$.
2. If $i$ is marked for $X$ and $F i,G i$ are in the same
   $X$ component, mark that component. No condition on $FG i$ is
   needed.
3. At any one site, two different rotation marks give the third.

Each mark extends to the entire corresponding component. Let $s$
be the minimum initial count sufficient to finish **one** rotation.
Number the sites in $P$ order. The number of passing inputs with
$s\le s_0$ is at most
$$
                              C^k s_0!                          \tag{3}
$$
for an absolute $C$, summed over the choices of both noncrossing
matchings in this numbering.
In particular $s=O(k/\log(k+1))$ suffices for an exponential count.

Here are the records and the decoder. Give the three plane pairs
independently, each up to renaming. They have exponential codes
by a rooted ordered spanning tree with a noncrossing pairing of
the other ends in its contour. In both charts incident to $X$
mark the selected loop sides and roles for $X$. The chart containing
the chosen loop knows the opposite edge. In the other chart, mark
the loop ends and supply their local pairing at each $X$ vertex.
These pairings are noncrossing in the $X$ rotation, being actual
loops in the first chart. Reading through that pair between the
two incident edges gives the opposite sites. Thus both charts
know the same partial matching on the endpoint sites. Together
with $X$ it connects all flags in each $X$ component, so a single
identified flag registers the component. This repeats the old
construction three times, still at linear bit cost.

Supply one flag per initial marked component in each corresponding
chart, choosing these locations by bitmaps and their bijections at
cost at most $s!$. No general cross-chart site names have been sent.
For rule 1 the two charts can find a path of two consecutive square
edges on already registered sites. At its two ends follow the
other edge in their respective charts. Both reach the missing site
by $FG=GF$. All such paths can be scanned deterministically.

For rule 2, flag the site $i$ in the $F$ chart when the rule is used
to install a new component in a witnessing sequence. Once $i$ is
registered, the two charts see $F i$ and $G i$ respectively. In
the second chart give the image of $F i$ by its ordinal among the
flags in the component of $G i$, using any deterministic numbering
within that component. These ordinals cost linear bits in total.
For example, give them in unary in the order of the flagged
positions in the first chart. Each target component is used at
most once per rotation and the sum of their flag counts is at
most $12k$ across the rotations. Thus the decoder can apply the
instruction whenever its marked site is available.

For rule 3, the two known correspondences at the site share a
chart. Compose them there, using an inverse where necessary. This
determines a correspondence between the two other charts at that
same site. No guessed image is needed. All rules respect the true
registration. Repeating scans to closure recovers at least the
witnessing marks without recording a schedule.

Once a rotation is fully registered, its two incident matchings
give the third by multiplication. This recovers all permutations
in (1) on one site set. Specify which pair of $A$ in each square
belongs to $L$, at cost $2^k$. Now $P=H L$ and at most $4k$
origins give its cyclic numbering. This proves (3).

For instance, an elimination deleting one $H$ row and one column
of (2) at a time whenever the row has one remaining nonzero entry
of value $\pm1$ needs only one initial $H$ mark. Start with the
last remaining vertex and reverse the eliminations. In a selected
column the two effective endpoints are joined in $T_H$. In an
unselected column opposite signs at the same vertex would give a
selected loop, so a zero entry implies that vertex is absent.
The pivot vertex occurs exactly once and all three other sites
are on later vertices. Rule 1 applies. This allows cancellations
in the additive entries before testing the row.

## A strict separation from using the rotations separately

On twelve sites numbered from zero let
$$
       C=[3,4,9,11,10,0,2,7,6,8,1,5]
$$
be an image list and let $E_j$ act by bitwise XOR with $j$.
Use the three rotations $C E_j$ for $j=0,1,2$ and distinguish
site $7$. Two rotations with indices $a,b$ have common matching
$E_{a\mathbin{\mathrm{xor}} b}$. Each pair acts transitively.
Number the four cycles of each rotation from zero in order of
least site. The table is obtained by reading the three
successive four-site blocks. For unselected squares it lists
cycle names in square order.
$$
\begin{array}{c|c|c|c}
 j & [7] & \text{selected edges} & \text{unselected squares}\\ \hline
 0&3&01&(0,1,0,2),\ (1,0,3,2)\\
 1&1&10,\ 02&(3,1,2,1)\\
 2&0&23,\ 30&(0,2,1,2)
\end{array}                                                     \tag{4}
$$
Reversing a square order has no effect on the rules. In each
row of (4) the alternating square words force all four cycle
values equal over every group. For row zero first identify $0,1$,
then $2$, then $3$. For the other rows the two selected edges
leave one letter occurring once in the last square. The mark at
$7$ registers every cycle in rows 1 and 2 by rule 1. In row 0
it registers only cycle 3. Its only square has neighbours in
different unmarked components, so rule 2 cannot advance it either.

Use $3r$ copies, $r$ of each type $t=0,1,2$. In type $t$ assign
$H,J,K$ the successive indices $t,t+1,t+2$ modulo three.
Left multiply **all three rotations** by the same cycle on
the $3r$ distinguished sites, fixing every other site. This
joins the distinguished cycles in each rotation and leaves the
three matchings unchanged. Each rotation now has $9r+1$ cycles,
the pairs are transitive, and $k=9r$. The $J$ square words
force all cycle values equal because the copies share a cycle.
Pinning its value to one gives the required trivial group.

For explicit $L$ choices take the following pairs locally in
types $0,1,2$ respectively:
$$
  ((0,2),(5,7),(8,10)),\qquad
  ((0,1),(4,5),(8,9)),\qquad
  ((1,2),(4,7),(9,10)).
$$
They form trees on the local $H$ cycles and therefore a tree on
the joined cycles. Set $W=Z L Z$. Then $P=H L$ is full and
$P L=H,\ P W=K$ both have $k+1$ cycles, so the matchings are
separately noncrossing. The half-turn equivalence gives passing
inputs.

In any one rotation, even starting with the shared cycle marked,
each of its $r$ copies of row zero needs a further mark inside
that copy. Rules 1 and 2 cannot reach the two missing components
from outside. In contrast two initial registrations at one
distinguished site give the third there. This marks the shared
cycle in all three rotations. In each copy the other two rows
of (4) now finish separately. Rule 3 supplies the missing
correspondences of row zero. Thus (3) uses at most two seeds
in this family. The example separates the seed counts, without
asserting a bound on the mixed count for arbitrary inputs.

[Checks with independently renamed charts, including the three-rotation rule](verify_three_simultaneous_registrations.py)
