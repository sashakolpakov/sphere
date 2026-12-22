# Paths ending on the extra returns in the involution test

Use the [involution test](ternary-returns-in-the-ordinary-and-involutive-mother-counts.md#a-single-pole-per-site-for-involutions)
on $m=2k+f$ sites, with $Y,Z$ given and $X$ an unknown involution
having $f$ fixed sites and $k$ pairs. Require
$Y=XZXZ^{-1}X$ and the binary rank test. Put
$$
                         L=\sum_{C\text{ cycle of }Z,\ |C|>3}|C|.
$$
The number of solutions is at most
$$
                     C^m m^{(28k+3L+20f)/155}.                 \tag{1}
$$
In particular this gives $C^m m^{14m/155}$ for the
[modular subgroup count](two-coefficient-actions-and-a-mixed-relation-in-the-modular-mother.md)
at degree $m$. For the [prescribed symmetric fibre](eighteen-fixed-blocks-and-one-symmetric-fibre-in-the-modular-mother.md)
with $f=1$ and $Z$ cycles of length at most three apart from a single
five-cycle the bound is
$C_1^k k^{28k/155}$. In both cases the anonymous coefficient pair
costs only an exponential factor.

## Extra turns for short cycles

Use one variable per $X$ pair and one pole at each site.
In the equation $s_{Xi}=s_i^{-1}$ use the two poles for opposite
directions, putting $s_i=1$ at fixed sites. The ordinary rows,
one per nonfixed pair, are
$$
                       r_i=s_i s_{Zi}^{-1}s_{ZXi}.
$$
The two readings $r_i,r_{Xi}$ give the same cyclic word up to inversion.
The binary matrix is invertible. Shorten the turns through fixed sites
as in the involution test.

Call a $Z$ cycle good when it has length at most three and none of
the $s_i,s_{ZXi}$ around it are at fixed sites. The total length
of the other cycles is at most $L+6f$, since each of these two lists
is indexed by a permutation. On each good cycle add the virtual row
of its $s_{ZXi}$ in reverse cyclic order. This is a consequence of the
ordinary rows by $s_{ZXi}=s_{Zi}s_i^{-1}$.
For example at $(i,j,h)$ add $s_{ZXh}s_{ZXj}s_{ZXi}$.

The turns and alignments of these additional words can be supplied
at linear bit cost. For each $a=Xi$ with $i$ on a good cycle put
a virtual turn between $Ya$ and $Za$, recording the selected $a$
by a bitmap. Name its two ports by the $Y$ or $Z$ end and swap
these port names across $X$. In fact, for $j=Zi$ the turn between
the visits $s_{ZXj}$ and $s_{ZXi}$ goes from $ZXj$ to
$XZXi=YXj$. This accounts for all the virtual turns and crossings
at all three allowed lengths.

## The packets

At each $Z$ cycle group its incident ordinary ends, counted with
multiplicity, and its virtual row if present. An ordinary row has
ends at the cycles of $i,Xi$. At the packet draw a formal spoke per
site $i$ labelled $s_i$ and a rim slot per step $i\to Zi$ labelled
$s_{ZXi}$. The ordinary end at $i$ visits the two consecutive
spokes and the rim slot between them. At a monogon this gives two
visits to its one spoke. At a fixed $i$ there is no ordinary end.

Apply the [two-walk code](identifying-signed-classes-by-two-walks-in-the-flag-mother.md)
to the enlarged turn graph. Exhaust its short moves before a pivot.
Let $e$ count the disclosed original letters, $d$ the remaining
classes, $j$ the mergers via actual binary words, including the
virtual ones. Put $K=k-d-j$. All other mergers and disclosures
contribute one each to $K$. The number $T$ of distinct remaining
triple supports is at least $d$ by rank. The supports are linear,
meaning that distinct supports share at most one class. A row is
active with three distinct classes, binary with opposite visits
of one class, or fully disclosed.

At a good triangle $(i,j,h)$ use four points $0,i,j,h$, where $0$
is an extra point. The spokes are the pairs from $0$ and the rim
slots are $ij,jh,hi$. Each of the four triangles is one row.
Each pair occurs twice, giving a binary dependence. At each point
the poles of its incident pairs are joined by three turns of a
triangle. At $0$ these are the three $Z$ turns among $i,j,h$.
At $j$ they are the turns of the triangle on $Xj,XZXi,ZXj$,
using the virtual turn. Each pair uses opposite poles at its two ends.

Disclosed pairs form an equivalence relation on the four points
because a single unknown visit is impossible. As in the
[independent packet calculation](counting-the-slots-of-independent-flag-packet-relations.md)
the block sizes give these counts.

| Type | Sizes | Active | Binary |
|---|---|---:|---:|
| $A$ | $1,1,1,1$ | 4 | 0 |
| $B$ | $2,1,1$ | 2 | 2 |
| $C$ | $2,2$ or $3,1$ | 0 | 4 or 3 |
| $D$ | $4$ | 0 | 0 |

At $A$ all six letter classes are distinct. Otherwise two distinct
points have a common class pole in their turn triangles, and the pair
joining them has a short path between its opposite poles.
At $B$ the two active supports agree via three routes, one direct
and two through binary ends.


## Slots on paths and cycles

Use just slots with an occurrence in a non-omitted ordinary end.
Follow each spoke between its two ordinary ends and each rim slot
to the virtual row, leaving a free end at an omitted row.
Across each ordinary row join the corresponding occurrences.
A rim slot at one end of a row is a spoke at the other, and the
row's own occurrence, the first letter of $r_i$, is a spoke at both
ends. Each nonfixed letter gives one path. Its middle occurrence is
in its own row. On either side, at $a=i$ or $Xi$, follow the spoke
to the ordinary end at $Z^{-1}a$, if present. Then cross the latter
row and finish at a rim slot at the opposite end. If the ordinary
end is absent the path stops at an open spoke. This accounts for
every nonfixed occurrence, including at shortened rows.

Remove the disclosed paths. At an ordinary binary row replace its
two remaining connections across the row by joining locally the two
occurrences at each end. At a virtual binary row join its two
remaining free ends. All changes stay within classes. Cut every
remaining spoke at packets that are not good. Let $h$ count the
components visiting active rows after these changes and cuts.

At a good digon either both rim slots are known or both unknown.
In the first case both spokes are known or both unknown, giving
no active ends. In the latter case of unknown rim slots, if both
spokes are unknown then the two ordinary ends are active and their
supports agree via the two spokes and the virtual binary join.
Otherwise neither end is active. A good monogon has its rim disclosed
and has no active ends.

The independent packet calculation gives
$$
                          h\ge6d-3T.                           \tag{2}
$$
Indeed put three formal slots on each distinct active support.
The $A$ packets give dependencies on the support rows. A basis
among these dependencies has size at most $T-d$ since the support
rows have rank $d$. Identify the six pairs of slots of each selected
packet. In every unselected $A$ packet all six identifications
already hold. Any binary function on the slot classes gives
row sums satisfying the selected dependencies, hence all of them.
A still separated pair would violate the dependency by using the
indicator of one class since the six letter classes are different.
Thus each component visiting active rows has a single slot class,
including across $B$ packets and good digons. There is no intact
passage through a packet that is not good since its spokes are cut
and its rim ends are free. Every slot class occurs in such a component.
This gives $h\ge3T-6(T-d)$.

## Every active closed component uses a virtual join

Write $u,v$ for the numbers of binary ordinary and virtual rows.
There are $k-e-v$ paths before the cuts by counting free ends.
We claim
$$
                           h\le k-e+L+6f.                     \tag{3}
$$
It suffices to prove that every closed component visiting active
rows after the cuts uses a virtual join. It must use some local
join since the original components were paths. At a packet that
is not good no closed passage is possible. At a good digon with
active rows the only possible join is virtual. At a good triangle
of type $B$ with an active virtual row all passages end at it,
so they lie on paths. No closed component visiting active rows
can use a $C$ packet.

The only ordinary join left to consider is in a $B$ packet where
the disclosed pair is a rim slot, say $ij$ with $Zi=j$, $Zh=i$.
The join connects the spokes $0i,0j$. Following $0i$ out through
the other ordinary end at $h$, the occurrence is the second slot
of $r_h$, which is active. At the opposite end of this ordinary
row the same occurrence is on the rim. It reaches a virtual join,
since a free or active virtual end would stop the path. This
proves the claim. Each cut increases the number of paths by at
most one, proving (3).


## A second bound from the binary row graph

Let $z$ count the fully disclosed ordinary rows, and $b$ the good
packets where the virtual row is fully disclosed but some spoke
remains. In each such packet every spoke remains, every ordinary
end is binary, and their local joins form one closed component
through no active rows. This includes good monogons and digons.

Make a graph on the $k-e$ unknown letters with one edge per binary
row between its two unknown occurrences. Write $d_0$ for its component
count. The number of closed components before cutting is at most the
cycle rank $u+v-(k-e)+d_0$. Indeed each closed component gives
a binary circulation by recording the local joins at binary rows.
A collection with zero sum uses both local joins of each ordinary
binary row or neither, and no virtual binary join. Undoing the local
changes therefore gives a union of original components with no
free ends. These were all paths, proving independence. Add the
$k-e-v$ paths, subtract the $b$ local components and allow the cuts.
This yields
$$
                          h\le u+d_0-b+L+6f .
$$

The $j$ rows used for binary identifications are independent, since
at each use the chosen row is nonzero on the current assignments
while all previous ones vanish there. Those still binary form a
forest on the unknown letters, since they joined previously distinct
classes and those of their members that remain stay identified.
The other used rows are fully disclosed. Fully disclosed virtual rows
away from the $b$ packets are sums of fully disclosed ordinary rows
as binary vectors, by cancellation of the spokes. Therefore
$$
                   j\le (k-e)-d_0+z+b.
$$
Each nonfixed letter has at most three ordinary occurrences, of which
one is in its own row. At most $2f$ occurrences in the ordinary rows
are at fixed sites. Counting the known occurrences before shortening
through them gives $u\le3(e-z)+2f$. Consequently
$$
                   h\le k-j+2(e-z)+L+8f
                         \le d+K+2e+L+8f .                    \tag{4}
$$

## Counting the choices

While some class belongs to at least five distinct active supports,
disclose it by an explicit pair. Immediately make the binary
identifications from those supports. At least five are disjoint
because the supports are linear. Resume the two-walk rules.
Stop when all degrees are at most four. Then $3T\le4d$, so (2)
gives $2d\le h$. Adding twice (3) to (4) yields
$$
                       5d\le2k+K+3L+20f .
$$

For $s$ explicit pivots put $W=j-5s\ge0$. Since $k=d+K+j$
and $K\ge s$, the last inequality gives
$$
              3k\le31K-25(K-s)+5W+3L+20f .
$$
Finish the $d$ remaining classes by the
[fifth bound](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md).
The two-walk code discloses large classes for a linear total bit cost
and charges at most $1/13$ of a name per nonbinary short move by a
sufficiently small fixed multiple of $\log(2m)$ for its weight cutoff.
Ignoring $O(m)$ bits, the total cost in names is at most
$$
             s+d/5+(K-s)/13
              =(k-K-W)/5+(K-s)/13
              \le(28k+3L+20f)/155.
$$
This proves (1).


[Checks of slots, cuts, active cycles and the rank estimates](verify_modular_paths.py).
