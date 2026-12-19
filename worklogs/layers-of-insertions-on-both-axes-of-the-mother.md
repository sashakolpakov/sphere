# Layers of insertions on both axes of the four-return mother

Use the [arbitrary guest splice](arbitrary-guest-contacts-in-a-four-return-splice.md)
in the mother $\mathbb Z*C_2*C_2$. At each insertion the current
action is the guest, and a fresh passing host has $X,Y$ transitive.
The host can vary at every step. We may choose either axis and
either order of its two pairs and of their members, independently at
every step. The contacts on the current action need **not** intersect
earlier contacts or form a connected set over the whole history.

From a fixed rooted initial action of degree $n$, let $M$ be the
final degree. All resulting rooted simultaneous classes admit a code
of length
$$
                 O(M)+\sum_j b(H_j),                              \tag{1}
$$
where $b(H)$ is a self-delimiting description length for a host class.
The descriptions are given at their place in the code. There is no
input schedule to be specified separately. For example if there are
at most $C^d$ available hosts of degree $d$, the number of outputs is
at most exponential in $M$, since the sum of the host degrees is $M-n$.
This counts outputs, allowing many chronological orders of the same
changes. The [four-site hosts](recording-any-connected-set-in-one-new-dihedral-orbit.md)
are such an inventory since their two permutations are prefixes of
the same full cycle, up to renaming.

## One set of names for both axes

Write the four permutations on a common set as
$$
          \begin{matrix} A & B=XA\\ D=AY & E=XAY.\end{matrix}
$$
Products act rightmost first. These use the left products
$B,E$ in place of $AX,DX$, which are their conjugates by $X$.
The cycle counts are unchanged. The four pair transitivity tests
are exactly the row and column tests in this array. For example
$\langle A,XA\rangle=\langle A,AX\rangle$ and $(B,E)$ is the
simultaneous conjugate of $(AX,DX)$.

Write $(U,x,y)$ for local coordinates in which the operation uses
the active returns $U,Ux$ and the passive returns $Uy,Uyx$.
The two bits $f,e$ choose the active pair and its order.

| Axis | $U$ | $x$ | $y$ |
|---|---|---|---|
| Horizontal | $A Y^f X^e$ | $X$ | $X^e Y X^e$ |
| Vertical | $X^f A Y^e$ | $Y$ | $Y^e A^{-1} X A Y^e$ |

These changes invert in the mother itself. Horizontally recover
$X=x,\ Y=x^e y x^e,\ A=U x^e Y^f$. Vertically recover
$Y=x,\ X=U y U^{-1},\ A=X^f U Y^e$.
In the horizontal case the four words are the two rows with the
second column conjugated by $X$. In the vertical case they are the
two columns exactly. Thus the first-return test with all access paths
and the comparison tests are preserved, including when the new
matching is a conjugate of an old one.

Take the host in the local coordinates and pull it back by these
same formulas to define the fresh sites $N$. In formulas for the
insertion use $A,B,D,E,X,Y$ on the disjoint union before making
any changes. At the old sites $S=\{j_i\}$ and new host contacts
$h_i$ the left multiplier in local coordinates is
$$
                  W h_i=j_i,\qquad W j_i=h_{C^{-1}i},
$$
where $C$ is the common cyclic order on the passive host contacts.
Direct inversion of the table after $U\mapsto W U$ gives

| Axis | $A',D'$ | $B',E'$ | $X'$ | $Y'$ |
|---|---|---|---|---|
| Horizontal | $WA,WD$ | $(XWX)B,(XWX)E$ | $X$ | $Y$ |
| Vertical | $WA,WD$ | $WB,WE$ | $WXW^{-1}$ | $Y$ |

In particular a vertical operation may change an old $X$ pair.
Use the following set of **sites**, with $X$ taken immediately before
the operation:
$$
                           R=N\cup S\cup X(S).                    \tag{2}
$$
Every change of an old matching is confined to this set. Each
left multiplier in the table fixes its complement. Every site has
the same name throughout its lifetime, including across vertical
changes. The positions of the sources of incoming arrows need not
belong to (2).

## The four prefixes and disjoint changes

Write $K,L$ for the two host complements transported to $S$ by the
registration, extended by fixed points to the whole old set. In
the local active pair they are prefixes in transposition length
of $U,Ux$ on that set. Equivalently they are prefixes of the returns
on $S$, since their cycles are noncrossing subdivisions in the
original cycle orders. The first returns to old sites after insertion
are $K^{-1}U,L^{-1}Ux$, and the two passive permutations are
unchanged by first return. Indeed in the first active map a step to
$j_i$ enters $h_{C^{-1}i}$ and exits at $j_{P C^{-1}i}$, where $P$
is that host map's marked return.

Consequently each array entry $T=A,B,D,E$ has a prefix $p_T$,
supported on old sites in $R$, such that its new first return
to old sites is $p_T^{-1}T$. In the horizontal case assign $K,L$
to the active row in the chosen order, conjugating the prefix in
the second column by the current $X$. In the vertical case assign
them to the active column in the chosen order without conjugation.
The other two prefixes are identity. The horizontal conjugation
uses the same matching before and after that step, even if this
matching was changed by an earlier vertical step.

Two consecutive steps with disjoint sets (2) can be interchanged.
The second uses no site born at the first. Each acts on the same
old contacts with the same $X$ mates in either order. Its new
sites use its own pulled-back host coordinates. On the union with
both fresh sets the two multiplier tables commute, since the
supports are disjoint and neither operation changes the $X$ data
used by the other. This gives identical final actions. We also
need both individual steps to pass in the reversed order.

For a given array entry $T$ on the common old set let the two
prefixes be $p,q$. Both are supported on that old set, disjointly.
The first step increases the cycle count on this set by $\ell(p)$,
where $\ell$ denotes transposition length. The second increases it
by $\ell(q)$. Indeed if $T'$ is the whole permutation after the
first step, left multiplication by $q^{-1}$ leaves all cycles
avoiding the old set intact. Its return on the old set changes
from $p^{-1}T$ to $q^{-1}p^{-1}T$. Thus
$$
           c(q^{-1}p^{-1}T)=c(T)+\ell(p)+\ell(q).
$$
The factors commute and neither increase can exceed its length.
Both therefore give maximal increases in the other order, also
on the full intermediate domain by the same return argument.
The table determines the unchanged prefix assignments there.
Applying the splice criterion proves passage of both reversed
steps. This proof works when the two steps use different axes.

## Layers and their starting sites

In an actual chronological history assign a step to layer one
plus the greatest layer of an earlier step whose set (2) meets
its own, taking the empty maximum to be zero. Earlier steps meeting
it always have smaller layer. Within a layer all sets (2) are
disjoint. We can sort by layer using adjacent interchanges of
disjoint steps, which leave these sets unchanged. In particular
a contact at a site born earlier forces a layer strictly after the
birth, since every fresh site is included in (2).

For layer one use the initial sites as a list of possible starts.
For each later layer use just the union of sets (2) from the
preceding layer, in the numbering already available to the decoder.
Every step of this layer meets this list in at least one site.
None of its fresh sites has appeared yet. Choose one such site
as a representative and mark all these representatives by a bitmap
on the list. They are distinct. Execute the steps in representative
order, again permissible by disjointness. One bit per representative
specifies whether it is a contact itself or its current $X$ mate
is the contact. That mate cannot have changed during an earlier
step of this same layer. Record each set (2) for the next bitmap
as it is computed, without revising it later.

In fact one may always take a contact directly. Each set (2)
is closed under $X$ before its update on the disjoint union,
and is preserved by $W$, so it is closed under the new $X$
as well. Disjoint updates of the same layer do not affect this
property. The list for the next layer is therefore $X$-closed.
The checker allows either choice to exercise both naming rules.

The decoder starts with a fixed numbering of the rooted input
and gives fresh consecutive names in the order of decoding,
using a fixed representative of the supplied host class.
The encoder can use this numbering as well. When reordering
a layer, each birth set is renamed as a unit and these names
are used in all later steps. There is no need to match two
chronologies by a permutation of the new sites. For $r_j=|S_j|$,
the sum of bitmap lengths is at most
$$
                 n+\sum_j (|N_j|+2r_j)\le 3M.
$$
One continuation bit per layer and a constant number of bits per
step cover all flags.

## Reading from each start

Use the [cycle-length code](a-cycle-length-bound-for-intersecting-records.md)
separately at each start. Briefly, the two local prefixes act
transitively together by the transitive matching hypothesis on
the host and the [registration bound](arbitrary-guest-contacts-in-a-four-return-splice.md#registrations-when-the-host-matching-pair-is-transitive).
From the known contact follow a queue in the two active permutations.
At a discovered site read each as yet unprocessed prefix cycle
through it, giving its length in unary. Split it out by star
transpositions based at this site. The partners come from the
current permutation cycle, since each transposition has to split it.
Explicitly if the prefix cycle is $(i\,j_1\,\ldots\,j_s)$,
multiply on the left successively by
$(i\,j_s),\ldots,(i\,j_1)$ to apply its inverse. Give each
partner by a direction and its shorter distance along the current
cycle. Queue newly encountered sites. This recovers the selected
set and both prefixes. In the supplied host record mark the
contact subset by a bitmap and identify the contact corresponding
to the known start. Following the two prefixes recovers its entire
registration. These extra costs are $O(|N_j|)$.

For a split $d=a+b$ the shorter distance is $l=\min(a,b)$.
Its code costs $O(1)+2\log_2 l$ bits using a unary bit length
and the binary integer. The increase of the sum of logarithms
of cycle lengths is $\log_2(ab/d)\ge\log_2 l-1$.
Sum the potential over the four array entries. The prefixes
of one step give the same cycle lengths in local coordinates
as in the array, including after vertical changes. Restoring the
new sites can only increase the potential. Thus all distance
codes cost $O(M)$ by telescoping, since $\sum_j r_j\le M-n$
and the potential lies between $0$ and $4M$. This proves (1).

The proof only uses transitivity of the two complementary
permutations on the contacts. In general, use the
[separate passing pieces](arbitrary-guest-contacts-in-a-four-return-splice.md#where-a-factorial-registration-can-occur)
of a host with several such orbits. Insert them successively
in the same coordinates. Their disjoint contact sets give
commuting local multipliers, and their disjoint prefixes all
split cycles in any order since their product is a prefix.
This realizes the original insertion exactly, with (1) charging
the descriptions of the separate pieces. An arbitrary stock
of passing hosts or pieces still needs its own count.

[Mixed-axis interchanges, birth sites and layer decoding](verify_mixed_axis_layers.py)
