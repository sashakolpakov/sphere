# Signed wiring of period-six returns

In the [fourth-power clock](five-occurrences-and-the-fourth-power-clock.md#one-plane-pair-and-a-fourth-power)
write $Q,P$ for involutions, $A=QP$, $K=QA^4$, with permutations
acting rightmost first. We give the entire period-six case, allowing
arbitrary wiring between paths and alternating circuits. All words
below are in reading order.

Use $r$ blocks each of types $R,S$ and $b$ blocks of type $C$,
on $k=12(r+b)>0$ names in total. The $R,S$ indices in each
block are modulo six. In a $C$ block use names $L_i,H_i$ indexed
modulo six. Take all the following letters independently in
each block. An input is an oriented pair of $P$, bearing a
letter on the first name and its inverse on the other. An output
is an oriented pair of $K$, bearing the displayed word on the
first name and the inverse word on the other.

| Type | Inputs | Outputs | Fixed by $P$ | Fixed by $K$ |
| --- | --- | --- | --- | --- |
| $R$ | $(0,5):a$, $(1,4):b$, $(2,3):c$ | $(0,2):ab$, $(5,3):bc$ | none | $1,4$ |
| $S$ | $(1,5):d$, $(2,4):e$ | $(0,3):de$, $(1,2):d$, $(5,4):e$ | $0,3$ | none |
| $C$ | $(L_i,H_i):z_i$ | $(L_i,H_{i+3}):z_i z_{i+1}z_{i+2}z_{i+3}$ | none | none |

Use any signed bijection of the outputs to the inputs. A positive
assignment sends the ordered pair to the indicated ordered pair,
and a negative assignment reverses the second order. Together
with any bijection of the $K$ fixed sites to the $P$ fixed sites
this specifies a permutation $\sigma$. The equation for a wire
is
$$
            \text{output word}=(\text{input letter})^{\epsilon},
                            \qquad \epsilon\in\{1,-1\}.             \tag{1}
$$
The fixed-site bijection contributes no relations.

On $R$ put $Qj=-j$, on $S$ put $Qj=1-j$, and on $C$ pair $H_i$
with $L_{i+1}$ by $Q$. The remaining tests are
$$
  \langle Q,\sigma\rangle\text{ transitive},\qquad
  c(\sigma)+c(\sigma Q)=5r+6b+2,\qquad
  \text{the group of (1) is trivial}.                              \tag{2}
$$
Here $c$ denotes cycle count. Up to relabeling blocks within
each type the number of passing systems is at most
$$
                             C_0^k S_{24k}                        \tag{3}
$$
for an absolute $C_0$. In particular arbitrary sizes of the two
sets of indices $r,b$ are allowed.

## Derivation and recovery

An orbit of $P,Q$ with $A$ of period six is either a six-name
path or a twelve-name alternating circuit. On the first there
is one six-cycle of $A$ and on the second two, interchanged by
$P$. On a path number the names in $A$ order. Both involutions
reverse that order, and by translating the origin one gets
$Qj=-j$ or $Qj=1-j$, with $Pj=Q(j+1)$. These are exactly $R,S$.
On a circuit choose the $L_i$ in one $A$ cycle and put $H_i=PL_i$.
Then $QH_i=L_{i+1}$ and $AH_i=H_{i-1}$. This proves the packet
list, since equality of the two fixed-site counts forces as many
$R$ as $S$ paths.

The numerical equation $P\sigma=\sigma K$ is exactly the signed
wiring condition. In the clock equations let $X$ be the input
array, with $X=1$ at $P$ fixed sites. At each $j$ the output is
$$
                X_j X_{Aj} X_{A^2j} X_{A^3j}.
$$
On $R$ the input array is $(a,b,c,c^{-1},b^{-1},a^{-1})$, and
on $S$ it is $(1,d,e,1,e^{-1},d^{-1})$. Direct cancellation gives
the table, including the empty words at $K$ fixed sites. The
circuit entries follow from the two directions of $A$. Since
$c(Q)=7r+6b$, the plane count of the clock is precisely (2).

Up to simultaneous renaming there are at most exponentially many
plane transitive pairs $Q,\sigma$. For example both $Q,\sigma$
are prefixes in transposition length of a common full order by
[the order construction](two-plane-matchings-on-one-slot-rotation.md#how-much-information-is-lost-by-forgetting-two-orders),
and the two noncrossing partitions in a numbered order cost at
most $4^{2k}$ choices. For a fixed pair the five-occurrence
transfer bounds the number of $A$ by $576k S_{24k}$. These give
$P=QA$. Naming the positions in every resulting block costs at
most $12!$ choices per block when their order within a type is
forgotten. The action then recovers every wire and fixed-site
assignment. This proves (3).

## A smaller test on wires

There are only $3r+6b$ outputs of length greater than one. Every
$S$ block also offers two one-letter wires, with the same two
inputs used as factors of its product $de$. Draw a signed arrow
from a one-letter output's letter to its assigned input. Each
letter has at most one incoming arrow and at most one outgoing
arrow. Hence there are paths, including isolated vertices, and
cycles. On each path use just its initial letter. At a later
position substitute it to the power given by the product of signs
along the path there. On each cycle choose one starting point
and do the same along all but the closing arrow. A negative cycle
requires the remaining letter to square to one, and a positive
cycle adds no relation.

These substitutions and the retained long equations give an
isomorphic group. They keep every occurrence inside a product
$de$, even when several such products now use the same letter.
There is one path for each longer output, since those outputs
account exactly for the inputs without an incoming arrow.

## Imprimitive assignments

Take any fixed system with $k_0$ names satisfying the numerical
tests in (2). Replace each block by $m$ copies. Give each wire
and each fixed-site assignment its own permutation of these
copies. Both ends of an output pair use the **same** permutation.
The orders and signs at its two sites are already in the base
system. These are exactly the lifts in which $P,Q$ act without
changing the copy index and the projection respects the wiring.
The presentation is still (1) with the corresponding indices,
and it maps onto the presentation on the base by identifying
copies of each letter.

For every cycle $W$ of $\sigma$ and of $Q\sigma$ on the base
let $T_W$ be the product of the copy permutations read along
that cycle in traversal order. Each step uses the permutation
at the site just before $\sigma$. With lifted transitivity
imposed the entire remaining plane condition is
$$
                    \sum_W (m-c(T_W))=2m-2 .                      \tag{4}
$$
Each base cycle lifts to $c(T_W)$ cycles, while $c(Q)$ multiplies
by $m$. Subtracting the plane counts proves (4). In particular
one can use any number of nonidentity return products at this
total cost. For a fixed base, independently renaming copies
once per block accounts for all changes preserving the projection
and the named roles. With the projection forgotten, giving
its values and the role names costs at most exponentially many
choices in $mk_0$.

## What the fixed-site assignments can join

Suppose the signed wires are specified but the $K$ fixed sites
have not been sent to the $P$ fixed sites. Form components using
all $Q$ steps and both specified steps of each wire, in either
direction. If (1) passes, $P$ preserves each of these components.
Indeed assign a value $f_i$ constant on each component in the
additive group of integers and take
$$
                         X_i=f_{Pi}-f_i.
$$
These values have the right inverse and fixed-site rules. They
are $f_{Ai}-f_i$, so the four-term sum at $j$ is
$f_{Kj}-f_j$. For every nonfixed $K$ pair the two specified steps
show that this is exactly $X_{\sigma j}$. Fixed $K$ sites give
zero on both sides for every completion. Thus triviality forces
all these assignments to vanish, proving the claim.

In particular all blocks lie inside those components. If there is
only one component, completing the missing fixed-site steps to a
plane system costs only exponentially many choices. Supply the
plane pair with the missing arrows marked in its full permutation.
Transporting one chosen name fixes the identification on the
remaining connected partial system. This conclusion does not
assume that all fixed-site assignments are local to individual
blocks.

## Eliminating the fixed-site bijection

In fact existence of a plane completion can be checked without
any search or group hypothesis. Put $I=\mathrm{Fix}(P)$ and
$J=\mathrm{Fix}(K)$ of common size $f=2r$. Write $s$ for the
partial $\sigma$ and $o$ for the number of components just used.
If $o>1$, every component must meet $J$ to allow transitivity,
since each component contains equally many sites of $I$ and $J$.
Assume this condition. Let $c_0$ count all closed cycles of $s$
and $Qs$ combined. Let $L:I\to J$ follow the remaining paths
of $s$ from their sources to their sinks. Likewise $R:I\to J$
follows the paths of $Qs$, starting at $Qi$ for $i\in I$.
Count paths of length zero. Both maps are bijections preserving
components. Set $W=R L^{-1}$ on $J$.

A transitive plane completion exists exactly when
$$
           c_0+f+c(W)-2(o-1)=5r+6b+2.                            \tag{5}
$$
When it exists, choose any spanning tree of the components and
for each tree edge a transposition of two sites of $J$ in the
corresponding components. Let $T$ be the product of those
transpositions in any order. Use $H=L^{-1}T$ for the missing
bijection from $J$ to $I$. This works also for $o=1$ with
$T=1$, including the empty set.

Indeed for any $H$, put $T=LH$. The new cycles of $\sigma$ and
$Q\sigma$ return to $J$ by $T$ and $WT$. To maximize
$c(T)+c(WT)$ subject to transitivity, factor $T$ minimally
into $f-c(T)$ transpositions. Start with the $o$ components,
joining parts whenever a factor goes between them. The end
has one part since the transpositions generate $T$ and $L$
respects components. Each of the $o-1$ joining steps must merge
two cycles when multiplying $W$ by these successive factors.
Every other step adds at most one. This gives the upper bound
$f+c(W)-2(o-1)$. For the tree choice every step joins, and
the generated permutation $T$ has a cycle on each connected
set of the chosen transpositions, hence connects the original
components together. This attains the maximum. All transitive
pairs satisfy $c(Q)+c(\sigma)+c(Q\sigma)\le k+2$, proving (5).

Thus (1) and (5), with the stated component condition, suffice
to count signed wire assignments without the missing arrows
against the same bound (3). A chosen completion recovers the
partial assignment by deletion.

[Verification of the signed gates, transport lengths and fixed-site calculation](verify_period_six_wiring.py)
