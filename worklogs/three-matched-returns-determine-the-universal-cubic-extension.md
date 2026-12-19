# Three matched returns determine the universal cubic extension

Use the [universal involutive action](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
of the index-six free subgroup of $\Lambda=S_3*_{C_2}S_3$.
Compose permutations rightmost first. For the actions used in that
reduction it suffices to count **three bijections between lists of
cycles**, with shifts. The respective cycle lengths are exactly
$4,9,6$ before insertions. The other transports are determined by
the permutation equation and binary rank. This assertion concerns
the entire universal construction on arbitrary input size.

There is also a reduction on the final actions that requires no
undoing of insertions. In the [alignment of two actions](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md)
one only needs to identify cycles meeting the specified six sets
of old names. Every final cycle of length three can be omitted.
The proof actually omits all cycles supported on the complementary
roles, regardless of length.

## Determination from one known arrow per row

Fix $Y,Z$ and consider $K^2=YKZ$ with $Y^2=1$. Put
$J=K^{-1}Z$, so $J^2=1$ and $K=ZJ$. Assume
$(T_K h)_i=h_i+h_{Ki}+h_{Zi}$ is invertible over $\mathbb F_2$.
This holds if the native stabilizer quotient is trivial.

**Lemma.** Suppose $P$ is a set of names meeting each triple
$(i,Ki,Zi)$ in at least one position. Then the restriction of
$J$ to $P$ determines $J$ among *all* numerical solutions for
these coefficients.

Indeed compare with any other solution $K'$. Put $h_i=1$ where
$K'i\ne Ki$ and zero elsewhere. No row contains just one changed
occurrence. The identity $K(Ki)=Y K(Zi)$ forces the remaining
arrow from the other two. In particular if only the first arrow
changed, injectivity of $K'$ and $K'(Ki)=K(Ki)=K'(K'i)$ give
a contradiction. Agreement on $P$ rules out three changed
occurrences. Thus $T_K h=0$. This includes rows with repeated
positions, and the second solution need not have full rank.

## The twelve types in the free subgroup

Before the insertions take the [thirty-dart substitution](pinning-the-visible-components-of-a-universal-twisted-square.md#from-a-four-colour-action-to-two-permutations).
The four paths of length three have roles $0$ through $23$ in
order $a,b,c,d$, with forward and reverse darts consecutive
along each path. The two connecting paths have roles $24,25$
and $26,27,28,29$. The rank order in the flag input is
$(3,0,2,1)$. Write
$$
 K=CB,\qquad Y=CBC^{-1},\qquad Z=BCB,\qquad W=Y^{-1}Z .
$$
The reversal $B$ is an involution. On projecting to one copy
of each role, $W$ has the following cycles. Call their lifts
the indicated types.

| Type | Roles | Type | Roles |
|---|---|---|---|
| 0 | 0,26,15 | 6 | 7,20,27 |
| 1 | 1,10 | 7 | 8,28,19 |
| 2 | 2,9 | 8 | 11,24,16 |
| 3 | 3,12,29 | 9 | 13,22 |
| 4 | 4,23,25 | 10 | 14,21 |
| 5 | 5,6 | 11 | 17,18 |

Project each $J$ pair to the unordered pair of its $W$ types.
The rows $(i,Ki,Zi)$ give exactly the following five multisets
of three such pairs. This is direct substitution in the
thirty-role action, with $J=K^{-1}Z$.

| First pair | Second pair | Third pair |
|---|---|---|
| 0,5 | **1,2** | 3,4 |
| **1,2** | 5,8 | **6,7** |
| 0,8 | 3,4 | **6,7** |
| 4,11 | **6,7** | **9,10** |
| 0,8 | 3,11 | **9,10** |

Thus it suffices to know $J$ on the six types in bold, subject
to verifying the insertions below. It bijects types 1 and 2,
6 and 7, 9 and 10 respectively. Each such union is preserved by
$WJ$, which alternates the two types. As $WJ=KZK^{-1}$ and
$Z$ has only two- and three-cycles, $WJ$ consists there of
two-cycles. Hence $JWJ=W^{-1}$ there and the bijection of each
pair of types consists of reversed cyclic identifications.

The return words in these three pairs are respectively comparisons
of the two colours $ab,bd,cd$ up to inversion and basing, by
the cited path substitution. On a shore, the rank changes $3,0$
commute and the comparison has length two. The rank changes
$0,1$ and $2,1$ give the three orders around the corresponding
three-letter flag residue on a shore. Equivalently the products
of adjacent swaps of an ordered tetrahedral flag have order
three. Each flag has all its orders, so these lengths are exact.
The lifted $W$ lengths are therefore $2\cdot2,3\cdot3,2\cdot3$.

## Insertions preserve the determination

For the simultaneous type I insertions let $s$ exchange each
selected old $i$ with its fresh name $i^+$. Extend old
permutations to fix the new names. For the final action,
$$
              K'=Ks,\qquad Z'=Zs,\qquad J'=sJs .                \tag{1}
$$
Here $J'$ is notation for the final involution. The selected
old positions are fixed by $J'$. The row based at $s i$ for
**any** old $i$ has positions
$$
                              s i,\quad Ki,\quad Zi .           \tag{2}
$$
If the first position was the known one before insertion, its
new value under $J'$ follows by (1). If a later position was
the known one, it is either fixed by $J'$ or its new image
is obtained by applying $s$ to its old image. All other rows
are based at selected old names, hence have a known first
position. The lemma applies to the final action, where binary
invertibility is available. It is unnecessary to assume binary
invertibility before insertion.

## Recovering the old lists at exponential cost

Write $s=\prod_i(i\,i^+)$ as above and $t=\prod_i(Ki\,i^+)$.
The new $Y'=tYt$ gives
$$
                  W'=t(YtY)W s .                              \tag{3}
$$
In this formula the old $W$ has been extended by fixed points.
If the old number of joint orbits was $o$, we used $r=o-1$
insertions. On the old set of size $q$ the cycle sum for
$Y,Z,W$ was $q+2o$. On the final set of size $n=q+r$ it is
$n+2$, by the [two-tree calculation](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
The cycle counts of $Y,Z$ have increased by $r,0$ respectively.
Thus $c(W')$ is exactly $3r$ less than that of the **extended**
$W$. Every transposition in (3) merges two cycles at the time
it acts, on whichever side.

Consequently, given $W'$ the three intermediate permutations
$$
                  W,\quad W s,\quad (YtY)W s
$$
can all be recorded for at most $4^{3n}$ choices. Indeed a
merger concatenates cyclic lists with appropriate choices of
origin. A previous permutation partitions each final cycle
noncrossingly and uses the inherited order on every part. This
follows by induction, since the two lists in any concatenation
occupy disjoint intervals. A noncrossing partition of a cycle of
length $l$ has at most $4^l$ possibilities. This argument works
separately on each final cycle, with no arbitrary choice of
identifications of lists. By taking quotients one recovers $s,t$.
In particular **all** the arrows $i\mapsto Ki$ for selected
$i$ are known. From $Y',Z'$ one recovers $Y,Z$ as well. The
roles and the distinction between fresh and old names need
only a fixed alphabet per name.

## Bounds on the maximum fibre

For fixed $Y',Z'$ in the involutive reduction fix also the
preceding records, and the offsets in the three reversed cyclic
identifications. Use the least name in a cycle as origin.
Let $B_n$ be the maximum number of distinct triples of cycle
bijections for such fixed data, requiring a realization by a
passing universal action of size $n$. Here the universal actions
are those constructed by the cited thirty-role substitution and
the type I pins, in the numerical prefix labelling. A missing
maximum is zero. Then
$$
        B_n\le 48n S_{6n},\qquad
        S_N\le C^N\max_{360N\le n<420N} B_n .
$$
For the first bound different triples give different numerical
solutions, since $s$ and the old lists are fixed. Apply the
[involutive reduction](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
For the other direction, the two prefixes, records and offsets
cost at most exponentially many choices. The lemma and (1)–(2)
give uniqueness of the extension. The inverse in the same
reduction costs at most exponentially many choices of flag data.
This proves both inequalities.

Alternatively fix the final two actions $(Y',W')$ and $(J_0,V)$.
For an identification $pW'=V^{-1}p$ let $J'=p^{-1}J_0p$.
Mark in **both** actions the union of the cycles meeting the
six old types in bold. This costs at most $4^n$ choices. If
$p$ is supplied on that union, both ends of every required pair
in (1) are identified. Indeed if a selected $i$ is an end then
$i^+=s i$ lies on the same final cycle as $i$, by the first
merger in (3). Thus $J'$ there gives exactly the arrows used
above. The same argument only needs marks of the old roles and
the fresh names on the first side, since the predecessor of
$i^+$ under $Z'$ is $i$. For $r_l$ marked final cycles of
length $l$ this gives the fixed-profile upper bound
$$
                        C_0^n \prod_{l\ge 4} r_l! .
$$
Here $r_l=0$ for $l<4$ by the merger property. The choice
of second action and all offsets are absorbed as in the
[two-action bound](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md).
These estimates remove whole lists, but the three retained
permutations can still have linearly many entries.

[Checks of the role table, mergers, rank and recovery](verify_three_matched_returns.py)
