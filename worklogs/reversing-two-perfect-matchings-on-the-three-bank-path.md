# Two reversing perfect matchings on a fixed three-bank path

Use the [three-bank test](three-banks-of-the-twisted-square-from-one-positive-conjugator.md).
Products act rightmost first. On $n$ sites fix two prefixes $P,Q$ of
one full numerical cycle, in transposition length. Vary $E$ with
$$
     cE=cP+cQ-1,\qquad K=P E Q^{-1}\text{ full},\qquad E\le K.        \tag{1}
$$
Use one generator per $E$ cycle, and impose the positive products in
forward order on all $P,Q$ cycles. Let $B_n$ be the maximum number
of $E$ giving the trivial group at one fixed $P,Q$.

## A single matching to vary

On $N=2n$ sites $0,\ldots,N-1$ fix
$$
  A=(1\,2)(3\,4)\cdots(N-3\,N-2),\qquad
  B=(0\,1)(2\,3)\cdots(N-2\,N-1).
$$
Thus $A$ fixes the endpoints and $K_*=AB$ is full. Fix any
$D\le K_*$ with an even number $2m_l$ of cycles of each length $l$.
Pair those cycles by length and reverse the cyclic order on each
matched pair, with any one of $l$ shifts. This specifies a perfect
matching $S$. Put
$$
  T=S D,\qquad P'=A S,\qquad Q'=B T.                               \tag{2}
$$
Test just the following.

* $cP'+cQ'=cD+1$.
* The positive $P',Q'$ products in one generator per $D$ cycle
  give the trivial group.

Write $M_N$ for the maximum number of passing $S$ at one such $D$.
Then
$$
       B_n\le 4^{2n} M_{2n},\qquad
       M_N\le N\,16^N B_N .                                         \tag{3}
$$
Thus by the three-bank comparison, unbounded $\log(1+M_N)/N$ is
equivalent to the unrestricted superexponential lower bound.
There are exactly $\prod_l l^{m_l}(2m_l-1)!!$ candidates before the
two tests. In the first inequality it suffices to take $D$ with the
cycle type of two copies of an input $E$, allowing the union of
types when counting many inputs.

One may restrict to involutions $E$ on the left and $D$ on the right
throughout (3), with the same inequalities for those restricted
counts. Then $D$ is just a partial noncrossing matching on $K_*$,
and $S,T$ commute. For $2f$ fixed sites and $2j$ transpositions
of $D$, pair the fixed sites arbitrarily and pair the transpositions
arbitrarily with one bit per paired pair. Thus the initial count is
$(2f-1)!!\,2^j(2j-1)!!$. On the fixed sites the two matchings agree.
Each other orbit is an alternating square. If the original $P,Q$
cycles have length at most three then in the lift all $P',Q'$ cycles
still have length at most three apart from one designated $P'$ cycle
of length at most six.

## Why the second plane test is automatic

Equivalently $S,T$ are perfect matchings with $S T=D$. Indeed they
then conjugate $D$ to its inverse. They cannot stabilize a $D$ cycle
individually. On such a cycle their maps in cyclic coordinates would
be $i\mapsto b-i$ and $i\mapsto b-1-i$, and one has a fixed point.
Conversely each reversal between different cycles gives both perfect
matchings. They commute exactly when $D^2=1$.

The products in (2) satisfy
$$
 S P' S=P'^{-1},\qquad T Q'T=Q'^{-1},\qquad
 P'DQ'^{-1}=AB,\qquad S(K_*D^{-1})S=P'^{-1}Q'.
$$
In particular the count test and $D\le K_*$ give
$cP'+cQ'+c(P'^{-1}Q')=N+2$. The group test implies transitivity of
$P',Q'$. In the additive test, each joint component supplies a
dependency, the sum of the $P'$ rows minus the sum of the $Q'$ rows
there. There is room for just one. Hence $P',Q'$ have a
[common full upper cycle](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md#what-the-two-orders-give-for-free).
They now give a genuine three-bank pass at size $N$, with $E'=D$.
In particular the switched pair $P',D Q'D^{-1}$ is just the pair of
inverse rotations conjugated by $S$.

Rename this common upper cycle numerically. The two prefixes have at
most $16^N$ choices by noncrossing, and then the renamed $D$ has at
most $B_N$ choices. To restore the path record just the image of
its endpoint 0. In the renamed system $P'DQ'^{-1}$ is the renamed
$K_*$. Match its successive powers at the given site with the powers
of $AB$ at 0. This reverts the entire renaming, after which $S=A P'$.
This proves the second inequality of (3), even counting all $D$
together.

## The reversed double

From (1) take two banks, first in the original numbering and second
in switched numbering. Set
$$
  P_0=P\oplus P^{-1},\qquad
  Q'=Q\oplus(E Q^{-1}E^{-1}),\qquad
  D=E\oplus E^{-1}.
$$
Take $S$ swapping equal names across the banks and $T$ sending a first
name $i$ to the second name $E i$, with its inverse in the other
direction. Thus $D=S T$. Set $p$ to be name 0 of the first bank and
$$
  \tau=(p\,,P_0 S p),\qquad P'=\tau P_0 .
$$
The matching $P_0 S$ joins the two banks throughout, and multiplying
by $\tau$ on the left simply erases one of its pairs. Hence
$A'=P'S$ is an involution fixing just the two indicated sites, and
$S$ reverses $P'$. Also $B'=T Q'^{-1}$ is a perfect matching
between banks, since $T$ reverses $Q'$. Now
$$
        A' B'=P' D Q'^{-1}
             =\tau\big(K\oplus (P^{-1}Q E^{-1})\big).
$$
Both orders before the join are full, since the second is conjugate
to $K^{-1}=Q E^{-1}P^{-1}$. The join makes the product full. Thus
$A',B'$ give a single alternating path. The join merges precisely
two $P_0$ cycles, so
$$
                   cP'+cQ'=2cP+2cQ-1=cD+1.
$$
It also merges one cycle from each bank of $P_0^{-1}Q'$ when
passing to $P'^{-1}Q'$. Those banks have equal cycle counts
$n+1-cE$. For the first this follows from the input plane equality.
Indeed $P,Q$ are common prefixes and connected by the row
dependencies at a pass. For the second the relevant
permutation is $P E Q^{-1} E^{-1}=K E^{-1}$ and the count follows
from $E\le K$. It follows that $c(P'^{-1}Q')=N+1-cD$.
The identities above, with $A',B'$ in place of $A,B$, give
$D\le A' B'$.

For the group, first omit the joined $P'$ word. On bank one the
remaining words are all the original words except one $P$ word.
This missing word follows. The positive product around the common
upper cycle is one from the $Q$ products, by erasing successive
consecutive blocks of the noncrossing partition. Erase instead all
$P$ blocks except the omitted one. This is possible by doing the
erasures in each gap of that block. Its product must therefore be
one. On bank two rename each generator as the inverse of an
independent copy of the corresponding old generator. The $P^{-1}$
words now give the old $P$ words inverted. The switched $Q$ words
likewise give the old $Q$ words inverted since $E i$ and $i$ carry
the same generator. Hence the missing bank-two word follows too.
The joined row is just a concatenation of cyclic readings of the two
missing rows. The lifted presentation therefore gives the free product
of two copies of the original group. In particular a trivial group
stays trivial. The argument includes singleton cycles on either side
of the join.

Finally number the alternating path $A',B'$ from $p$, making its two
colours $A,B$ as in (2). The inverse is deterministic when the old
$P,Q$ are fixed. Restore $\tau$ as the pair of endpoints, undo the
join by $P_0=\tau P'$ and take the joint orbit of $P_0,Q'$ at 0.
It is precisely the first bank since the old $P,Q$ are transitive.
Starting from old name 0 there, propagate the old names by $P,Q$,
then read $E$ from $D$ on this orbit. Consequently the construction
is injective at fixed $P,Q$ and costs only the at most $4^{2n}$
choices of the prefix $D$. This proves the first inequality of (3).

## A smaller matrix on the path

For any (2) at the count equality, the $A,S$ graph has one path and
possibly alternating circuits. Its path yields a single $P'$ cycle
reversed by $S$, whereas each circuit yields two $P'$ cycles exchanged
by $S$. The $B,T$ graph has only circuits, giving paired $Q'$ cycles
exchanged by $T$. Thus the exceptional row is intrinsic. At a pass it
can be discarded by the same common-upper-cycle argument.

Write $cD=2g$. Delete the exceptional row and choose one of each
remaining row pair and one of each $D$ cycle pair. On these selected
rows let $M_0,M_1$ count occurrences of the selected and partner
letters, respectively. Both matrices are $g$ by $g$. The full
additive test after deletion has matrix
$$
                   \begin{pmatrix}M_0&M_1\\M_1&M_0\end{pmatrix}.
$$
Indeed $S$ and $T$ exchange the same pairs of $D$ cycles. Thus the
binary test is exactly nonsingularity of $M_0+M_1$ over the binary
field, since the deleted row is always additively redundant. Integral
triviality requires both $M_0+M_1$ and $M_0-M_1$ to be unimodular, by
the determinant identity over the rationals. In the commuting case
each column of $M_0+M_1$ counts at most four sites in total, or two
for a common pair. More precisely it counts the incidences of that
orbit with the selected rows, one per $S$ pair on the $P'$ side
apart from the omitted row and one per $T$ pair on the $Q'$ side.

[Checks](verify_reversing_three_bank_path.py) cover the path, inverse,
group assignments and projected matrices.

## Collapsing the two parity classes

The lift has $S,T$ both exchanging the even and odd positions. Indeed
before numbering the path, all its nontrivial edges go between the
two banks. Thus (3) holds even with this restriction on $M_N$.
There is a shorter criterion on $n$ sites alone.

Fix a full numerical order $C$ and two prefixes $E,F\le C$ of the
same cycle type. Vary $V$ with $V E V^{-1}=F$. Set
$$
             P=C V,\qquad Q=V E .
$$
Require $cP+cQ=cE+1$ and the positive $P,Q$ words on $E$-cycle
letters to give the trivial group. Let $J_n$ maximize the passing
count over the two prefixes. Then
$$
              B_n\le 16^n J_n,\qquad J_n\le n\,16^n B_n .            \tag{4}
$$
The same statement holds throughout for involutions $E,F$, which
are two partial noncrossing matchings.

Indeed, on the path name $2i,2i+1$ by $i$ in their respective banks.
Write $S,T$ from even to odd as $V,W$. Then $D$ acts by
$E=V^{-1}W$ on the even bank and $F^{-1}=V W^{-1}$ on the odd bank.
The $AB$ order reads $C$ on evens followed by $C^{-1}$ on odds
with $C$ the numerical successor. Thus the prefix condition on $D$
is exactly $E,F\le C$. After restoring the missing pair of $A$, the
products in (2) restrict on evens to $C V,V E$. On odds they restrict
to $V P^{-1} V^{-1},W Q^{-1}W^{-1}$, respectively. Renaming the odd
bank by $V^{-1}$ recovers precisely the reversed double above.
The count conditions correspond since the join loses one cycle.
If the path passes, a solution on the even bank extends by assigning
one on the odd bank, so the shorter test passes. Conversely a pass
of the shorter test gives a common upper cycle as shown next, so
the doubled group calculation applies and the path passes.

Here is a direct proof of (4) independent of the doubled group.
For the shorter criterion,
$$
        P E Q^{-1}=C,\qquad
        c(P^{-1}Q)=c(C^{-1}F)=n+1-cE .
$$
Consequently the count equality and the group test give connected
plane $P,Q$, hence a common upper cycle. Renaming that cycle
numerically, record the two renamed prefixes, the renamed $E$ and
the image of 0. The equation for $C$ recovers the entire numbering,
then $V=C^{-1}P$. Conversely, at fixed $P,Q$ in (1) simply rename
$K$ to $C$, taking 0 to 0. Then $V=C^{-1}P=Q E^{-1}$ in the new
names, and $F=V E V^{-1}$ is a prefix of $C$ by the displayed cycle
identity and the old plane equality. Record $E,F$ and the successful
$V$. Recover the original names by propagation from 0 under the
known connected pair $P,Q$. This proves both inequalities.

## A gradient identity and the chosen-end family

In the shorter criterion put $R=E^{-1} C$. For $E$-constant labels
the lists on $P,Q$ can equally be read on $R Q,Q$, since
$E^{-1}P E=R Q$. At the count equality
$$
                 cQ+c(RQ)+cR=n+2.
$$
Require transitivity of $R,Q$, which is necessary by the same row
dependency test. The [two-list integration](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md#the-free-group-behind-the-equations)
then gives precisely
$$
                  x_i=h_i h_{Q i}^{-1},\qquad h_{R i}=h_i,
$$
with one $h$ pinned. The integration applies also to unequal cycle
counts. Indeed take a full upper order of $Q,RQ$, integrate on it
using each product list separately and its complementary tree, and
invert the potential values to use the displayed convention.
The answers agree by uniqueness on the full order and are constant
on cycles of $(RQ)Q^{-1}=R$. Conversely these values telescope
on both lists. Thus $x_{E i}=x_i$ gives exactly
$$
                h_i^{-1} h_{E i}=h_{Q i}^{-1}h_{F Q i},             \tag{5}
$$
since $Q E Q^{-1}=F$. The test is that (5) forces the $h$ to be
constant. For an involution $E$ its edges form a tree on $R$ cycles,
by fullness of $ER$ and $|E|=cR-1$. The left sides on one end per
edge are free coordinates, and the right sides are products along
the corresponding tree paths.

For [one chosen end per pair](an-involution-on-one-end-of-each-edge-of-the-klein-mother.md)
the old $Q$ is a perfect matching, and $E$ pairs the chosen ends.
Thus $Q'=BT$ is perfect in the reversed double. In addition to
$S T=T S$ we have $B T=T B$, with no common pair of $B,T$. In
(4) the two noncrossing matchings $E,F=Q E Q$ now have complementary
supports. These are precisely the slots of the
[half-turn test](the-half-turn-and-two-noncrossing-matchings-in-the-free-mother.md)
with its $P,L,W,Z$ equal here to $C,F,E,Q$, respectively.
Its numerical test is $c(C Q E)=c(P)$ equal to one plus the number
of transpositions of $E$. Its square presentation uses potentials
on $C F=P Q$ and equality of the $Q$ gradients across $E F$.
This is the same group by the chosen-end calculation, since
$Q$ inversion of the letters extends $E$ invariance to $F$
invariance. After the optional vertex splitting in the chosen-end
construction the two supports may leave unused pairs, while
the two commutations and the length bound still hold.
