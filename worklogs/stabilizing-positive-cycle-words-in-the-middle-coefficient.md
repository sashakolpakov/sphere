# Stabilizing positive cycle words for a common clock

Use rightmost-first products. Let $p,q$ act on $m\ge1$ sites with
$c p=c q=g$. Use one letter per $p$ cycle and the positive product
of the letters in order around each $q$ cycle as its relator. Write
$G$ for this group. Put
$$
             d=p q^{-1}p^{-1}q .
$$
Assume
$$
 \langle p,d\rangle\text{ transitive},\qquad
                  c d=m+2-2g .                                      \tag{1}
$$
These are the transitivity and cycle conditions
of the [positive presentation test](positive-presentations-and-binary-planar-rotations.md),
now allowing arbitrary valencies. Assume also that the $g$ by $g$
matrix of intersection sizes of $p$ and $q$ cycles has full rank
over some field. This is necessary if $G=1$ by abelianization.

This improves the [earlier common cycle construction](padding-positive-rotations-to-a-common-full-cycle.md)
from $m+6cd-4$ to $m+4cd-4$ sites, using the other product convention.
Put $f=cd$. On $M=m+4(f-1)$ names there
are permutations $P,Q$ with $cP=cQ$ giving the **same group** and
a full cycle $V$ satisfying
$$
               P,\ Q^{-1}P Q\le V,\qquad VP^{-1}Q\text{ full}.       \tag{2}
$$
Here $A\le B$ means $|A|+|A^{-1}B|=|B|$ in transposition length.
The [padding construction](positive-cycle-words-by-padding-the-middle-coefficient.md)
then gives an algebraic transfer to the middle coefficient. In
particular the number of simultaneous classes of $(p,q)$ satisfying
(1) and $G=1$ is at most
$$
                       C^m S_{576(2M+1)}
$$
for each fixed $m,g$ and an absolute constant $C$. One can use
$M=5m$ uniformly by carrying out both operations below at all sites.

## Two ranks on the cycles of the commutator

Call the $d$ cycles faces. The pair $q,d$ is transitive too. In
fact if a function $f$ over that field is invariant under $q,d$, then
$f(pi)=f(pq^{-1}i)$ since $d(q^{-1}pi)=pq^{-1}i$. So the
differences $f(pi)-f(i)$ are constant on $q$ cycles and sum
to zero on $p$ cycles. The rank assumption forces zero differences.
Then $f$ is constant by (1).

For a set $A$ of faces, also denoting the sites they contain, form a
graph on the $p$ cycles by joining the cycles containing $i$ and $j$
whenever $i,j$ lie on one face in $A$. Write $r_p(A)$ for its
binary incidence rank, equal to $g$ minus its component count.
Define $r_q$ likewise. For a partition into two nonempty sets $A,B$
let $a$ be the number of components on $p$ cycles touched by $A$,
ignoring untouched cycles. Similarly let $b$ count components
on $q$ cycles touched by $B$. Each rank equals its touched cycle
count less the corresponding component count. The two touched
counts sum to at least $g$ by a perfect matching of $p$ with $q$
cycles at common sites, obtained from a nonzero determinant term. Hence
$$
                 r_p(A)+r_q(B)\ \ge\ g-a-b.                         \tag{3}
$$

## Selecting arrows on the commutator orbits

Take a root face $H$. On the faces use a spanning tree directed
toward $H$ with arrows induced by steps $i\to pi$ and another
directed away from $H$ with arrows induced by steps $i\to qi$.
Both directed graphs are strongly connected by transitivity and
finiteness. Keep the site realizing each tree arrow.

At least $a-\mathbf1_{H\in A}$ selected $p$ steps go from $A$ to
$B$. Indeed follow the first tree from one face of each component
counted in $a$. Up to the first exit all faces visited stay in that
component, since each $p$ step stays on one $p$ cycle. At most the
component containing $H$ need not exit. Similarly, following the
second tree **backwards** from $B$ gives at least
$b-\mathbf1_{H\in B}$ selected $q$ steps from $A$ to $B$. Thus
the two trees supply at least $a+b-1$ forward crossings of every cut.

## Adding the sites

For each selected $p$ step $i\to pi$ take two fresh names $x,y$,
extending permutations to fix them before the update. Use the
following operation once per selected step, with all symbols on
the right referring to the current permutations.
$$
  p\gets p(x\ y),\qquad q\gets q(i\ x),\qquad
  d\gets (p i\ \ y)\ d\ (i\ x).                                    \tag{4}
$$
The formula for $d$ follows by multiplying the new commutator. It
inserts $x$ after $i$ and $y$ before $pi$ without changing the face
set. Even if both insertions are on the same arrow the two sites
are in the indicated face. The added letter is killed by its
singleton word at $y$, so its insertion after $i$ does not change
the group.

For a fixed partition $A,B$ the new $p$ cycle touches $A$ when
either new site is there. This adds at least one to $r_p(A)$
in that case, since every face still has old sites. The new $q$
cycle adds one to $r_q(B)$ when $y$ is in $B$. No old incidence
is lost. The sum of ranks therefore increases by at least
$1+\mathbf1_{\{i\in A,\ pi\in B\}}$, while $g$ increases by one.
The old $p$ arrows are unchanged. A $q$ step
is at most subdivided by inserting $x$ in the face of $i$.

For each selected original $q$ step $i\to qi$, schedule the original
site $j=p^{-1}qi$ using the **original** permutations. At each such
$j$ take two more fresh sites $x,y$ and put
$a=pj,\ b=q^{-1}a$ before the operation. Use
$$
 p\gets p(j\ x),\qquad q\gets q(x\ y),\qquad
 d\gets(a\ x)\ d\ (b\ y).                                          \tag{5}
$$
Indeed the new commutator is
$(a\ x)(x\ y)\ d\ (b\ x)(x\ y)=(a\ x)\ d\ (b\ y)$.
The new $q$ cycle gives one relation expressing the new letter at
$y$ as the inverse of the old letter at $j$. The old words remain.
Now $x$ is in the face of $a$ and $y$ in the face of $b$. The
rank sum increases by at least
$1+\mathbf1_{\{b\in A,\ a\in B\}}$ by the same reasoning.

At the scheduled operation $a$ is still the original $qi$,
since the sites $j$ are distinct. Its current $q$ predecessor
$b$ is either $i$ or the site inserted after $i$ in (4), in the
same face. Thus the extra rank increments above one in (4),(5)
include every selected crossing. Denote the resulting permutations
by $P,Q$ and $D=P Q^{-1}P^{-1}Q$, and let $h=cP=cQ=g+2(f-1)$.
Together with (3) this proves
$$
                  r_P(A)+r_Q(B)\ge h-1                             \tag{6}
$$
for every face partition. When one side is empty the inequality
holds by original transitivity on both sides and the fact that each
new cycle touches an old face. Also $|D|=2h-2$ by (1).

## A simultaneous tree split

On each $D$ cycle use all chords between two distinct sites.
A chord $i j$ defines two projected edges, on the corresponding
$P$ and $Q$ cycles. There is a set of $h-1$ chords giving a
spanning tree under **both** projections. To see the required
rank inequality, partition the chords arbitrarily into red and
blue. On each face at least one colour connects all of its sites,
since a disconnected graph has connected complement. Assign such
a colour to each face. Thus the rank of the red $P$ edges plus
the rank of the blue $Q$ edges is at least $h-1$ by (6).

Here is a direct proof that this rank inequality suffices. Choose
a largest chord set $I$ independent in both projections. For each
outside chord $e$ and each projection, either its edge is independent
of the projected forest or it has a unique expression as a sum of
forest edges. Make a directed graph on chords. For the $P$ expression
put arrows from its terms to $e$, and for the $Q$ expression put arrows
from $e$ to its terms. Take the $P$ independent outside edges as
sources and the $Q$ independent outside edges as targets.

A shortest path from a source to a target would augment $I$ by
exchanging all its terms. Indeed along
$e_0,f_1,e_1,\ldots,f_s,e_s$, with the $f_j$ in $I$, the $P$
expression of $e_j$ for $1\le j\le s$ uses $f_j$ but no earlier
$f_i$ by shortestness. Its coefficient matrix on the removed forest
edges is triangular with unit diagonal, and $e_0$ adds one rank.
The reverse reasoning works from $e_s$ for $Q$. Thus no such path
exists. Colour reachable chords blue and the others red. All red
edges in $P$ lie in the span of the red part of $I$, and all blue
edges in $Q$ lie in the span of the blue part. The inequality gives
$|I|\ge h-1$, as claimed.

On a cycle of length $k$ give a chord of cyclic separation $s$
the integer weight $s(k-s)$. Among common trees choose one of
least total weight. There are no alternating pairs of chords.
Suppose $ac,bd$ cross with $a,b,c,d$ in this order.
Deleting these two edges leaves three components in each projection.
In each, the four ends meet all three components and the unique
repeated pair of ends is adjacent in the four-site order, as neither
deleted edge was a loop after contraction. Either uncrossing into two
disjoint pairs restores the tree unless it uses that repeated pair.
If the same uncrossing works for both projections it strictly reduces
weight. Indeed if the four successive gaps are $u,v,w,t$, replacing
$ac,bd$ by $ab,cd$ saves $2vt$, and replacing them by $bc,da$ saves
$2uw$.

Otherwise the two repeated pairs share an end, say $ab$ and $ad$.
Now $b,c,d$ are in three distinct components in each projection.
Keep $bd$ and replace $ac$ by the lighter of $bc,dc$. A shortest
cyclic interval from $c$ to $a$ passes through $b$ or $d$, so the
separation strictly decreases within $[0,k/2]$, where the weight
is strictly increasing. This rules out the last case.

The selected chords form a forest even before projection, and its
components on each face form a noncrossing partition. Rotate each
part in the order of $D^{-1}$ to obtain $U\le D^{-1}$. Its length
is $h-1$. Replacing any component tree by another on the same sites
preserves both projected trees, by connectivity and edge counts.
Thus a shortest transposition factorization of $U$ joins cycles
at every step when applied to $P$ or to $Q$. Both $UP$ and $UQ$
are full.

Set $V=UP$. Then
$$
 |VP^{-1}|=h-1,\qquad
 |V Q^{-1}P^{-1} Q|=|U D|=|D|-|U|=h-1.
$$
These identities and $UQ$ full give (2). Conversely, whenever
$|D|=2h-2$, any solution of (2) gives $U=VP^{-1}$ of length
$h-1$ with $|UD|=h-1$. Hence $U\le D^{-1}$ and its shortest
transposition words use only within-cycle pairs of $D$.
Each such word projects to two trees since $UP,UQ$ are full.
Separating its edges by the faces in $A,B$ gives (6). Thus (6)
is also necessary before doing any of the additions.

Finally name the enlarged sites in the order of $V$ and mark
the original subset in $M$ bits.
Restricting $P,Q$ to that subset by skipping all other sites gives
the two original permutations. This recovers their simultaneous
class and proves the stated counting bound.

[Verification of the rank repair, the two trees and the common clock](verify_stabilized_positive_cycle_words.py).
